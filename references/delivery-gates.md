# Six delivery gates — free commands

Every build reports all six. Scale the depth to the work; never skip the gate. A gate is passed only if it ran and the output is shown.

## 1. CI/CD

```yaml
name: ci
on:
  push: { branches: [main] }
  pull_request:
permissions:
  contents: read
concurrency:
  group: ci-${{ github.ref }}
  cancel-in-progress: true
jobs:
  build-test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
        with: { fetch-depth: 0 }        # history for secret scanning
      - uses: actions/setup-node@v4
        with: { node-version: 22, cache: npm }
      - run: npm ci                     # lockfile, never `npm install`
      - run: npm run lint --if-present
      - run: npm run typecheck --if-present
      - run: npm test --if-present
      - run: npm run build --if-present
  e2e-ui:
    needs: build-test
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-node@v4
        with: { node-version: 22, cache: npm }
      - run: npm ci
      - run: npx playwright install --with-deps chromium
      - run: npx playwright test
  perf:
    needs: build-test
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-node@v4
        with: { node-version: 22, cache: npm }
      - run: npm ci && npm run build
      - run: npx @lhci/cli autorun --collect.staticDistDir=dist
  security:
    needs: build-test
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
        with: { fetch-depth: 0 }
      - run: npm ci
      - run: npm audit --omit=dev --audit-level=high
      - name: Gitleaks
        run: |
          curl -sSL https://github.com/gitleaks/gitleaks/releases/latest/download/gitleaks_linux_x64.tar.gz | tar -xz
          ./gitleaks git . --no-banner --redact --exit-code 1
      - name: Semgrep CE
        run: pip install semgrep && semgrep scan --config auto --error --quiet
```

Cost: standard runners are **free and unmetered on public repositories**; a private repo on the GitHub Free plan gets about $12 of compute a month (~2,000 Linux minutes). Self-hosted runners are free everywhere.

Production deploys are a separate, deliberately triggered job — never a side effect of a push.

## 2. Unit

```bash
node --test                 # built in, no install
npx vitest run --coverage    # Vitest, MIT
pytest --cov=.               # Python
```

Test the branching logic (maths, parsers, formatters, reducers); not markup.

## 3. End-to-end

```bash
npm i -D @playwright/test
npx playwright install --with-deps chromium
npx playwright test
```

Playwright is Apache-2.0. Cover the paths that lose a customer, assert user-visible things, and fail on console errors and failed requests. A ready spec is in `tools/parallax.spec.ts`.

## 4. UI

```bash
npm i -D @axe-core/playwright   # axe-core, MPL-2.0
npx lighthouse <url> --preset=desktop --output=json --output-path=report.json
```

Check: axe violations zero · keyboard tab order and visible focus · skip link first · reduced motion · 360/768/1440 px · computed contrast at the worst frame.

## 5. Performance

`lighthouserc.json`:

```json
{
  "ci": {
    "collect": { "staticDistDir": "./dist", "numberOfRuns": 1 },
    "assert": {
      "assertions": {
        "categories:performance": ["error", { "minScore": 0.9 }],
        "categories:accessibility": ["error", { "minScore": 0.95 }],
        "largest-contentful-paint": ["error", { "maxNumericValue": 2500 }],
        "cumulative-layout-shift": ["error", { "maxNumericValue": 0.1 }],
        "total-byte-weight": ["warn", { "maxNumericValue": 500000 }]
      }
    }
  }
}
```

Thresholds (75th percentile, web.dev): LCP ≤ 2.5 s · INP ≤ 200 ms · CLS ≤ 0.1. Frame budget: 16.7 ms at 60 Hz, 8.3 ms at 120 Hz.

## 6. Security proof

| Job | Tool | Licence | Command |
|---|---|---|---|
| Dependency vulns (npm) | npm audit | ships with npm | `npm audit --omit=dev` |
| Dependency vulns (Python) | pip-audit | Apache-2.0 | `pip-audit` |
| Lockfiles, any ecosystem | OSV-Scanner | Apache-2.0 | `osv-scanner -r .` |
| Deps + IaC + images + secrets | Trivy | Apache-2.0 | `trivy fs .` |
| Secrets in files and history | Gitleaks | MIT | `gitleaks dir . --no-banner`, `gitleaks git . --no-banner` |
| Static analysis | Semgrep CE | engine LGPL-2.1; registry rules under Semgrep Rules License v1.0 | `semgrep scan --config auto` |
| Dynamic web scan | OWASP ZAP | Apache-2.0 | `docker run -t ghcr.io/zaproxy/zaproxy:stable zap-baseline.py -t <url>` |
| Dependency alerts | Dependabot | free on public and private repos | `.github/dependabot.yml` |

Headers to verify on the deployed response (not in source). The CSP below is an allowlist: every host after `'self'` earns its place, and Cloudflare appears only in the two entries the page actually uses.

```
Content-Security-Policy: default-src 'self'; base-uri 'none'; object-src 'none'; form-action 'none'; frame-ancestors 'none'; script-src 'self' https://static.cloudflareinsights.com; style-src 'self'; img-src 'self' data:; font-src 'self'; connect-src 'self'; upgrade-insecure-requests
X-Content-Type-Options: nosniff
Referrer-Policy: strict-origin-when-cross-origin
Permissions-Policy: camera=(), microphone=(), geolocation=()
Strict-Transport-Security: max-age=31536000; includeSubDomains
```

For a static page with no inputs and no accounts, the honest proof is short: no secrets, no vulnerable dependencies, correct headers, no untrusted data sinks, minimal third-party scripts. Say that with the evidence instead of writing an essay.

### Cloudflare allowlist

Cloudflare is allowed, but only through the exact hosts the page uses. A `*.cloudflare.com` or `https://*.cloudflare.com` wildcard is not an allowlist — it re-opens every host Cloudflare operates.

| Surface | What to add to the policy | Why that is all |
|---|---|---|
| Proxy / CDN ("orange cloud") | nothing | Scripts Cloudflare injects are served from your own origin under `/cdn-cgi/`, which `script-src 'self'` already permits. A `cloudflare.com` entry buys nothing and only widens the policy. |
| Web Analytics (free, cookieless) | `script-src ... https://static.cloudflareinsights.com` | The beacon is fetched from that one host; its measurement POST goes to `https://<your-site>/cdn-cgi/rum`, same-origin, so `connect-src 'self'` covers it. |
| Turnstile / managed challenge widget | `script-src` and `frame-src` get `https://challenges.cloudflare.com` | Only when a form or a challenge is really on the page; a page with no inputs needs neither. |
| Rocket Loader, Email Obfuscation, Bot Fight Mode | nothing | Same-origin `/cdn-cgi/` again. Turn the feature off if you do not want its script at all. |

Verify the allowlist on the deployed response rather than in source:

```bash
curl -sSI https://<your-site>/ | tr -d '\r' \
  | grep -i '^content-security-policy:' \
  | grep -c 'static.cloudflareinsights.com'
```

The gate passes when the header is present, the Cloudflare host appears exactly once, and nothing was relaxed to make Cloudflare work — no `'unsafe-inline'`, `'unsafe-eval'`, `*` or blanket `https:`. If a Cloudflare feature needs one of those, turn the feature off instead.

## Reporting format

```
CI/CD ........ pipeline <job>; pass/fail
Unit ......... N tests, M passed <command>
E2E .......... N journeys, M passed <command>; console errors: 0
UI ........... axe violations: N; widths 360/768/1440; keyboard: yes/no
Performance .. LCP x.xs, INP xxms, CLS x.xx; total xKB, JS xKB gzip
Security ..... audit: 0 runtime vulns; secrets: none; headers: <list>; SAST: N findings
```

Then state what could not run and why.
