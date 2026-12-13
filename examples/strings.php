<?php

$name = 'Grumble';
$color = 'green';

// Markup in a string: PHP sees one string, the browser sees HTML
echo "<h2 class='monster-name'>$name</h2>";

// Joined from pieces: each piece is only part of a tag
echo '<p class="likes">Likes ' . $color . '</p>';

// A heredoc: a whole block of markup, with the variables inside
$preview = <<<HTML
	<article class='monster-preview'>
		<h2>{$name}</h2>

		<p>Likes {$color}</p>
	</article>
	HTML;

echo $preview;

// printf: the markup with blanks, then what goes in them
printf(
	"<li class='monster'>%s likes %s</li>",
	$name,
	$color,
);
