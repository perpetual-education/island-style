"""Builds the Zed extension for PE Island Style: python3 zed/build.py

Why it's more than a theme: a Zed theme colors code by what each piece is
(a tag, a string), never by which language it's in. So each language here is
our own, using the grammar Zed already has, with every color name starting
with its language: php.keyword, around_php.tag, css.variable, vue.island.
A theme key matches by prefix (php.function also colors php.function.call),
and PHP hands its HTML to a language of its own, "HTML around PHP", so that
HTML can be sky while a plain .html file stays orange.

In Zed, when two patterns catch the same piece, the later one wins, so the
quiet doors (doctype, style, script, template) come last.

The query files are written here, not copied from Zed, so they're ours to
share.
"""
import json
from pathlib import Path

out = Path(__file__).parent

ground = '#0e0a12'
text = '#ffffffb3'
bright = '#ffffff'
comment = '#ffffff66'
c = {
	'html-tag': '#ff8904', 'html-attribute': '#ffb86a', 'html-string': '#ffd6a8', 'html-punctuation': '#ff6900',
	'around-php-tag': '#00bcff', 'around-php-attribute': '#74d4ff', 'around-php-string': '#b8e6fe', 'around-php-punctuation': '#00a6f4',
	'around-vue-tag': '#00d5be', 'around-vue-attribute': '#46edd5', 'around-vue-string': '#96f7e4', 'around-vue-punctuation': '#00bba7',
	'php-keyword': '#c27aff', 'php-function': '#dab2ff', 'php-variable': '#e9d4ff', 'php-string': '#f3e8ff', 'php-punctuation': '#ad46ff',
	'css-property': '#50a2ff', 'css-selector': '#8ec5ff', 'css-string': '#bedbff', 'css-keyword': '#2b7fff', 'css-custom-property': '#fda5d5',
	'js-keyword': '#fdc700', 'js-function': '#ffdf20', 'js-string': '#fff085', 'js-number': '#f0b100',
	'vue': '#05df72', 'vue-island': '#7bf1a8',
}


def html_highlights(lang, doors):
	"""HTML in lang's colors, with the doors quiet."""
	q = f"""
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
		q += f"""
({door} (start_tag) @wall)
({door} (end_tag) @wall)
({door} (start_tag (tag_name) @wall))
({door} (end_tag (tag_name) @wall))
({door} (start_tag (attribute (attribute_name) @{lang}.attribute)))
({door} (start_tag (attribute (quoted_attribute_value) @{lang}.string)))
"""
	return q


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


def injections(javascript):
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

brackets = 'brackets = [\n\t{ start = "{", end = "}", close = true, newline = true },\n\t{ start = "[", end = "]", close = true, newline = true },\n\t{ start = "(", end = ")", close = true, newline = true },\n]\n'


def config(name, grammar, suffixes, comments):
	return f'name = "{name}"\ngrammar = "{grammar}"\npath_suffixes = {json.dumps(suffixes)}\n{comments}\n{brackets}'


html_comments = 'block_comment = ["<!-- ", " -->"]'
c_comments = 'line_comments = ["// "]\nblock_comment = ["/* ", " */"]'

languages = {
	'php-islands': {
		'config': config('PHP Islands', 'php', ['php', 'phtml'], c_comments + '\nword_characters = ["$"]'),
		'highlights': php_highlights,
		'injections': php_injections,
	},
	'html-around-php': {
		'config': config('HTML around PHP', 'html', [], html_comments),
		'highlights': html_highlights('around_php', ['script_element', 'style_element']) + '\n(doctype) @wall\n',
		'injections': injections('JavaScript Islands'),
	},
	'html-islands': {
		'config': config('HTML Islands', 'html', ['html', 'htm'], html_comments),
		'highlights': html_highlights('html', ['script_element', 'style_element']) + '\n(doctype) @wall\n',
		'injections': injections('JavaScript Islands'),
	},
	'css-islands': {
		'config': config('CSS Islands', 'css', ['css'], 'block_comment = ["/* ", " */"]'),
		'highlights': css_highlights,
	},
	'javascript-islands': {
		# Zed's JavaScript grammar is the one it calls tsx.
		'config': config('JavaScript Islands', 'tsx', ['js', 'mjs'], c_comments),
		'highlights': js_highlights,
	},
	'javascript-in-vue': {
		'config': config('JavaScript in Vue', 'tsx', [], c_comments),
		'highlights': js_in_vue_highlights,
	},
	'vue-islands': {
		'config': config('Vue Islands', 'vue', ['vue'], html_comments),
		'highlights': vue_highlights,
		'injections': injections('JavaScript in Vue'),
	},
}


def family(lang, colors):
	return {(lang + '.' + key if key else lang): color for key, color in colors.items()}


syntax = {
	'comment': comment,
	'wall': text,
	'plain': text,
	'vue': c['vue'],
	'vue.island': c['vue-island'],
}
for lang, name in [('html', 'html'), ('around_php', 'around-php'), ('around_vue', 'around-vue')]:
	syntax |= family(lang, {'': text, 'punctuation': c[name + '-punctuation'], 'tag': c[name + '-tag'], 'attribute': c[name + '-attribute'], 'string': c[name + '-string']})
syntax |= family('php', {
	'': c['php-variable'], 'comment': comment, 'tag': c['php-punctuation'], 'keyword': c['php-keyword'], 'function': c['php-function'],
	'variable': c['php-variable'], 'string': c['php-string'], 'number': c['php-function'], 'operator': c['php-function'], 'punctuation': c['php-punctuation'],
})
syntax |= family('css', {
	'': text, 'comment': comment, 'property': c['css-property'], 'selector': c['css-selector'], 'value': c['css-selector'], 'string': c['css-string'],
	'keyword': c['css-keyword'], 'function': c['css-keyword'], 'punctuation': c['css-keyword'], 'variable': c['css-custom-property'],
})
syntax |= family('js', {
	'': text, 'comment': comment, 'variable': text, 'keyword': c['js-keyword'], 'function': c['js-function'], 'property': c['js-function'],
	'string': c['js-string'], 'number': c['js-number'], 'punctuation': c['js-number'], 'operator': c['js-keyword'],
})

theme = {
	'$schema': 'https://zed.dev/schema/themes/v0.2.0.json',
	'name': 'PE Island Style',
	'author': 'Perpetual Education',
	'themes': [{
		'name': 'PE Island Style',
		'appearance': 'dark',
		'style': {
			'editor.background': ground,
			'editor.gutter.background': ground,
			'editor.foreground': text,
			'editor.line_number': '#ffffff40',
			'editor.active_line_number': bright,
			'editor.active_line.background': '#ffffff0d',
			'editor.indent_guide': '#ffffff14',
			'editor.indent_guide_active': '#ffffff33',
			'syntax': {name: {'color': color} for name, color in syntax.items()},
		},
	}],
}

(out / 'themes').mkdir(exist_ok=True)
(out / 'themes/pe-island-style.json').write_text(json.dumps(theme, indent='\t') + '\n')
(out / 'extension.toml').write_text(
	'id = "pe-island-style"\nname = "PE Island Style"\nversion = "0.1.0"\nschema_version = 1\n'
	'authors = ["Perpetual Education"]\ndescription = "Syntax colors where every language is its own island."\n'
	'repository = "https://github.com/perpetual-education/island-style"\n'
)
for folder, files in languages.items():
	d = out / 'languages' / folder
	d.mkdir(parents=True, exist_ok=True)
	(d / 'config.toml').write_text(files['config'])
	(d / 'highlights.scm').write_text(files['highlights'].strip() + '\n')
	if 'injections' in files:
		(d / 'injections.scm').write_text(files['injections'].strip() + '\n')
	elif (d / 'injections.scm').exists():
		(d / 'injections.scm').unlink()
print('built', out)
