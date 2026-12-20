"""
Build the 'PE Island Style Recipe' Sublime scheme from recipe.json.

    python3 build_recipe.py

It takes the classic scheme (sublime/PE Island Style.sublime-color-scheme, built
by build.py from colors.json), keeps every rule as it is, and replaces only the
colors its variables name, each worked out from the recipe: a language's hue,
the step its role sits on, and that step's lightness and chroma. Sublime can't
read OKLCH, so each color is turned into hex here, with its chroma eased down
until it fits the screen's colors, the way a browser does.

The classic scheme and colors.json are untouched: both schemes can sit side by
side, and you switch in Preferences > Select Color Scheme.
"""

import json
import math
import re
from pathlib import Path

HERE = Path(__file__).parent
CLASSIC = HERE / 'sublime' / 'PE Island Style.sublime-color-scheme'


def oklch_to_linear_rgb(lightness, chroma, hue):
	angle = math.radians(hue)
	a = chroma * math.cos(angle)
	b = chroma * math.sin(angle)

	l_ = lightness + 0.3963377774 * a + 0.2158037573 * b
	m_ = lightness - 0.1055613458 * a - 0.0638541728 * b
	s_ = lightness - 0.0894841775 * a - 1.2914855480 * b

	l, m, s = l_ ** 3, m_ ** 3, s_ ** 3

	return (
		4.0767416621 * l - 3.3077115913 * m + 0.2309699292 * s,
		-1.2684380046 * l + 2.6097574011 * m - 0.3413193965 * s,
		-0.0041960863 * l - 0.7034186147 * m + 1.7076147010 * s,
	)


def mix(matrix, vector):
	return tuple(sum(weight * value for weight, value in zip(row, vector)) for row in matrix)


# Sublime on a Mac draws a scheme's hex colors as Display P3, the screen's own wider color
# space, not as sRGB the way the web does (measured 2026-12-19: #e0baff in the scheme showed
# as #e8b8ff on screen, exactly what sRGB numbers read as P3 come to). Chrome draws an OKLCH
# color in P3 on the same screen. So the colors are worked out in P3 and written as P3, and
# Sublime shows what the jig shows.
SRGB_TO_XYZ = ((0.4124564, 0.3575761, 0.1804375), (0.2126729, 0.7151522, 0.0721750), (0.0193339, 0.1191920, 0.9503041))
XYZ_TO_P3 = ((2.4934969, -0.9313836, -0.4027108), (-0.8294890, 1.7626641, 0.0236247), (0.0358458, -0.0761724, 0.9568845))
P3_TO_XYZ = ((0.4865709, 0.2656677, 0.1982173), (0.2289746, 0.6917385, 0.0792869), (0.0, 0.0451134, 1.0439444))
XYZ_TO_SRGB = ((3.2404542, -1.5371385, -0.4985314), (-0.9692660, 1.8760108, 0.0415560), (0.0556434, -0.2040259, 1.0572252))


def oklch_to_linear_p3(lightness, chroma, hue):
	return mix(XYZ_TO_P3, mix(SRGB_TO_XYZ, oklch_to_linear_rgb(lightness, chroma, hue)))


def linear_p3_to_oklab(p3):
	return linear_rgb_to_oklab(mix(XYZ_TO_SRGB, mix(P3_TO_XYZ, p3)))


def fits(rgb):
	return all(-0.0001 <= channel <= 1.0001 for channel in rgb)


def encode(channel):
	channel = min(max(channel, 0), 1)

	if channel <= 0.0031308:
		return 12.92 * channel

	return 1.055 * channel ** (1 / 2.4) - 0.055


def linear_rgb_to_oklab(rgb):
	r, g, b = rgb
	l = 0.4122214708 * r + 0.5363325363 * g + 0.0514459929 * b
	m = 0.2119034982 * r + 0.6806995451 * g + 0.1073969566 * b
	s = 0.0883024619 * r + 0.2817188376 * g + 0.6299787005 * b
	l_, m_, s_ = (math.copysign(abs(value) ** (1 / 3), value) for value in (l, m, s))

	return (
		0.2104542553 * l_ + 0.7936177850 * m_ - 0.0040720468 * s_,
		1.9779984951 * l_ - 2.4285922050 * m_ + 0.4505937099 * s_,
		0.0259040371 * l_ + 0.7827717662 * m_ - 0.8086757660 * s_,
	)


def clip(rgb):
	return tuple(min(max(channel, 0), 1) for channel in rgb)


def to_screen(lightness, chroma, hue):
	"""
	Bring a color the screen can't show back onto it the way browsers do (CSS Color 4's
	gamut mapping): lower its chroma only until clipping what's left is too small to see
	(0.02 in OKLab), so a saturated color stays as saturated as it can.
	"""
	rgb = oklch_to_linear_p3(lightness, chroma, hue)

	if fits(rgb):
		return rgb

	just_noticeable = 0.02
	low, high = 0.0, chroma
	starts_inside = True
	clipped = clip(rgb)

	while high - low > 0.0001:
		middle = (low + high) / 2
		candidate = oklch_to_linear_p3(lightness, middle, hue)

		if starts_inside and fits(candidate):
			low = middle
			continue

		clipped = clip(candidate)
		difference = math.dist(linear_p3_to_oklab(clipped), linear_p3_to_oklab(candidate))

		if difference < just_noticeable:
			if just_noticeable - difference < 0.0001:
				return clipped
			starts_inside = False
			low = middle
		else:
			high = middle

	return clipped


def oklch_to_hex(lightness, chroma, hue):
	rgb = to_screen(lightness, chroma, hue)

	return '#' + ''.join(f'{round(encode(channel) * 255):02x}' for channel in rgb)


def steps(scale):
	"""Five steps from the center and the interval: step 1 is the lightest."""
	return [scale['center'] + place * scale['interval'] for place in (2, 1, 0, -1, -2)]


def build(recipe):
	scale = recipe['scale']
	lightnesses = steps(scale)
	colors = {}

	for role, place in recipe['roles'].items():
		if role == 'about':
			continue
		language, part, step = place
		family = recipe['languages'][language]
		hue = family['main'] if part == 'main' else family['secondary']
		lightness = lightnesses[step - 1] + family.get('center', 0)
		chroma = scale['chromas'][step - 1] * scale['chroma']
		colors[role] = oklch_to_hex(lightness, chroma, hue)

	background = recipe['background']
	colors['editor-background'] = oklch_to_hex(background['lightness'], background['chroma'], background['hue'])

	comments = recipe['comments']
	colors['editor-comment'] = oklch_to_hex(comments['lightness'], comments['chroma'], comments['hue'])

	return colors


def write_scheme(colors, name='Recipe'):
	text = CLASSIC.read_text()
	path = HERE / 'sublime' / f'PE Island Style {name}.sublime-color-scheme'

	for color, value in colors.items():
		pattern = re.compile(r'^(\t\t"' + re.escape(color) + r'":\s*)"[^"]*"', re.MULTILINE)
		text, count = pattern.subn(r'\g<1>"' + value + '"', text, count=1)
		if count != 1:
			raise SystemExit(f'{color}: not found in the classic scheme')

	text = text.replace('"name": "PE Island Style"', f'"name": "PE Island Style {name}"', 1)
	text = text.replace(
		'// Built from colors.json by build.py',
		'// The recipe version: built from recipe.json by build_recipe.py (the classic is built from colors.json by build.py)',
		1,
	)

	path.write_text(text)

	return path


def with_changes(recipe, changes):
	"""The recipe with a variant's few numbers changed, one level deep (scale, background...)."""
	changed = json.loads(json.dumps(recipe))

	for section, values in changes.items():
		changed[section].update(values)

	return changed


if __name__ == '__main__':
	recipe = json.loads((HERE / 'recipe.json').read_text())

	for name, changes in recipe['variants'].items():
		if name == 'about':
			continue
		colors = build(with_changes(recipe, changes))
		path = write_scheme(colors, name)
		print(f'wrote {path.relative_to(HERE)} ({len(colors)} colors)')
