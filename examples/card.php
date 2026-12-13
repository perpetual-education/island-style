<?php
	// A partial: page.php includes it once for each $monster.
	// The class is the seam: style.css styles .monster-card, script.js finds it.
	$classes = $monster['isScary'] ? 'monster-card scary' : 'monster-card';
?>

<article class='<?=$classes?>'>
	<h2><?=$monster['name']?></h2>

	<p>
		Likes <?=$monster['favoriteColor']?>
	</p>
</article>
