# Sublime Text

## Goal

Island Style as one Sublime Text color scheme: every language its own colors, the HTML around PHP and around Vue in their own families, and the tags that open another language quiet. It's the one students install first, so it has to work with nothing else set up but a Vue syntax package.

## Decisions

- **Built, never hand-edited** (2026-12-13). `build.py` writes the scheme from `colors.json`, so it can't drift from Zed or the web. The rules for which scope gets which role live in `build.py`; the colors never do.
- **Rules are ordered by how Sublime scores them.** A rule whose scope is deeper and more specific wins; between equal scores, the later rule wins. Every rule below leans on that.
- **The HTML around PHP names its parent:** `embedding.php text.html …`. Plain `text.html` rules would otherwise win, because they're the same depth and come first.
- **HTML's string rules exclude code:** `- source`, or they'd color PHP's and JavaScript's strings too.
- **The doctype's `<!` gets its own rule:** `text.html punctuation.definition.tag.begin.html - meta.tag`. Sublime opens the doctype's scope after its `<!`, so the `<!` sits outside any tag.
- **CSS custom properties** are `entity.other.custom-property` where they're set and `variable.other.custom-property` where they're used. Both are pink.
- **JavaScript rules name `source.jsx`, `source.ts` and `source.tsx` as well as `source.js`.** The Vue package reads a `<script>` as JSX.
- **The Vue rules come last, and say `source.js`, not `source`.** Last, so they win ties. `source.js` because Sublime's Show Scope Name proved a bare `source` lost to the JavaScript rules' `source.js`. Vue's directive values and `{{ }}` are then green all the way through (2026-12-12: "all green is better than not knowing").

## Tried

- **Chained exclusions** (`- a - b`) to keep JavaScript's colors out of directive values: they broke the green instead. Rules placed after the others, with the more specific scope, did it.
- **A bare `source` in the Vue rules:** lost to `source.js` every time.

## Now

- In a plain `.html` file Sublime has no name for `<template>`, so it keeps the HTML color instead of going quiet like `<style>` and `<script>` (README, "Known edges").
- Sublime has one background for every file; the web tints each language's code a little.
