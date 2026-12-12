<?php

const MAX_MONSTERS = 12;

// Where the monsters come from doesn't matter to the page
function getMonsters(string $file = 'monsters.json'): array {
	$json = file_get_contents($file);
	$monsters = json_decode($json, true) ?? [];

	return array_slice($monsters, 0, MAX_MONSTERS);
}

foreach (getMonsters() as $monster) {
	echo "<li class='monster'>{$monster['name']}</li>";
}
