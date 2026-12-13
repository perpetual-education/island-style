"""python3 -m unittest - checks the colors and that every built file is up to date."""
import unittest

import build


class ColorsTest(unittest.TestCase):

	def test_every_role_names_a_palette_color(self):
		colors = build.load()
		for language_name, language in colors['languages'].items():
			for role, name in build.roles(language).items():
				self.assertIn(name, colors['palette'], f'{language_name}.{role}')

	def test_a_mix_starts_from_a_palette_color(self):
		palette = build.load()['palette']
		for name, value in palette.items():
			if isinstance(value, dict):
				self.assertIn(value['mix'][0], palette, name)

	def test_oklch_turns_into_the_hex_a_browser_shows(self):
		palette = {'orange-400': 'oklch(75% 0.183 55.934)', 'purple-500': 'oklch(62.7% 0.265 303.9)'}
		self.assertEqual(build.to_hex(build.palette_rgba('orange-400', palette)), '#ff8904')
		self.assertEqual(build.to_hex(build.palette_rgba('purple-500', palette)), '#ad46ff')

	def test_a_mix_matches_css_color_mix_in_srgb(self):
		palette = {'blue': '#5b9bd5', 'light': {'mix': ['blue', 75, 'white']}, 'dark': {'mix': ['blue', 80, 'black']}}
		self.assertEqual(build.to_hex(build.palette_rgba('light', palette)), '#84b4e0')
		self.assertEqual(build.to_hex(build.palette_rgba('dark', palette)), '#497caa')

	def test_an_editor_color_keeps_its_alpha(self):
		self.assertEqual(build.to_hex(build.hex_to_rgba('#ffffffb3')), '#ffffffb3')


class BuiltFilesTest(unittest.TestCase):

	def test_every_built_file_is_what_colors_json_makes(self):
		# A difference means a built file was edited by hand, or colors.json changed without
		# a build: change colors.json, then run python3 build.py.
		for path, text in build.build(build.load()).items():
			with self.subTest(path=path):
				self.assertEqual((build.root / path).read_text(), text)

	def test_markup_in_a_php_string_reads_like_the_html_around_php(self):
		css = build.build_css(build.load())
		for piece, role in [('punctuation', 'punctuation'), ('tag', 'tag'), ('attribute', 'attribute'), ('value', 'string')]:
			self.assertIn(f"[data-markup='{piece}'] {{\n\t--code-string-color: var(--island-around-php-{role});\n}}", css)

	def test_every_rule_takes_its_color_from_a_role(self):
		for rule in build.sublime_rules:
			if isinstance(rule, tuple):
				group, role = rule[2].split('.', 1)
				self.assertTrue(group == 'editor' or role in build.load()['languages'][group], rule[0])
		for capture, reference in build.zed_captures.items():
			group, role = reference.split('.', 1)
			self.assertTrue(group == 'editor' or role in build.load()['languages'][group], capture)


if __name__ == '__main__':
	unittest.main()
