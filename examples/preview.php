<?php
	// A partial: page.php includes it once for each $monster.
	// The class is the seam: style.css styles .monster-preview, script.js finds it.
	$classes = $monster['isScary'] ? 'monster-preview scary' : 'monster-preview';
?>

<article class='<?=$classes?>'>
	<h2><?=$monster['name']?></h2>

	<p>
		Likes <?=$monster['favoriteColor']?>
	</p>
</article>
