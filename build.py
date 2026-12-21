"""Builds PE Island Style from colors.json: python3 build.py

colors.json is the one place the colors are set. This writes what each editor
and each page needs from it, so they can't drift apart:

- sublime/PE Island Style.sublime-color-scheme
- zed/ (an extension: a theme, plus languages of its own - see "Zed" below)
- css/island-style.css (the colors as CSS custom properties, for a web page:
  CodeStudy's code panes read them, and so can your own)

The rules for each editor - which of its names gets which role's color - live
here, with the why beside each one. The colors never do: a rule names a role
(php.keyword), and colors.json says what that role is.

test_build.py rebuilds everything and fails if a built file differs from the
one checked in, so a hand edit to a built file shows up.
"""
import json
import math
from pathlib import Path

root = Path(__file__).parent


def load():
	return json.loads((root / 'colors.json').read_text())


# =============================================================================
# Colors: turning a palette value into what each editor can read
# =============================================================================

def oklch_to_rgb(value):
	"""oklch(L C H) to sRGB, each channel 0-1. The math is CSS Color 4's."""
	lightness, chroma, hue = value[len('oklch('):-1].split()
	if lightness.endswith('%'):
		lightness = float(lightness[:-1]) / 100
	else:
		lightness = float(lightness)
	chroma = float(chroma)
	hue = math.radians(float(hue))
	a = chroma * math.cos(hue)
	b = chroma * math.sin(hue)

	l = (lightness + 0.3963377774 * a + 0.2158037573 * b) ** 3
	m = (lightness - 0.1055613458 * a - 0.0638541728 * b) ** 3
	s = (lightness - 0.0894841775 * a - 1.2914855480 * b) ** 3
	linear = [
		4.0767416621 * l - 3.3077115913 * m + 0.2309699292 * s,
		-1.2684380046 * l + 2.6097574011 * m - 0.3413193965 * s,
		-0.0041960863 * l - 0.7034186147 * m + 1.7076147010 * s,
	]

	def encode(channel):
		# A color past what sRGB can show is clipped to its edge.
		channel = min(1, max(0, channel))
		if channel <= 0.0031308:
			return 12.92 * channel
		return 1.055 * channel ** (1 / 2.4) - 0.055

	return [encode(channel) for channel in linear]


def hex_to_rgba(value):
	digits = value[1:]
	channels = [int(digits[index:index + 2], 16) / 255 for index in range(0, len(digits), 2)]
	if len(channels) == 3:
		channels.append(1)
	return channels


def palette_rgba(name, palette):
	"""A palette color as red, green, blue and alpha, each 0-1."""
	value = palette[name]
	if isinstance(value, dict):
		# A mix, the way CSS's color-mix(in srgb, ...) does it.
		other_name, percent, toward = value['mix']
		color = palette_rgba(other_name, palette)
		target = 1 if toward == 'white' else 0
		share = percent / 100
		return [channel * share + target * (1 - share) for channel in color[:3]] + [1]
	if value.startswith('oklch('):
		return oklch_to_rgb(value) + [1]
	return hex_to_rgba(value)


def to_hex(rgba):
	digits = ''.join(f'{round(channel * 255):02x}' for channel in rgba[:3])
	if rgba[3] < 1:
		digits += f'{round(rgba[3] * 255):02x}'
	return '#' + digits


def hex_color(colors, reference):
	"""The hex for a role: 'php.keyword', or 'editor.text'."""
	group, role = reference.split('.', 1)
	if group == 'editor':
		return colors['editor'][role]
	name = colors['languages'][group][role]
	return to_hex(palette_rgba(name, colors['palette']))


def roles(language):
	return {role: name for role, name in language.items() if role not in ('about', 'also', 'editors-only')}


def web_languages(colors):
	"""The languages a web page can show. One marked "editors-only" has no highlighter there yet
	(Astro), so its colors stay out of the CSS."""
	return {name: language for name, language in colors['languages'].items() if not language.get('editors-only')}


# =============================================================================
# CSS: custom properties for a web page
# =============================================================================

# Which elements wear a language's colors. CodeStudy marks its code panes
# data-language, the HTML around PHP and Vue data-around, and the doors between
# languages data-wall. A language named in colors.json's "also" shows as that
# language (Markdown as HTML). A Vue pane parses as HTML, so it's found by its
# pane; and SQL's CodeMirror content needs naming to beat the pane's own colors.
css_hooks = {
	'around-php': ['[data-around="php"]'],
	'around-vue': ['[data-around="vue"]'],
	'vue': ['[data-language="vue"]', '[data-pane="vue"] .code-study', '[data-pane="vue"] .cm-content'],
	'sql': ['[data-language="sql"]', '[data-language="sql"] .cm-content'],
}

# The order the blocks are written in. Where two blocks color the same element,
# the later one wins, so the doors (walls) come before PHP and the rest.
css_order = ['html', 'css', 'javascript', 'around-php', 'around-vue', 'markup', 'islands', 'walls', 'php', 'vue', 'json', 'sql']

css_shared = {
	'markup': """/* MARKUP IN A PHP STRING */
/* HTML written inside a PHP string (echo "<li class='monster'>") is still a string, but CodeStudy
   marks it piece by piece (data-markup), so it can read like the HTML around PHP. The string is one
   token with one color, so each piece hands it the around-PHP color for its role. */
[data-markup='punctuation'] {
	--code-string-color: var(--island-around-php-punctuation);
}

[data-markup='tag'] {
	--code-string-color: var(--island-around-php-tag);
}

[data-markup='attribute'] {
	--code-string-color: var(--island-around-php-attribute);
}

[data-markup='value'] {
	--code-string-color: var(--island-around-php-string);
}
""",
	'islands': """/* ISLANDS */
/* An island's plain text - a {{name}} with nothing in it the highlighter names - takes its
   language's island color where one is set (CodeStudy marks islands data-island). */
[data-island] {
	color: var(--code-island-color, inherit);
}
""",
	'walls': """/* WALLS */
/* The doors between languages - PHP's <?php, <?= and ?>, a <script> or <style> tag, a .vue
   file's section tags, the doctype - are doors, not the point, so they go to the plain code
   color, the same everywhere. What's on a door that changes meaning - setup, scoped, lang,
   type - keeps its color. */
[data-wall] {
	--code-tag-color: var(--code-text-color);
	--code-punctuation-color: var(--code-text-color);
	--code-meta-color: var(--code-text-color);
	--code-delimiter-color: var(--code-text-color);
}
""",
}


def css_slot(role):
	if role == 'bar':
		return '--code-language-bar-color'
	return f'--code-{role}-color'


def css_value(name, palette):
	value = palette[name]
	if isinstance(value, dict):
		other_name, percent, toward = value['mix']
		return f'color-mix(in srgb, var(--island-{other_name}) {percent}%, {toward})'
	return value


def css_language_block(language_name, language):
	hooks = css_hooks.get(language_name)
	if hooks is None:
		hooks = [f'[data-language="{name}"]' for name in [language_name] + language.get('also', [])]
	lines = [f'/* {language_name.upper()} - {language["about"]} */', ',\n'.join(hooks) + ' {']
	for role in roles(language):
		lines.append(f'\t{css_slot(role)}: var(--island-{language_name}-{role});')
		if role == 'bar':
			lines.append('\t--code-background: color-mix(in srgb, var(--code-language-bar-color) 8%, black);')
		if role == 'custom-property':
			# In CSS, only a custom property is a variable. Where the custom property color is
			# taken away (a page's own choice), variables go back to the other properties' color.
			lines.append('\t--code-variable-color: var(--code-custom-property-color, var(--code-property-color));')
	lines.append('}')
	return '\n'.join(lines) + '\n'


def build_css(colors):
	palette = colors['palette']
	used = sorted({name for language in web_languages(colors).values() for name in roles(language).values()})
	needed = set(used)
	for name in used:
		if isinstance(palette[name], dict):
			needed.add(palette[name]['mix'][0])

	out = [
		'/* PE Island Style: syntax colors where every language is its own island. From Perpetual Education.',
		'   Built from colors.json by build.py - change a color there, not here.',
		'',
		'   Every color is a custom property: --island-<palette color>, then --island-<language>-<role>,',
		'   which the blocks below hand to the --code-* names a code pane reads (CodeStudy reads them as',
		'   they are). For your own highlighter, read the --island-<language>-<role> ones. */',
		'',
		':root {',
	]
	for name in palette:
		if name in needed:
			out.append(f'\t--island-{name}: {css_value(name, palette)};')
	out.append('')
	for role, value in colors['editor'].items():
		if role != 'about':
			out.append(f'\t--island-editor-{role}: {value};')
	for language_name, language in web_languages(colors).items():
		out.append('')
		for role, name in roles(language).items():
			out.append(f'\t--island-{language_name}-{role}: var(--island-{name});')
	out.append('')
	out.append('\t/* What every language shares. */')
	out.append('\t--code-text-color: var(--island-editor-text);')
	out.append('\t--code-comment-color: var(--island-editor-comment);')
	out.append('}')
	out.append('')

	for block in css_order:
		if block in css_shared:
			out.append(css_shared[block])
		else:
			out.append(css_language_block(block, colors['languages'][block]))
	return '\n'.join(out).rstrip() + '\n'


# =============================================================================
# Sublime Text
# =============================================================================

sublime_header = """	// PE Island Style: syntax colors where every language is its own island. Each language wears its own
	// colors, and where languages mix - PHP in HTML, CSS in a <style>, JavaScript in a <script> -
	// you can see where one stops and the next starts. The doors between them (the doctype, <style>,
	// <script>) stay quiet. From Perpetual Education, for all its courses.
	// Built from colors.json by build.py (github.com/perpetual-education/island-style).
	// Install: put this file in Sublime's Packages/User folder (Preferences > Browse Packages),
	// then Preferences > Select Color Scheme > PE Island Style."""

sublime_globals = {
	'background': 'editor.background',
	'foreground': 'editor.text',
	'caret': 'editor.cursor',
	'line_highlight': 'editor.line-highlight',
	'selection': 'editor.selection',
	'gutter_foreground': 'editor.line-number',
	'guide': 'editor.guide',
	'active_guide': 'editor.guide-active',
}

js_sources = ['source.js', 'source.jsx', 'source.ts', 'source.tsx']


def every_js(*scopes):
	"""A JavaScript rule names JSX and TypeScript too: a Vue file's <script> is read as JSX
	(source.jsx), and lang='ts' as TypeScript, so source.js alone would leave them plain."""
	return ', '.join(f'{source} {scope}' for scope in scopes for source in js_sources)


vue_island_scopes = [
	'keyword', 'storage', 'entity.name.function', 'variable.function', 'support.function', 'meta.property',
	'variable.other.object.property', 'string', 'constant.numeric', 'constant.language', 'punctuation',
]
vue_import_scopes = [
	'keyword', 'storage', 'entity.name.function', 'variable.function', 'support.function', 'meta.property',
	'variable.other.object.property', 'string', 'constant.numeric', 'constant.language', 'punctuation',
]

# Astro files, as the "Astro" package labels them (github.com/SublimeText/Astro). The whole file is
# source.astro, so the plain HTML rules (- source) skip its markup, and these leave out each language
# inside it by name. Everything in { } is source.tsx; a tag written in there is meta.jsx.
astro_inside = ' - source.ts - source.tsx - source.js - source.css - source.scss - source.sass - source.less - source.postcss - source.stylus'
astro_doors = ' - meta.tag.script - meta.tag.style'
astro_expression = 'meta.interpolation.astro source.tsx.embedded.astro'
astro_tag = 'meta.interpolation.astro meta.jsx meta.tag'


def astro_markup(scope, leave_out=''):
	"""A piece of a tag, wherever it's written: in the page's markup, or inside a { }."""
	page = f'text.html.astro {scope}{astro_inside}{astro_doors}{leave_out}'
	in_braces = f'{astro_tag} {scope}{leave_out} - (meta.jsx meta.tag meta.interpolation)'
	return f'{page}, {in_braces}'


# Each rule: (name, scope, role) - or a comment line, or None for a blank line.
sublime_rules = [
	('Comments', 'comment, punctuation.definition.comment', 'editor.comment', 'italic'),
	None,
	('HTML tags', 'text.html entity.name.tag - source', 'html.tag'),
	('HTML tag brackets', 'text.html punctuation.definition.tag - source', 'html.punctuation'),
	('HTML attributes', 'text.html entity.other.attribute-name - source', 'html.attribute'),
	('HTML attribute values', 'text.html string.quoted - source, text.html meta.attribute-with-value string - source', 'html.string'),
	None,
	('Islands: the HTML around PHP', 'embedding.php text.html entity.name.tag - source', 'around-php.tag'),
	('Islands: its tag brackets', 'embedding.php text.html punctuation.definition.tag - source', 'around-php.punctuation'),
	('Islands: its attributes', 'embedding.php text.html entity.other.attribute-name - source', 'around-php.attribute'),
	('Islands: its attribute values', 'embedding.php text.html string.quoted - source', 'around-php.string'),
	None,
	(
		"Doors: style and script tags and the doctype, quiet. Sublime colors the doctype's <! before its own scope opens, so it's the one opening bracket outside any tag (- meta.tag)",
		'entity.name.tag.style.html, entity.name.tag.script.html, meta.tag.style.begin.html punctuation.definition.tag, meta.tag.style.end.html punctuation.definition.tag, '
		'meta.tag.script.begin.html punctuation.definition.tag, meta.tag.script.end.html punctuation.definition.tag, meta.tag.sgml.doctype.html, '
		'meta.tag.sgml.doctype.html punctuation.definition.tag, text.html punctuation.definition.tag.begin.html - meta.tag, meta.tag.sgml.doctype.html keyword, '
		'meta.tag.sgml.doctype.html entity',
		'editor.text',
	),
	None,
	('Islands: the HTML around Vue (teal, next to Vue\'s green)', 'text.html.vue entity.name.tag - source', 'around-vue.tag'),
	('Islands: its tag brackets', 'text.html.vue punctuation.definition.tag - source', 'around-vue.punctuation'),
	('Islands: its attributes', 'text.html.vue entity.other.attribute-name - source - meta.directive.vue', 'around-vue.attribute'),
	('Islands: its attribute values', 'text.html.vue string.quoted - source - meta.directive.vue', 'around-vue.string'),
	None,
	('PHP tags', 'punctuation.section.embedded.begin.php, punctuation.section.embedded.end.php', 'php.delimiter'),
	('PHP keywords', 'source.php keyword, source.php storage', 'php.keyword'),
	('PHP functions', 'source.php entity.name.function, source.php support.function, source.php variable.function', 'php.function'),
	('PHP variables', 'source.php variable', 'php.variable'),
	('PHP strings', 'source.php string', 'php.string'),
	('PHP numbers', 'source.php constant.numeric', 'php.number'),
	('PHP operators', 'source.php keyword.operator', 'php.operator'),
	('PHP punctuation', 'source.php punctuation', 'php.punctuation'),
	None,
	('CSS properties', 'source.css support.type.property-name', 'css.property'),
	('CSS selectors', 'source.css entity.name.tag, source.css entity.other.attribute-name, source.css entity.other.pseudo-class', 'css.selector'),
	('CSS values', 'source.css constant, source.css support.constant, source.css keyword.other.unit', 'css.number'),
	('CSS strings', 'source.css string', 'css.string'),
	('CSS at-rules', 'source.css keyword', 'css.keyword'),
	('CSS punctuation', 'source.css punctuation', 'css.punctuation'),
	('CSS custom properties', 'source.css variable.other.custom-property, source.css entity.other.custom-property', 'css.custom-property'),
	None,
	('JavaScript keywords', every_js('keyword', 'storage'), 'javascript.keyword'),
	('JavaScript functions', every_js('entity.name.function', 'variable.function', 'support.function'), 'javascript.function'),
	('JavaScript properties', every_js('meta.property', 'variable.other.object.property'), 'javascript.property'),
	('JavaScript strings', every_js('string'), 'javascript.string'),
	('JavaScript numbers', every_js('constant.numeric', 'constant.language'), 'javascript.number'),
	('JavaScript punctuation', every_js('punctuation'), 'javascript.punctuation'),
	None,
	('JSON keys', 'source.json meta.mapping.key string', 'json.property'),
	('JSON strings', 'source.json string - meta.mapping.key', 'json.string'),
	('JSON numbers', 'source.json constant', 'json.number'),
	('JSON punctuation', 'source.json punctuation', 'json.punctuation'),
	None,
	('SQL keywords', 'source.sql keyword', 'sql.keyword'),
	('SQL functions', 'source.sql support.function', 'sql.function'),
	('SQL strings', 'source.sql string', 'sql.string'),
	('SQL numbers', 'source.sql constant.numeric', 'sql.number'),
	None,
	'// Vue last: in a tie, the later rule wins, and these have to beat the JavaScript rules above.',
	'// They say source.js, not source: Sublime weighs the deepest matches most, so the JavaScript',
	'// rules\' source.js (two parts) would outscore a one-part source at the same depth.',
	(
		'Vue: the template tag is a door too (the Vue package names it; plain HTML doesn\'t)',
		'entity.name.tag.template.html, meta.tag.template.begin.html punctuation.definition.tag, meta.tag.template.end.html punctuation.definition.tag',
		'editor.text',
	),
	(
		'Vue islands: directives (v-if, v-for, @, :) and the {{ }} around an expression - the expression inside stays JavaScript',
		'text.html.vue meta.directive.vue keyword, text.html.vue meta.directive.vue punctuation.separator, text.html.vue meta.directive.vue entity.other.attribute-name, '
		'meta.embedded.expression.vue punctuation.section.embedded, text.html.vue punctuation.section.embedded.begin.vue, text.html.vue punctuation.section.embedded.end.vue',
		'vue.keyword',
	),
	(
		'Vue: a file\'s imports are plain - go get the stuff (the site\'s sections do the same)',
		', '.join(['text.html.vue meta.import'] + [f'text.html.vue meta.import {scope}' for scope in vue_import_scopes]),
		'editor.text',
	),
	(
		'Vue: what\'s on a door that changes meaning (setup, scoped, lang) in Vue\'s green',
		'text.html.vue meta.tag.script.begin.html entity.other.attribute-name, text.html.vue meta.tag.style.begin.html entity.other.attribute-name, '
		'text.html.vue meta.tag.template.begin.html entity.other.attribute-name',
		'vue.island',
	),
	(
		'Vue islands are all green: a {{ }} and a directive\'s value, contents and all (Derek, 2026-12-12: "all green is better than not knowing") - built from the JavaScript rules so each wins',
		', '.join(['meta.embedded.expression.vue', 'meta.directive.value.vue'] + [f'meta.embedded.expression.vue source.js {scope}' for scope in vue_island_scopes]),
		'vue.island',
	),
	None,
	('Astro: the --- fences are doors, quiet', 'punctuation.section.frontmatter.begin.astro, punctuation.section.frontmatter.end.astro', 'editor.text'),
	(
		'Astro: a file\'s imports are plain, as in Vue',
		', '.join(['source.astro meta.import'] + [f'source.astro meta.import {scope}' for scope in vue_import_scopes]),
		'editor.text',
	),
	(
		'Astro islands: everything in { } is Astro\'s, contents and all, like Vue\'s {{ }}',
		', '.join(['meta.interpolation.astro'] + [f'{astro_expression} {scope}' for scope in vue_island_scopes]),
		'astro.island',
	),
	('Astro islands: the { } themselves', 'punctuation.section.interpolation.begin.astro, punctuation.section.interpolation.end.astro', 'astro.punctuation'),
	('Astro: words between tags inside a { } are plain again', 'meta.interpolation.astro meta.jsx', 'editor.text'),
	('Astro islands: a { } inside a tag inside a { }', 'meta.interpolation.astro meta.jsx meta.interpolation', 'astro.island'),
	('Islands: the HTML in an Astro file (cyan, next to Astro\'s coral)', astro_markup('entity.name.tag'), 'around-astro.tag'),
	('Islands: its tag brackets', astro_markup('punctuation.definition.tag'), 'around-astro.punctuation'),
	('Islands: its attributes', astro_markup('entity.other.attribute-name'), 'around-astro.attribute'),
	('Islands: its attribute values', astro_markup('string', ' - meta.interpolation.js'), 'around-astro.string'),
	(
		'Astro\'s directives: client:load, class:list, set:html, define:vars',
		'source.astro keyword.control.directive.astro, source.astro meta.attribute-with-value.astro variable.parameter.astro, '
		'source.astro meta.attribute-with-value.astro punctuation.separator.key-value.astro',
		'astro.keyword',
	),
]


def sublime_variable(reference):
	return reference.replace('.', '-')


def sublime_line(entries):
	return '{ ' + ', '.join(f'{json.dumps(key)}: {json.dumps(value)}' for key, value in entries) + ' }'


def build_sublime(colors):
	out = ['{', sublime_header, '\t"name": "PE Island Style",', '\t"author": "Perpetual Education",', '\t"variables": {']

	groups = [[(f'editor.{role}', value) for role, value in colors['editor'].items() if role != 'about']]
	for language_name, language in colors['languages'].items():
		groups.append([(f'{language_name}.{role}', None) for role in roles(language) if role != 'bar'])
	variable_lines = []
	for group in groups:
		lines = [f'\t\t{json.dumps(sublime_variable(reference))}: {json.dumps(hex_color(colors, reference))}' for reference, value in group]
		variable_lines.append(',\n'.join(lines))
	out.append(',\n\n'.join(variable_lines))
	out.append('\t},')

	out.append('\t"globals": {')
	out.append(',\n'.join(f'\t\t{json.dumps(key)}: "var({sublime_variable(reference)})"' for key, reference in sublime_globals.items()))
	out.append('\t},')

	out.append('\t// Sublime ranks a rule by how deep its match goes, so the islands rules name both the PHP file')
	out.append('\t// (embedding.php) and its HTML (text.html) to win over the plain HTML ones; and the HTML rules')
	out.append('\t// leave out embedded code (- source), so a string in PHP, CSS or JavaScript keeps that language\'s color.')
	out.append('\t"rules": [')
	rule_lines = []
	rules = [rule for rule in sublime_rules if isinstance(rule, tuple)]
	for entry in sublime_rules:
		if entry is None:
			rule_lines.append('')
		elif isinstance(entry, str):
			rule_lines.append('\t\t' + entry)
		else:
			name, scope, reference = entry[:3]
			fields = [('name', name), ('scope', scope), ('foreground', f'var({sublime_variable(reference)})')]
			if len(entry) > 3:
				fields.append(('font_style', entry[3]))
			comma = '' if entry is rules[-1] else ','
			rule_lines.append('\t\t' + sublime_line(fields) + comma)
	out.append('\n'.join(rule_lines))
	out.append('\t]')
	out.append('}')
	return '\n'.join(out) + '\n'


# =============================================================================
# Zed
# =============================================================================
#
# Why it's more than a theme: a Zed theme colors code by what each piece is
# (a tag, a string), never by which language it's in. So each language here is
# our own, using the grammar Zed already has, with every color name starting
# with its language: php.keyword, around_php.tag, css.variable, vue.island.
# A theme key matches by prefix (php.function also colors php.function.call),
# and PHP hands its HTML to a language of its own, "HTML around PHP", so that
# HTML can be sky while a plain .html file stays orange.
#
# In Zed, when two patterns catch the same piece, the later one wins, so the
# quiet doors (doctype, style, script, template) come last.
#
# The query files are written here, not copied from Zed, so they're ours to
# share.

def html_highlights(lang, doors):
	"""HTML in lang's colors, with the doors quiet."""
	query = f"""
(comment) @comment

(element (start_tag) @{lang}.punctuation)
(element (end_tag) @{lang}.punctuation)
(element (self_closing_tag) @{lang}.punctuation)
(tag_name) @{lang}.tag
(attribute_name) @{lang}.attribute
(attribute (quoted_attribute_value) @{lang}.string)
(attribute (attribute_value) @{lang}.string)
"""
	for door in doors:
		query += f"""
({door} (start_tag) @wall)
({door} (end_tag) @wall)
({door} (start_tag (tag_name) @wall))
({door} (end_tag (tag_name) @wall))
({door} (start_tag (attribute (attribute_name) @{lang}.attribute)))
({door} (start_tag (attribute (quoted_attribute_value) @{lang}.string)))
"""
	return query


php_highlights = """
(comment) @php.comment

(name) @php
(variable_name) @php.variable
[(string) (encapsed_string) (heredoc) (nowdoc_body)] @php.string
[(integer) (float)] @php.number
[(boolean) (null)] @php.keyword

(function_call_expression function: (name) @php.function)
(function_call_expression function: (qualified_name (name) @php.function))
(member_call_expression name: (name) @php.function)
(scoped_call_expression name: (name) @php.function)
(function_definition name: (name) @php.function)
(method_declaration name: (name) @php.function)

[
	"abstract" "and" "as" "break" "case" "catch" "class" "clone" "const" "continue" "default" "do" "echo"
	"else" "elseif" "endfor" "endforeach" "endif" "endswitch" "endwhile" "enum" "extends" "final" "finally"
	"fn" "for" "foreach" "function" "global" "if" "implements" "include" "include_once" "instanceof"
	"interface" "match" "namespace" "new" "or" "print" "private" "protected" "public" "readonly" "require"
	"require_once" "return" "static" "switch" "throw" "trait" "try" "use" "while" "yield"
] @php.keyword

["(" ")" "[" "]" "{" "}" ";" "," ":"] @php.punctuation

[
	"=" "=>" "->" "??" "." ".=" "+" "-" "*" "/" "%" "==" "===" "!=" "!==" "<" ">" "<=" ">="
	"&&" "||" "!" "?" "+=" "-=" "++" "--"
] @php.operator

(php_tag) @php.tag
(php_end_tag) @php.tag
"""

css_highlights = """
(comment) @css.comment

(plain_value) @css.value
[(integer_value) (float_value) (color_value) (unit)] @css.value
(string_value) @css.string
[(tag_name) (class_name) (id_name) (nesting_selector) (universal_selector) (attribute_name)] @css.selector
(property_name) @css.property
(function_name) @css.function
[(at_keyword) (important)] @css.keyword
["@media" "@import" "@charset" "@namespace" "@supports" "@keyframes" "and" "not" "only" "or"] @css.keyword
["(" ")" "[" "]" "{" "}" ";" "," ":" "::" "."] @css.punctuation

; Custom properties, set and used, are their own thing: pink.
((property_name) @css.variable (#match? @css.variable "^--"))
((plain_value) @css.variable (#match? @css.variable "^--"))
"""

js_highlights = """
(comment) @js.comment

(identifier) @js.variable
[(property_identifier) (shorthand_property_identifier)] @js.property
[(string) (template_string)] @js.string
[(number) (true) (false) (null) (undefined)] @js.number

(call_expression function: (identifier) @js.function)
(call_expression function: (member_expression property: (property_identifier) @js.function))
(function_declaration name: (identifier) @js.function)
(method_definition name: (property_identifier) @js.function)

[
	"as" "async" "await" "break" "case" "catch" "class" "const" "continue" "debugger" "default" "delete"
	"do" "else" "export" "extends" "finally" "for" "from" "function" "if" "import" "in" "instanceof"
	"let" "new" "of" "return" "static" "switch" "throw" "try" "typeof" "var" "void" "while" "yield"
] @js.keyword

["(" ")" "[" "]" "{" "}" ";" "," "." ":"] @js.punctuation
(template_substitution ["${" "}"] @js.punctuation)

[
	"=" "==" "===" "!=" "!==" "+" "-" "*" "/" "%" "&&" "||" "!" "??" "?" "?." "=>" "<" ">" "<=" ">="
	"+=" "-=" "++" "--"
] @js.operator
"""

# In a Vue file the imports are plain: go get the stuff.
js_in_vue_highlights = js_highlights + """
(import_statement ["import" "from" ";"] @plain)
(import_statement source: (string) @plain)
(import_statement (import_clause (named_imports ["{" "}" ","] @plain)))
(import_statement (import_clause (named_imports (import_specifier (identifier) @plain))))
(import_statement (import_clause (identifier) @plain))
"""

vue_highlights = html_highlights('around_vue', ['script_element', 'style_element', 'template_element']) + """
; Vue's own bits are all green: directives and {{ }}, contents and all.
(directive_attribute) @vue
(directive_attribute (quoted_attribute_value) @vue.island)
(interpolation) @vue.island

; What's on a door that changes meaning (setup, scoped, lang) is Vue's too.
(script_element (start_tag (attribute (attribute_name) @vue.island)))
(style_element (start_tag (attribute (attribute_name) @vue.island)))
(template_element (start_tag (attribute (attribute_name) @vue.island)))
"""


def zed_injections(javascript):
	return f"""
(script_element
	(raw_text) @injection.content
	(#set! injection.language "{javascript}"))

(style_element
	(raw_text) @injection.content
	(#set! injection.language "CSS Islands"))
"""


php_injections = """
((text) @injection.content
	(#set! injection.language "HTML around PHP")
	(#set! injection.combined))
"""

zed_brackets = 'brackets = [\n\t{ start = "{", end = "}", close = true, newline = true },\n\t{ start = "[", end = "]", close = true, newline = true },\n\t{ start = "(", end = ")", close = true, newline = true },\n]\n'


def zed_config(name, grammar, suffixes, comments):
	return f'name = "{name}"\ngrammar = "{grammar}"\npath_suffixes = {json.dumps(suffixes)}\n{comments}\n{zed_brackets}'


html_comments = 'block_comment = ["<!-- ", " -->"]'
c_comments = 'line_comments = ["// "]\nblock_comment = ["/* ", " */"]'

zed_languages = {
	'php-islands': {
		'config': zed_config('PHP Islands', 'php', ['php', 'phtml'], c_comments + '\nword_characters = ["$"]'),
		'highlights': php_highlights,
		'injections': php_injections,
	},
	'html-around-php': {
		'config': zed_config('HTML around PHP', 'html', [], html_comments),
		'highlights': html_highlights('around_php', ['script_element', 'style_element']) + '\n(doctype) @wall\n',
		'injections': zed_injections('JavaScript Islands'),
	},
	'html-islands': {
		'config': zed_config('HTML Islands', 'html', ['html', 'htm'], html_comments),
		'highlights': html_highlights('html', ['script_element', 'style_element']) + '\n(doctype) @wall\n',
		'injections': zed_injections('JavaScript Islands'),
	},
	'css-islands': {
		'config': zed_config('CSS Islands', 'css', ['css'], 'block_comment = ["/* ", " */"]'),
		'highlights': css_highlights,
	},
	'javascript-islands': {
		# Zed's JavaScript grammar is the one it calls tsx.
		'config': zed_config('JavaScript Islands', 'tsx', ['js', 'mjs'], c_comments),
		'highlights': js_highlights,
	},
	'javascript-in-vue': {
		'config': zed_config('JavaScript in Vue', 'tsx', [], c_comments),
		'highlights': js_in_vue_highlights,
	},
	'vue-islands': {
		'config': zed_config('Vue Islands', 'vue', ['vue'], html_comments),
		'highlights': vue_highlights,
		'injections': zed_injections('JavaScript in Vue'),
	},
}

# Each capture name the queries above use, and the role whose color it takes.
html_family = {'': 'editor.text', 'punctuation': 'punctuation', 'tag': 'tag', 'attribute': 'attribute', 'string': 'string'}
zed_captures = {
	'comment': 'editor.comment',
	'wall': 'editor.text',
	'plain': 'editor.text',
	'vue': 'vue.keyword',
	'vue.island': 'vue.island',
}
for capture_prefix, language_name in [('html', 'html'), ('around_php', 'around-php'), ('around_vue', 'around-vue')]:
	for capture, role in html_family.items():
		name = capture_prefix + '.' + capture if capture else capture_prefix
		zed_captures[name] = role if role.startswith('editor.') else f'{language_name}.{role}'
zed_captures |= {
	'php': 'php.variable',
	'php.comment': 'editor.comment',
	'php.tag': 'php.delimiter',
	'php.keyword': 'php.keyword',
	'php.function': 'php.function',
	'php.variable': 'php.variable',
	'php.string': 'php.string',
	'php.number': 'php.number',
	'php.operator': 'php.operator',
	'php.punctuation': 'php.punctuation',
	'css': 'editor.text',
	'css.comment': 'editor.comment',
	'css.property': 'css.property',
	'css.selector': 'css.selector',
	'css.value': 'css.number',
	'css.string': 'css.string',
	'css.keyword': 'css.keyword',
	'css.function': 'css.keyword',
	'css.punctuation': 'css.punctuation',
	'css.variable': 'css.custom-property',
	'js': 'editor.text',
	'js.comment': 'editor.comment',
	'js.variable': 'editor.text',
	'js.keyword': 'javascript.keyword',
	'js.function': 'javascript.function',
	'js.property': 'javascript.property',
	'js.string': 'javascript.string',
	'js.number': 'javascript.number',
	'js.punctuation': 'javascript.punctuation',
	'js.operator': 'javascript.operator',
}


def build_zed_theme(colors):
	def color(reference):
		return hex_color(colors, reference)

	theme = {
		'$schema': 'https://zed.dev/schema/themes/v0.2.0.json',
		'name': 'PE Island Style',
		'author': 'Perpetual Education',
		'themes': [{
			'name': 'PE Island Style',
			'appearance': 'dark',
			'style': {
				'editor.background': color('editor.background'),
				'editor.gutter.background': color('editor.background'),
				'editor.foreground': color('editor.text'),
				'editor.line_number': color('editor.line-number'),
				'editor.active_line_number': color('editor.bright'),
				'editor.active_line.background': color('editor.line-highlight'),
				'editor.indent_guide': color('editor.guide'),
				'editor.indent_guide_active': color('editor.guide-active'),
				# The cursor and selection are the player's: without them, Zed's own blue shows.
				'players': [{
					'cursor': color('editor.cursor'),
					'background': color('editor.cursor'),
					'selection': color('editor.selection'),
				}],
				'syntax': {capture: {'color': color(reference)} for capture, reference in zed_captures.items()},
			},
		}],
	}
	return json.dumps(theme, indent='\t') + '\n'


def build_zed(colors):
	files = {
		'zed/themes/pe-island-style.json': build_zed_theme(colors),
		'zed/extension.toml': (
			'id = "pe-island-style"\nname = "PE Island Style"\nversion = "0.1.0"\nschema_version = 1\n'
			'authors = ["Perpetual Education"]\ndescription = "Syntax colors where every language is its own island."\n'
			'repository = "https://github.com/perpetual-education/island-style"\n'
		),
	}
	for folder, parts in zed_languages.items():
		base = f'zed/languages/{folder}/'
		files[base + 'config.toml'] = parts['config']
		files[base + 'highlights.scm'] = parts['highlights'].strip() + '\n'
		if 'injections' in parts:
			files[base + 'injections.scm'] = parts['injections'].strip() + '\n'
	return files


# =============================================================================
# Everything
# =============================================================================

def build(colors):
	"""Every built file, by its path in the repo."""
	files = {
		'css/island-style.css': build_css(colors),
		'sublime/PE Island Style.sublime-color-scheme': build_sublime(colors),
	}
	files |= build_zed(colors)
	return files


def main():
	files = build(load())
	for path, text in files.items():
		target = root / path
		target.parent.mkdir(parents=True, exist_ok=True)
		target.write_text(text)
	# A language that no longer has injections loses its old file.
	for stale in (root / 'zed/languages').glob('*/injections.scm'):
		if str(stale.relative_to(root)) not in files:
			stale.unlink()
	print(f'built {len(files)} files')


if __name__ == '__main__':
	main()
