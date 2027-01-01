# Welcome public frontends — maintenance boundary

This directory records the source, artifact and historical-release boundaries for the two distinct Welcome surfaces; it is not a parallel project database

## Two public surfaces

| Role | Maintained source | Status |
| --- | --- | --- |
| Current research portal | repository root `index.html`, root `package.json`, `tools/verify-welcome-public-surface.mjs` | Current entry, Vite-built as Pages root |
| Historical Yearbook | `public/yearbook/index.html`, `public/yearbook/src/scripts/translations.js` and `tools/yearbook-tailwind.*` | Preserved, separately maintained historical reading surface |
| Method / review record | `docs/public-surface/2026-11-13-welcome-navigation-evidence.md` | Audit/decision evidence, not deployment input |

The Yearbook is **not** a disposable transition file; avoid importing its historical presentation into the current research portal or silently rewriting its dated narrative. It remains a distinct published route under `/welcome-to-github/yearbook/`

The Brain origin section uses fixed February 2026 source objects and the current Brain documentation; full dual-host workflow presentation remains on Zero, not as a parallel diagram in Welcome. Core standard-library implementation, permission boundaries and privacy scope are distinct from hosted infrastructure or security certification.

The current root first screen (`#system`) draws five independent repository marks, with native keyboard-selectable controls and the corresponding GitHub links; the Brain plate (`#brain`) selects its two pinned historical source objects and current guide on an equal-height source timeline. Each reading panel remains present in the initial HTML and usable without JavaScript. The diagrams represent research roles and source navigation rather than measured trends, integrated execution or governance relationships.

## Invariants

- Keep each page's Chinese visible text free of the full-stop glyph `U+3002`, without changing numeric decimal points, URLs or archival evidence
- Root navigation and Yearbook links must resolve to exact owned Pages routes. The explicitly pinned sibling Zero lifecycle page is a cross-repository navigation link, not a local asset or duplicate runtime; no speculative runtime claims or current-statistics conversion
- Deployment builds with `npm ci` and `npm run build -- --base=/welcome-to-github/`; the existing verify workflow checks linked assets, base path, route targets, exact source-reading entries, initial no-JavaScript visibility, native selectors, graphical mark projection and bilingual labels plus static selection/language handler wiring, without evaluating candidate page code; real-browser interaction and layout remain separate checks
- The historical Yearbook uses pinned build-time Tailwind CSS only; `npm run build:yearbook-css` generates its ignored `public/yearbook/yearbook.css` asset before Vite builds or starts development. Re-run that command after editing Yearbook classes during development. Its original theme, translations and links remain in their maintained sources; Inter retains its existing system fallback
- Do not delete historical review records, `AGI/**`, `docs/brain/**` or Yearbook assets as though they were intermediate build files
- Older pages remain recoverable through Git history; new visual changes belong in the current source files and reviewed PRs, not a second live homepage copy

Prior frontend update: [PR #976](https://github.com/lostlight530/welcome-to-github/pull/976)

## Retained predecessor asset

The [old root translation module](../../src/scripts/translations.js) is retained with its [historical homepage reference](https://github.com/lostlight530/welcome-to-github/blob/c66a34537832f91d93f5efc82e15813397943b9c/index.html#L483). Current root translations are inline; only the separate [Yearbook translation module](../../public/yearbook/src/scripts/translations.js) is the current external translation asset. The older root module is historical, not a current build dependency or a deletion instruction.
