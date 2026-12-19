<?php
	// The data lives in one file
	$json = file_get_contents('monsters.json');
	$monsters = json_decode($json, true);
	$title = 'Monster Gallery';
?>

<h1><?=$title?></h1>

<!-- The same preview for every monster -->
<ul class='monster-list' role='list'>
	<?php foreach ($monsters as $monster): ?>
		<li class='monster'>
			<?php include('html-first-preview.php'); ?>
		</li>
	<?php endforeach; ?>
</ul>
