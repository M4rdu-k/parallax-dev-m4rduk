# Parallax Dev — M4.rduk edition

A free, platform-agnostic **skill** for building depth-driven parallax websites and app screens that actually feel deep — without the judder, the nausea or the 4 MB payload that usually comes with them.

Written for **every AI coding platform**: Claude, Codex, GitHub Copilot, Cursor, Gemini CLI, Cline, Windsurf, Continue, Aider, Amp, Jules, Zed — anything that reads `SKILL.md`, `AGENTS.md` or a rules file.

MIT licensed. No paid plugins, no subscriptions, no trial keys. Every library it recommends is MIT or Apache-2.0, and every licence was checked against the repository.

---

## Why this exists

Most parallax tutorials teach one trick: move layers on scroll. What they skip is why most parallax sites feel bad — wrong depth numbers, two libraries fighting over `transform`, scroll handlers on the main thread, motion that ignores `prefers-reduced-motion`, and pages that pin you for 5,000 px while hiding the navigation.

This skill encodes what award-winning sites actually do, what the platform guidance (Chrome, web.dev, MDN, WCAG) says to do instead, and how to prove the result is good with free measurements.

## What's inside

| Piece | What it gives an agent |
|---|---|
| `SKILL.md` | The canonical skill: procedure, numbers, rules, verification. |
| `AGENTS.md` | The same operating rules in the cross-tool AGENTS.md standard. |
| `references/` | Deep detail: the engine, the repo catalogue, delivery gates, the improvement loop, sources. |
| `tools/` | Free audit script, package validator, skill zip builder, Playwright smoke spec. |
| `.claude-plugin/` | Claude Code plugin + marketplace manifests, so `/plugin install` works. |
| `examples/` | A working six-layer hero you can open in a browser. |
| `templates/` | The six-gate app pipeline to copy into a real project. |
| `.github/workflows/ci.yml` | CI that validates this package (files, frontmatter, dead links, example audit). |
| Per-platform adapter files | `CLAUDE.md`, `GEMINI.md`, `CONVENTIONS.md`, Copilot, Cursor, Cline, Windsurf, Continue. |

## Install — pick your platform

### Claude Code (plugin, recommended)
Inside Claude Code:
```text
/plugin marketplace add M4rdu-k/parallax-dev-m4rduk
/plugin install parallax-dev@parallax-dev-m4rduk
```
Or from a terminal:
```bash
claude plugin marketplace add M4rdu-k/parallax-dev-m4rduk
claude plugin install parallax-dev@parallax-dev-m4rduk
```
The skill then shows up as `parallax-dev:parallax-dev` and loads whenever a task is about parallax or scroll motion. Update later with `claude plugin marketplace update parallax-dev-m4rduk`.

<details><summary>Manual copy instead of the plugin</summary>

```bash
git clone --depth 1 https://github.com/M4rdu-k/parallax-dev-m4rduk.git /tmp/pd
mkdir -p ~/.claude/skills/parallax-dev
cp -r /tmp/pd/SKILL.md /tmp/pd/references /tmp/pd/tools /tmp/pd/examples ~/.claude/skills/parallax-dev/
```
Use `.claude/skills/parallax-dev/` inside a project to scope it to that project only.
</details>

### Claude apps (claude.ai web, desktop, mobile)
1. Download **`parallax-dev.zip`** from the [latest release](https://github.com/M4rdu-k/parallax-dev-m4rduk/releases/latest).
2. In Claude, check **Settings → Capabilities** has **Create and edit files** (code execution) turned on.
3. Open **Customize → Skills** ([claude.ai/customize/skills](https://claude.ai/customize/skills)), click **+ → Create skill → Upload a skill**, and pick the zip. Do not unzip it.
4. Toggle **parallax-dev** on. Works on Free, Pro, Max, Team and Enterprise plans.

To build the zip yourself: `python3 tools/build-skill-zip.py` writes `dist/parallax-dev.zip`.

### Codex CLI, Amp, Jules, Warp, Zed, Factory
Nothing to install: `AGENTS.md` at the repo root is picked up automatically. Copy it into your project's root.

### GitHub Copilot
```bash
mkdir -p .github
curl -fsSL https://raw.githubusercontent.com/M4rdu-k/parallax-dev-m4rduk/main/.github/copilot-instructions.md -o .github/copilot-instructions.md
```
Or commit `.github/instructions/parallax.instructions.md` for a path-scoped rule.

### Cursor
```bash
mkdir -p .cursor/rules
curl -fsSL https://raw.githubusercontent.com/M4rdu-k/parallax-dev-m4rduk/main/.cursor/rules/parallax-dev.mdc -o .cursor/rules/parallax-dev.mdc
```

### Gemini CLI
```bash
curl -fsSL https://raw.githubusercontent.com/M4rdu-k/parallax-dev-m4rduk/main/GEMINI.md -o GEMINI.md
```

### Cline / Windsurf / Continue
```bash
mkdir -p .clinerules && curl -fsSL https://raw.githubusercontent.com/M4rdu-k/parallax-dev-m4rduk/main/.clinerules/parallax-dev.md -o .clinerules/parallax-dev.md
mkdir -p .windsurf/rules && curl -fsSL https://raw.githubusercontent.com/M4rdu-k/parallax-dev-m4rduk/main/.windsurf/rules/parallax-dev.md -o .windsurf/rules/parallax-dev.md
mkdir -p .continue/rules && curl -fsSL https://raw.githubusercontent.com/M4rdu-k/parallax-dev-m4rduk/main/.continue/rules/parallax-dev.md -o .continue/rules/parallax-dev.md
```

### Aider
```bash
aider --read AGENTS.md
```

### Anything else
Paste `AGENTS.md` into your agent's system prompt or custom-instructions field. It is self-contained.

## Use it

> "Use the parallax-dev skill to build a hero with six depth layers, then run the six delivery gates."

> "Audit this page with parallax-dev and only keep changes a measurement confirms."

The agent gets: a build order, depth numbers that read correctly, the patterns that separate award-winning sites from gimmicks, hard accessibility rules, performance budgets tied to Core Web Vitals, and a verification procedure using only free tools.

## The rules in thirty seconds

- **One motion engine.** Two things writing `transform` on the same element is the classic judder bug.
- **Depth:** back 4–20 px · mid 20–50 px · front 60–140 px · letters 15–50 px · scene tilt ≤ 3° · cards ≤ 12°.
- **Ease, don't assign.** Lerp pointer values by 0.06–0.10 per frame.
- **Animate `transform` and `opacity` only.** Never `background-position` or layout properties.
- **Prefer CSS scroll-driven animations** (`animation-timeline`), guarded with `@supports` that includes `animation-range`. Baseline since October 2026.
- **`prefers-reduced-motion` is a hard requirement**, not a nicety: no loop, everything visible, layout unchanged.
- **Budget:** LCP ≤ 2.5 s, INP ≤ 200 ms, CLS ≤ 0.1, page ≤ 500 KB, JS ≤ 100 KB gzip.

## The six delivery gates

Every build finishes with evidence, not adjectives:

1. **CI/CD** — the six gates wired into a pipeline that installs from the lockfile.
2. **Unit tests** — the logic worth testing, tested.
3. **End-to-end** — a real browser on the paths that matter.
4. **UI** — accessibility scan, keyboard, reduced motion, three widths.
5. **Performance** — budget numbers, before and after.
6. **Security proof** — dependency audit, secret scan, headers, input handling.

A gate counts only if it ran and the output is shown. "Not run, because…" is a valid result. Silence is not.

## The improvement loop

Changes go through **Propose → Probe → Compose** (Google Research's Harness²): one edit at a time, same task, measure the difference, keep only what the evidence supports, write the lesson down. `references/harness-loop.md` has the free version.

## Free means free

| Job | Free tool |
|---|---|
| CI | GitHub Actions — unmetered on public repos |
| Unit | `node:test`, Vitest (MIT) |
| End-to-end | Playwright (Apache-2.0) |
| UI / a11y | axe-core (MPL-2.0), Lighthouse (Apache-2.0) |
| Performance | Lighthouse CI, DevTools |
| Security | npm audit, OSV-Scanner, Trivy, Gitleaks, Semgrep CE, OWASP ZAP |
| Hosting | Cloudflare Pages, GitHub Pages, Netlify free tier |

## Verified, not asserted

This package checks itself with its own tools:

```bash
python3 tools/check-skill.py     # required files, frontmatter, no dead relative links
python3 tools/audit.py examples/ # structure, links, a11y basics, weight, contrast
```

Both run in `.github/workflows/ci.yml` on every push. When the audit was first pointed at the bundled example it reported zeros for focus styles and reduced motion — because that example keeps its CSS and JS inline and the script only read external files. The tool was fixed to read inline blocks too, rather than the example being bent to suit the check.

## Credits

Built by **[M4RDUK](https://github.com/M4rdu-k)** — the peaceful killer.
Instagram [@m4.rduk](https://instagram.com/m4.rduk) · YouTube [@m4rduk444](https://youtube.com/@m4rduk444) · live example: [m4rduk-76cyzx.freebuff.site](https://m4rduk-76cyzx.freebuff.site)

Practices are attributed in [`references/sources.md`](references/sources.md) — Chrome for Developers, web.dev, MDN, W3C/WAI, NN/G, Awwwards case studies and Google Research's Harness².

## Licence

MIT. Use it, fork it, ship it, put your own name on the fork.
