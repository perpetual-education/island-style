# Island Style

Have you ever wished you could have different syntax highlighting for each language or framework in the same file? Island Style is [Perpetual Education](https://perpetual.education)'s syntax highlighter, to help you clearly tell apart the different jobs of each language.

See it in action, with examples, at [perpetual.education/resources/island-style](https://perpetual.education/resources/island-style/).

**Beta - v0.1.0-beta.1.** Made for fun and for learning, not a battle-tested system. We're still dialing in some of the colors and details. Tell us where it looks off.

![Two files in Sublime Text with PE Island Style. Left, a PHP page: the HTML in sky, the PHP in purple, the doctype, style and script tags quiet, the CSS in blue with its custom property in pink, the JavaScript in yellow. Right, a Vue component: the template's HTML in teal, Vue's own bits in green, the imports plain, the script, template and style tags quiet](images/sublime-php-and-vue.webp)

A file often holds many languages. Is it PHP? Is it HTML? Is it CSS? Technically, it's all just text. Island Style picks out which areas are which, so you can build a clear mental model of what's being generated on the fly and what's plain text.

We've made some opinionated choices to break a file into its pieces. A block of imports is usually a normal, boring thing, so it stays plain. There's usually some logic somewhere, there's usually a template, and sometimes there are styles attached. For example, things like `<script>` and `<style>` are HTML tags, but we pushed them back to focus on the code within.

We use these colors on the code examples at Perpetual Education, in programs like [Design for *The* Web](https://perpetual.education/dftw/). Some students said it would be fun to have them in their text editor too, so here's our attempt at that.

## What people are saying

> "I had to ask AI to tell me what is this hell of a brag about. So it's different color schemes for different languages. Congrats, you just invented something that already existed in PHPStorm for decades."

[- colshrapnel, r/PHP](https://www.reddit.com/r/PHP/comments/1yoya2a/comment/19udkzbar6dwj/?context=1) Top 1% PHP commenter

## What it supports

In the order we learn them:

1. HTML
2. CSS
3. PHP (Laravel too, since that's PHP)
4. JavaScript
5. Vue

Sublime also colors JSON and SQL.

What about React? React and JSX were clearly sent here to punish your eyes. But we'll consider adding it if people ask.

Python, Ruby, something else? If people really want it, we'll add it.

## Sublime Text

Coding tutorials seem to always rush you through downloading VS Code, setting it all up and installing a million things you don't understand. It's overpowered, it has icons everywhere, and it's distracting. Students can deal with all that later, when they actually need TypeScript and language servers. While you're learning, we want the simplest way to write code, not servers, Git and terminals all smashed into one big mysterious box. A text editor should be for editing text. That's why our students have always used Sublime Text.

1. Download [`sublime/PE Island Style.sublime-color-scheme`](sublime/PE%20Island%20Style.sublime-color-scheme).
2. Put it in Sublime's `Packages/User` folder (Preferences → Browse Packages).
3. Pick it: Preferences → Select Color Scheme → PE Island Style.

Vue files need a Vue syntax package (Package Control: "Vue Syntax Highlight").

## Zed (beta)

Later in a course you might need things Sublime doesn't have. Zed seems to be the best text editor for that, so we're working on it too. Eventually we want it to work alongside everything a full-stack web app needs set up: Vue's language server, TypeScript, Intelephense and the rest. It isn't there yet.

1. Download this repo.
2. In Zed: `cmd-shift-p` → **zed: install dev extension** → pick the `zed` folder.
3. Pick the theme: `cmd-k cmd-t` → PE Island Style.
4. Tell Zed to use these languages for your files, in its settings (`cmd-,`):

```json
"file_types": {
	"PHP Islands": ["php"],
	"HTML Islands": ["html", "htm"],
	"CSS Islands": ["css"],
	"JavaScript Islands": ["js", "mjs"],
	"Vue Islands": ["vue"]
}
```

## Changing a color

Every color is set in one place, [`colors.json`](colors.json). Change it there, then run:

```bash
python3 build.py
```

That rewrites the Sublime scheme, the Zed extension and [`css/island-style.css`](css/island-style.css) (the same colors as CSS custom properties, for a web page), so they all stay the same. Don't edit those built files by hand. `python3 -m unittest` checks that every built file matches `colors.json`.

## Known edges

- Sublime has one background for every file; the site tints each language's code a little.
- In plain HTML files Sublime has no name for `<template>`, so it keeps the HTML color instead of going quiet like `<style>` and `<script>`.
- Vue files need a Vue syntax package.
- Astro files need the "Astro" package from Package Control. Astro is new here and only in the Sublime schemes so far.
- While you type, a word is plain text until it becomes code: `title` typed between two tags is plain, and only after Tab expands it is it a `<title>` tag. That's expected, not a missed color.
- An unclosed `<?php` turns the rest of the file purple: to PHP, everything after it is PHP until a `?>`. That's true, not a glitch, and it shows the island isn't closed yet; typing `?>` puts everything back.
- In a `.php` file, HTML wears PHP's HTML color (sky) even before there's any PHP in it, because the file is PHP's. The same tags in an `.html` file are HTML's own orange.

## Versions

Each release is tagged (`v0.1.0-beta.1`) and listed under [Releases](../../releases), with its files attached. A beta can still change colors between releases.

## Examples

[`examples/`](examples) has a file in each language, and pages where they mix. Open them to see every color at work.
