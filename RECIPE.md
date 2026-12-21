# The color recipe

Where Island Style's colors are heading, and why. Worked out on 2026-12-19 in the jig (`jig/index.html`: open it in a browser, move the sliders; nothing in `colors.json` changes). This is the thinking, gathered in one place before deciding what to build. Today's colors still come from `colors.json` as they always have.

## Where it started

Some languages felt broken up into readable pieces and others didn't. CSS "all just looks like kind of the same blue": its selector, property and value land on nearly the same shade. Vue's `@click`, `:class`, functions and islands were all one green. Measuring `colors.json` showed why: the palette is Tailwind's, and its steps don't sit at matching lightness from hue to hue (yellow-300 is 90.5%, blue-300 is 80.9%). So some languages got a wide range and others a squeezed one, and which token sat on which step had been picked by hand per language.

## The recipe

Instead of naming a shade for every token in every language (about 50 picks), every color comes from a few numbers:

- **One hue per language for its main color, and one for its secondary.** Five languages, ten hues. These are the numbers a person would change.
- **One shared scale of five steps,** the same for every language: set by a **center** (the middle step's lightness) and an **interval** (how far apart the steps are). A language can slide its own center up or down; its steps stay evenly apart.
- **Chroma:** how saturated the steps are. Soft around 0.5 to 0.65, 1 as the default, vivid around 1.3.
- **One table of which token sits on which step,** shared by every language: what you read most and named yourself (strings, variables) on the step with the most contrast, the language's own words (keywords) in the middle, operators on 4, brackets and separators on 5, a unit one step below its number.
- **The quiet parts:** the section tags (`<script>`, `<style>`, `<template>`, the doctype) plain; imports their own group, plain and lighter (0.85); comments italic with a faint tint (0.03) of their own language's hue.

A token's color is `oklch(its step's lightness, its step's chroma, its language's hue)`. OKLCH's lightness is lightness as eyes see it, so the same step reads as the same step in every hue.

## How many steps

The readable range is fixed: too light and a color washes out toward white, too dark and text stops reading on its ground. More steps only make each step smaller. Five steps about 0.08 apart (in OKLab distance) held up; six would bring neighbors to about 0.066, where tokens side by side start to blur. So the scale is designed from the gap that means something, and the count follows.

## The host sets the mindset

Each language owns its colors; the same role isn't the same color across languages. A CSS selector, an HTML tag and a `querySelector` string don't match: blue in the middle of yellow would break up the JavaScript, and in HTML anything can be a selector. The connections between languages are something we teach; the colors don't have to carry them.

Where one language lives inside another, the host's color is the mindset: HTML inside PHP is PHP's secondary, HTML inside a Vue template is Vue's secondary, and HTML only gets its own main color when it's on its own. One main and one secondary per language, never a third. JavaScript's secondary is for names that come from outside the file (`defineProps`, `computed`, a library's `debounce`); names you make yourself stay its main color.

## Measuring the distances

The jig shows OKLab distances live: between neighboring steps, between each language's main and secondary, and the closest pair of colors in each file. It found what eyes had only half noticed: on a PHP page, PHP's HTML (sky) and CSS (blue) were only 0.042 apart, the closest pair anywhere.

## The background is the top number

Everything is relative to what it sits on. The default is near black, which gives the steps the most room. A grayer or tinted background is the same recipe with that one number moved. A light background is the same hues with the numbers changed: the background near white, a darker center, a tighter interval, and the scale flipped so what you read most still has the most contrast. It reads well for every language except JavaScript, whose yellow turns brown when it's dark, so a light flavor needs its own hue there (amber or orange).

Section backgrounds (a tint behind each language's block in a mixed file) are an option, off by default, and only on the web: editors can only tint behind the characters.

## Layers of choice

Most people just want to get to work. So the choices open one at a time:

0. Nothing: the default, or one of a few flavors (dark, a grayer one, light).
1. The languages you work in, so your examples show just those.
2. A language's hue: the ten numbers.
3. The next box: center and interval, chroma, comments, imports, background. Chroma here is an optional override for someone whose screen or eyes want it calmer (Derek: "It should just be an optional additional override if they really want it"); useful from about 0.5 to 1, since above 1 the colors are already at the screen's edge.
4. Anything past that, down to a color for a single token (Derek: "If people really wanted to do per token, we could still offer them that access as an override as well"). Hooking every token to its language's one hue is the default and the big win; per-token colors are the last box to open.

The flavors we ship are few, and they're our decisions. Anything wilder is for people to make with the same recipe and share.

## An entire language, as CSS

A sketch of the web version, with PHP as the example. Three parts: the shape every language shares, the one rule that makes a language, and the role table, also shared.

```css
/*
	Every name is prefixed --code-, the same family CodeStudy already uses, so nothing
	here can collide with a site's own --chroma or --center. The role classes are
	Prism's (.token.keyword), and they only apply inside a code block that names its
	language.
*/

/* 1. The shape: the same for every language. A person's override changes these. */
:root {
	--code-center: 0.77;
	--code-interval: 0.08;
	--code-chroma: 1;
}

/*
	Worked out where the language is set, because a custom property's var() is resolved
	on the element that declares it: declared up on :root, it would never see the
	language's hue. An island sets its own hue, matches this again, and gets its own.
*/
[data-language] {
	/* Each step's lightness: the center, a step's worth of interval up or down */
	--code-step-1-lightness: calc(var(--code-center) + var(--code-center-shift, 0) + 2 * var(--code-interval));
	--code-step-2-lightness: calc(var(--code-center) + var(--code-center-shift, 0) + var(--code-interval));
	--code-step-3-lightness: calc(var(--code-center) + var(--code-center-shift, 0));
	--code-step-4-lightness: calc(var(--code-center) + var(--code-center-shift, 0) - var(--code-interval));
	--code-step-5-lightness: calc(var(--code-center) + var(--code-center-shift, 0) - 2 * var(--code-interval));

	/* Each step's chroma: lighter steps a little softer */
	--code-step-1-chroma: calc(0.07 * var(--code-chroma));
	--code-step-2-chroma: calc(0.12 * var(--code-chroma));
	--code-step-3-chroma: calc(0.16 * var(--code-chroma));
	--code-step-4-chroma: calc(0.17 * var(--code-chroma));
	--code-step-5-chroma: calc(0.17 * var(--code-chroma));

	/* Each step as a color, in the language's own hue */
	--code-step-1: oklch(var(--code-step-1-lightness) var(--code-step-1-chroma) var(--code-hue));
	--code-step-2: oklch(var(--code-step-2-lightness) var(--code-step-2-chroma) var(--code-hue));
	--code-step-3: oklch(var(--code-step-3-lightness) var(--code-step-3-chroma) var(--code-hue));
	--code-step-4: oklch(var(--code-step-4-lightness) var(--code-step-4-chroma) var(--code-hue));
	--code-step-5: oklch(var(--code-step-5-lightness) var(--code-step-5-chroma) var(--code-hue));

	/* The same steps in the secondary hue (for PHP, the HTML around it) */
	--code-step-1-secondary: oklch(var(--code-step-1-lightness) var(--code-step-1-chroma) var(--code-hue-secondary));
	--code-step-2-secondary: oklch(var(--code-step-2-lightness) var(--code-step-2-chroma) var(--code-hue-secondary));
	--code-step-3-secondary: oklch(var(--code-step-3-lightness) var(--code-step-3-chroma) var(--code-hue-secondary));
	--code-step-5-secondary: oklch(var(--code-step-5-lightness) var(--code-step-5-chroma) var(--code-hue-secondary));

	--code-comment: oklch(0.55 0.03 var(--code-hue));
}

/* 2. A language is two hues (and, rarely, a nudge to its center). That's all of PHP. */
[data-language='php'] {
	/* Purple: PHP's own code */
	--code-hue: 305;
	/* Sky: the HTML around it - the host sets the mindset */
	--code-hue-secondary: 232;
}

/*
	3. The role table: which step each kind of token sits on. Shared by every language,
	so CSS's keywords and PHP's keywords sit on the same step, each in its own hue.
*/

/* What you read most: the most contrast */
[data-language] .token.string,
[data-language] .token.number {
	color: var(--code-step-1);
}

/* The names you made */
[data-language] .token.variable,
[data-language] .token.function,
[data-language] .token.property {
	color: var(--code-step-2);
}

/* The language's own words: foreach, function, return */
[data-language] .token.keyword {
	color: var(--code-step-3);
}

/* = => -> and <?php ?> */
[data-language] .token.operator,
[data-language] .token.tag {
	color: var(--code-step-4);
}

/* Brackets and separators, quietest */
[data-language] .token.punctuation {
	color: var(--code-step-5);
}

[data-language] .token.comment {
	color: var(--code-comment);
	font-style: italic;
}

/* The HTML around PHP: the same roles on the secondary hue */
[data-island='html'] .token.tag {
	color: var(--code-step-3-secondary);
}

[data-island='html'] .token.attribute {
	color: var(--code-step-2-secondary);
}

[data-island='html'] .token.string {
	color: var(--code-step-1-secondary);
}

[data-island='html'] .token.punctuation {
	color: var(--code-step-5-secondary);
}
```

So Vue is `[data-language='vue'] { --code-hue: 152; --code-hue-secondary: 181; }` and nothing else, and a student who wants their PHP orange changes one number.

## Saving someone's choices

Defaults, then a small file holding only what a person changed, merged over the defaults key by key, the way editor settings work. One shape everywhere: the recipe.

- **On the web:** remembered in the browser and applied as custom properties. The web version is built like a mode (the mise-en-mode idea): the shape is fixed - every token rule reads the same step variables - and the context hands in one value. A pane or section sets its language's hues (`[data-language='php'] { --hue: 305; --hue-secondary: 232; }`), each token is `oklch(var(--step-2-l) var(--step-2-c) var(--hue))`, an island inside it sets its own hue again, and a person's override is one more layer handing in different numbers.
- **Sublime:** Sublime merges a color scheme of the same name in the User folder over the package's. That needs the scheme installed as its own package, not in the User folder as the install steps say today, and the colors worked out ahead (Sublime can't do OKLCH).
- **Zed:** its theme overrides setting.

## Try it in Sublime now

`recipe.json` holds the jig's numbers, and `python3 build_recipe.py` builds **PE Island Style Recipe**, a second Sublime scheme beside the classic one: the same rules, every color worked out from the recipe, and brought onto the screen the way browsers do, so it matches the jig. Pick it in Preferences > Select Color Scheme; the classic stays as it is.

Sublime on a Mac reads a scheme's hex colors as Display P3, the screen's wider color space, not as sRGB the way the web does, so sRGB numbers come out brighter and more saturated there than in a browser (measured: the scheme's #e0baff showed as #e8b8ff). The Recipe scheme is worked out in P3 for that reason, so it matches the jig as Chrome draws it on the same screen. The classic scheme's Tailwind colors are written as sRGB, so they show a little hotter in Sublime than on the web. JSON and SQL keep their classic colors, and comments are one color for now (the jig's tint by language needs rules per language).

## What we know about Sublime (researched 2026-12-20)

- **Color space.** Sublime doesn't manage color: it hands a scheme's numbers to the screen as they are (ColorHelper's docs, facelessuser.github.io/ColorHelper/usage; Sublime's own docs say nothing). So the same scheme reads as P3 on a Mac's P3 screen and as sRGB on an sRGB monitor, and no setting or scheme key changes that. A scheme picks one target. The usual one is sRGB, accepting extra saturation on P3 Macs. Decided (Derek, 2026-12-20: "Can't plan for everybody's random screens"): one version only, the P3 one tuned on the screen it was designed on; on standard screens it reads a little calmer, and that's fine.
- **A settings file beside a scheme isn't the norm.** Scheme packages (Catppuccin, Monokai Pro, Ayu, Material) ship the scheme, and a theme if they have one, and put recommended settings in the README. A package can ship defaults for one language's files (`Packages/<Package>/<Syntax>.sublime-settings`); the user's own always win (sublimetext.com/docs/settings.html).
- **Overrides.** A same-named scheme in Packages/User merges over the original: variables and globals by name, rules added after (sublimetext.com/docs/color_schemes.html). The original has to live somewhere else, so the scheme installs as its own package, not in Packages/User.
- **Language-server error marks** (the LSP package's source): errors `region.redish markup.error.lsp`, warnings `region.yellowish markup.warning.lsp`, info `region.bluish markup.info.lsp`; a scheme can color them with rules. The gutter icons are PNG files. How the popup is styled depends on the LSP version.
- **Package Control.** One package per repository, its files at the top, tagged versions, then a pull request to the channel (packagecontrol.io/docs/submitting_a_package). Since this repo also holds the jig, the examples and the builders, the Sublime package would be its own small repository, built from this one, as Catppuccin does.

## What locking it in would take

1. `colors.json` holds the recipe (hues, center, interval, chroma, the token-to-step table, the quiet parts) instead of a shade per token.
2. `build.py` works every color out from it: plain colors for Sublime and Zed, custom properties in `css/island-style.css` so the web can change them live.
3. Its tests pass, the CSS reaches every place that uses it, and the next beta goes out, since everyone's colors would change.

## Still open

- **Relative chroma.** Seen in Sublime the same day: Recipe Soft (chroma 0.85) looked almost the same as the Recipe, and a Vivid variant (1.3) came out identical to it, because most colors at chroma 1 already sit at the edge of what the screen shows; raising chroma changes nothing and lowering it a little changes little. Only Muted (0.6) reads clearly different. Measured 2026-12-20: the recipe's chroma asks for more than some hues can show at some lightnesses, even in Display P3, so those colors are pulled back to fit (CSS blue's lightest three steps, most of PHP's sky, JavaScript yellow's darkest two; Vue green fits everywhere). It still looks right, but the languages aren't getting quite equal saturation. The proven fix is chroma as a share of what each hue can hold at that lightness (Björn Ottosson's OKHSL), so a step is equally saturated in every language and nothing needs pulling back. Part of the lock-in.
- Whether a unit should sit one step below its number or share it.
- How imports look across languages (CSS `@import`, PHP `require` and `use`, JavaScript `import`): one group for now.
- Laravel: a framework color, a PHP color and a template color would be three where the recipe allows two.
- A table of which token roles each highlighter (Prism, CodeMirror, Sublime) can actually tell apart, so no role gets a color nothing can mark.
- Error marks from a language server (Intelephense, in Sublime's LSP package): the squiggle and the gutter mark take their color from scopes a color scheme can set, so they could come from the recipe instead of a stock orange-red. The error popup is the LSP package's own styling, adjustable from Sublime's User folder but not the scheme's.
- **Color blindness: the languages need a lightness difference too.** The steps tell tokens apart inside a language, but every language uses the same steps, so only hue separates one language from another. Simulated on 2026-12-21 (OKLab distance on step 3, after a reader on Reddit suggested pairing each hue with a slight lightness shift): with deuteranopia, PHP and the HTML around it drop from 0.190 apart to 0.007, which is the same color, and PHP and CSS from 0.147 to 0.016. Vue and its HTML hold (0.075). The likely fix is the center each language can already set, plus one for its secondary hue, tried in the jig. A simulation is only a first check; it still needs real people.
