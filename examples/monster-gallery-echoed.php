<?php
// The same page as monster-gallery.php, written the way most people start:
// the logic and the markup woven together, and every tag, style and script
// inside a PHP string. It runs, and it draws the same page.

$title = 'Monster Gallery';

$monsters = [
	['name' => 'Grumble', 'color' => 'green', 'isScary' => false],
	['name' => 'Nibbles', 'color' => 'purple', 'isScary' => true],
	['name' => "O'Malley", 'color' => 'orange', 'isScary' => true],
];

$scaryCount = 0;

echo "<!doctype html>\n";
echo "<html lang=\"en\">\n";
echo "<head>\n";
echo "<title>" . $title . " (" . count($monsters) . ")</title>\n";
echo "<style>\n";
echo ".monster-preview { --preview-space: 1.5rem; padding: var(--preview-space); border: 1px solid currentColor; }\n";
echo ".monster-preview.scary { border-color: crimson; }\n";
echo "</style>\n";
echo "</head>\n";
echo "<body>\n";
echo '<h1>' . $title . '</h1>';

if (count($monsters) > 0) {
	echo "<ul class='monster-list'>";

	foreach ($monsters as $i => $monster) {
		if ($monster['isScary']) {
			$scaryCount++;
		}

		echo "<li class='monster" . ($i == 0 ? ' first' : '') . "'>";
		echo "<article class=\"monster-preview " . ($monster['isScary'] ? 'scary' : '') . "\" data-index='$i' onclick=\"toggleMonster(this, '" . addslashes($monster['name']) . "')\">";
		echo "<h2 style='color: " . $monster['color'] . "'>{$monster['name']}</h2>";

		if ($monster['isScary']) {
			echo '<p>Likes ' . $monster['color'] . '. <strong>Watch out!</strong></p>';
		} else {
			echo "<p>Likes $monster[color]</p>";
		}

		echo '</article></li>';
	}

	echo '</ul>';
	echo "<p>" . $scaryCount . " of " . count($monsters) . " are scary.</p>";
} else {
	echo "<p>No monsters yet.</p>";
}

echo "<script>\n";
echo "var total = " . count($monsters) . ";\n";
echo "function toggleMonster(el, name) {\n";
echo "\tel.classList.toggle('is-open');\n";
echo "\tconsole.log(name + ' clicked, ' + total + ' monsters on the page');\n";
echo "}\n";
echo "</script>\n";
echo "</body>\n";
echo "</html>\n";
