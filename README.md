# Island Style

Syntax colors where every language is its own island. From [Perpetual Education](https://perpetual.education), for all its courses.

**Beta - v0.1.0-beta.1.** Made for fun and for learning, not a battle-tested system yet: a few edges are still being worked out (below). Tell us where it looks off.

![Two files in Sublime Text with PE Island Style. Left, a PHP page: the HTML in sky, the PHP in purple, the doctype, style and script tags quiet, the CSS in blue with its custom property in pink, the JavaScript in yellow. Right, a Vue component: the template's HTML in teal, Vue's own bits in green, the imports plain, the script, template and style tags quiet](images/sublime-php-and-vue.webp)

A web page is several languages at once: HTML, with PHP dropped into it, CSS in a `<style>`, JavaScript in a `<script>`. Island Style gives each language its own colors, so you can see where one stops and the next starts. In a PHP template the HTML reads in one family and the PHP in another; the tags that open another language (the doctype, `<style>`, `<script>`) stay quiet, because they're the doors, not the point.

They're the same colors as the code on perpetual.education, so what you see in a lesson is what you see in your editor.

## Sublime Text

1. Download [`sublime/PE Island Style.sublime-color-scheme`](sublime/PE%20Island%20Style.sublime-color-scheme).
2. Put it in Sublime's `Packages/User` folder (Preferences → Browse Packages).
3. Pick it: Preferences → Select Color Scheme → PE Island Style.

Vue files need a Vue syntax package (Package Control: "Vue Syntax Highlight").

## Sublime first

We'd rather students keep it dead simple, with Sublime, for as long as they can. It opens fast, it stays out of the way, and there's nothing to set up before you're writing code. A color scheme is one small file you can read.

## Zed (beta)

There's a Zed version too, but it's more than a theme. In Zed a theme colors code by what each piece is (a tag, a string, a keyword), never by which language it's in, so a theme alone can't tell the HTML in a PHP file from the HTML in an HTML file. So [`zed/`](zed) is an extension with its own PHP, HTML, CSS, JavaScript and Vue languages. They use the grammars Zed already has, and every color name starts with its language (`php.keyword`, `around_php.tag`). PHP hands its HTML to a language of its own, so that HTML can be sky. `zed/build.py` writes it all.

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

What it costs: Zed connects its helpers (PHP and Vue language servers, formatting) to its own languages by name, so in these files some of them may not attach.

## Known edges

- Sublime has one background for every file; the site tints each language's code a little.
- In plain HTML files Sublime has no name for `<template>`, so it keeps the HTML color instead of going quiet like `<style>` and `<script>`.
- Vue files need a Vue syntax package.

## Versions

Each release is tagged (`v0.1.0-beta.1`) and listed under [Releases](../../releases), with its files attached. A beta can still change colors between releases.

## Examples

[`examples/`](examples) has a file in each language, and pages where they mix. Open them to see every color at work.
