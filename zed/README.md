# Zed

## Goal

Island Style in Zed, reading the same as Sublime and the web, for students who move to Zed later in a course. It's an extension, not just a theme: a theme alone can't do islands.

## Decisions

- **An extension with its own languages** (2026-12-12). A Zed theme colors code by the name its highlight queries give each piece (`tag`, `string`, `keyword`). Those names are the same in every language, and the map from name to color never looks at which language it's in. So a theme can't tell HTML in a PHP file from HTML in an HTML file. Here each language is our own, using the grammar Zed already has: PHP Islands, HTML Islands, HTML around PHP, CSS Islands, JavaScript Islands, JavaScript in Vue, Vue Islands.
- **Every capture starts with its language:** `php.keyword`, `around_php.tag`, `vue.island`. A theme key matches a capture by prefix, so `php.function` also colors `php.function.call`, and `php` alone is the family's default.
- **PHP hands its HTML to "HTML around PHP"**, a language of its own with the HTML grammar, so that HTML can be sky while a plain `.html` file stays orange. A `<script>` or `<style>` inside goes to JavaScript Islands or CSS Islands. In a Vue file the script goes to "JavaScript in Vue", where the imports are plain.
- **When two patterns catch the same piece, the later one wins.** So the quiet doors (doctype, `<style>`, `<script>`, `<template>`) and the plain imports come last in their files.
- **JavaScript uses the grammar Zed calls `tsx`.** Zed has no grammar named `javascript`.
- **The queries are written here, from scratch.** Zed's own CSS and JavaScript queries are GPL, and these only need a handful of color families each.
- **A student adds `file_types` to Zed's settings** (README, "Zed"), so these languages win `.php`, `.vue` and the rest over Zed's own.

## Tried

- **The language as a suffix** (`function.php`): Zed matches theme keys by prefix, so `function.method.php` never matched `function.php`. Prefixes work.
- **Copying Zed's own queries with the captures renamed:** the rename caught quoted tokens like `"@media"`, and the queries were GPL. Writing our own fixed both.
- **Restarting Zed to pick up a change:** a dev extension is only re-read on Extensions → Rebuild.

## Now

- In these languages, Zed's helpers (PHP and Vue language servers, formatting) may not attach, since Zed ties them to its own language names. Working alongside them is the goal for later (README, "Zed").
- Selected text shows Zed's default blue; the theme should set the selection to Sublime's soft white.
