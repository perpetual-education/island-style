<?php
	$name = $monster['name'];
	$color = $monster['favoriteColor'];
?>

<article class='monster-preview' data-color='<?=$color?>'>
	<h2><?=$name?></h2>

	<?php if ($monster['isScary']): ?>
		<p>Watch out!</p>
	<?php endif; ?>
</article>
