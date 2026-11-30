# Post-Deploy Security Checklist (ritual)

**Status:** ✅ ACTIVE (v2, 2026-11-30: merges the 23-oct Netlify pass into the original)
**Priority:** high
**Triggers:** Just finished an INITIAL deploy (new host, new domain, new service, new panel) or a BIG one (auth, firewall, new public surface, new data source, new integration). Also before saying "listo" on any of those.

---

## What this rule says (to me, Claude)

A deploy is not done when it works. It is done when someone tried to get in the wrong way and could not. On 2026-10-12 a private panel was live and correct for two weeks while a copy of it sat in a public publish directory, and an origin answered by raw IP, skipping the access proxy. Nobody checked because everything "worked". Direction decision (2026-10-12): every initial or big deploy closes with a basic and a medium security checklist.

Run BASIC on every deploy that matches the trigger. Run BASIC + MEDIUM on initial deploys and on anything touching auth, firewall, secrets or a new public surface. Tests are `curl` against production, not reading the code. Report what passed, what failed, and what stays open with an owner. No report, no "done".

## BASIC (every time, ~10 min)

1. **Public surface, from outside.** List every host, port and publish directory the deploy touches. For each host: `curl -sI https://host/` (expected status) and the bypass test `curl -sk -o /dev/null -w '%{http_code}' --resolve host:443:ORIGIN_IP https://host/` → must NOT serve the app (000/403). If the DNS is proxied, the origin only accepts the CDN's ranges.
2. **What must not be seen returns 404.** `.env*`, config (`netlify.toml`, `docker-compose.yml`), function source, tests, `tools/`, `handoff/`, `.git/`, internal material (research data, drafts). If the site publishes the whole folder, block it with `force = true` redirects: a redirect without `force` does not cover a file that exists.
3. **No secrets where the public can read.** Grep the publish dir and the served JS for key patterns (`sb_secret_`, `sk_live`, `re_`, `xoxb-`, `eyJhbGci…`, `service_role`, `API_KEY=`); `.env` outside the publish dir, `600`, owned by the service user; `git ls-files | grep -iE '\.env|secret|credential'` empty; `git log -p --all -S '<pattern>'` empty.
4. **Every endpoint that reads or writes data, hit without credentials.** Protected ones answer 401/403 (never 200, never 500). Signed links (unsubscribe, redirect) answer 400 without a signature; a redirect never lands on a foreign domain; CORS only for our own domain. Include MCP endpoints, admin APIs, ticket/form receivers, webhooks.
5. **Public forms.** Rate limit per IP, above all when they send mail to the address typed in (Netlify: `export const config = { rateLimit: { windowLimit, windowSize, aggregateBy: ['ip','domain'] } }`).
6. **Headers.** HSTS, `X-Content-Type-Options: nosniff`, `Referrer-Policy`, `Permissions-Policy`; on panels and admin pages also `Cache-Control: no-store` and `X-Frame-Options: DENY` (or `frame-ancestors`); a CSP (quote the keywords: `'self'`) whenever there are no inline scripts.
7. **Env vars.** Only the ones the site uses. `netlify env:clone` copies secret values as asterisks: prove them with a real test (one test lead), not with `env:list`, which also shows them masked.
8. **One domain.** The provider's address (`*.netlify.app`, raw IP) redirects to our domain or does not answer.
9. **Firewall.** Only the needed ports; ssh by IP allowlist; 80/443 restricted to the CDN's ranges when proxied. **Add the new rule BEFORE deleting the old one, and never silence stderr** (12-oct-2026: the add failed, the delete succeeded, one minute of outage).
10. **Permissions.** Secrets `600`; public dirs contain only what is meant to be public; logs without PII or tokens.
11. **Post-deploy gate.** What must stay alive still answers: forms (`POST {}` → 400, not 404), functions (Netlify: always `--functions`), timers/crons, health endpoints. Re-run the project's gate script if it has one.

## MEDIUM (initial or big deploys, +20-30 min)

12. **Run the CSO audit** (`/gstack-cso`, daily mode, scope = what was deployed): surface map (public, protected, scheduled, integrations) and a read of the code at every trust boundary. Close every HIGH before "done"; MEDIUM gets an owner and a date.
13. **What slips most.** Sign-ups without email verification that **merge into real records** (never write contact fields on existing records); tokens in headers; signed redirects that do not cover the destination; `innerHTML` with user data (escape every value; CSP without `'unsafe-inline'` when the page allows it).
14. **Identity.** JWTs verified against the IdP's JWKS with issuer AND audience; one service token per person/agent so the access log says who; allowlist of principals re-read per request; no identity header trusted unless the proxy sets it.
15. **Abuse limits.** Rate limit and max body size on anything that sends mail, writes rows or costs money.
16. **Dependencies.** `npm audit` / `pip-audit` where a lockfile exists; lockfile tracked.
17. **DNS.** Everything behind the access proxy is proxied; nothing points at the raw origin IP.
18. **Rotation.** Any credential that passed through a chat, a screenshot or a terminal history gets rotated now, not later.
19. **Report.** Saved in the project folder (not the one that gets published), open items with an owner and the operator's decision on each finding; only then say it is done.

## Known traps (learned the hard way)

- **The Claude Code sandbox lies about open ports.** `nc -z` from the sandbox connects to ANY port, even `127.0.0.1`-only or firewalled ones. Use `curl` and look for a real response (`000` = filtered).
- **A static publish dir publishes everything in it.** `publish = "."` shipped a private panel. Keep private HTML/JSON out of publish dirs; generated output goes to a gitignored `salida/`.
- **Cloud firewall denies look like a dead sshd** (`kex_exchange_identification: read: Connection reset by peer`, `banner exchange` timeout). Check the allowlist before diagnosing the daemon.
- **`hcloud firewall add-rule --source-ips` takes one comma-separated list.** Verify the rule exists (`hcloud firewall describe … -o json`) before touching the old one.
- **The auto-mode classifier blocks re-opening `0.0.0.0/0`.** Restore service by adding the stricter rule (CDN ranges), not by reopening the world.
- **Service tokens' identity is the Client ID**, not the token name (`common_name`).

## Where this is wired

- Operator's global `CLAUDE.md` → "Despliegues" rule (all sessions) and the `checklist_skills` hook ([deploy] line).
- This repo's `CLAUDE.md` trigger table.
- Memory: `feedback_checklist_seguridad_post_deploy.md`.
