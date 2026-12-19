<?php
	// The same page as html-first.php, the other way round: PHP all the way
	// down, and each piece of HTML echoed as a string

	// The data lives in one file
	$json = file_get_contents('monsters.json');
	$monsters = json_decode($json, true);
	$title = 'Monster Gallery';

	echo '<h1>' . $title . '</h1>';

	// The same preview for every monster
	echo "<ul class='monster-list' role='list'>";

	foreach ($monsters as $monster) {
		echo "<li class='monster'>";
		include('php-first-preview.php');
		echo '</li>';
	}

	echo '</ul>';
?>
