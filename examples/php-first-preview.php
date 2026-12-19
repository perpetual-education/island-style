<?php
	$name = $monster['name'];
	$color = $monster['favoriteColor'];

	echo "<article class='monster-preview' data-color='" . $color . "'>";
	echo "<h2>$name</h2>";

	if ($monster['isScary']) {
		echo '<p>Watch out!</p>';
	}

	echo '</article>';
?>
