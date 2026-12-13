<?php
	// Logic on top: get the data ready, then a clean template below
	$title = 'Monster Gallery';

	$monsters = [
		['name' => 'Grumble', 'color' => 'green', 'isScary' => false],
		['name' => 'Nibbles', 'color' => 'purple', 'isScary' => true],
	];
?>

<!doctype html>

<html lang='en'>
	<head>
		<title><?=$title?></title>

		<style>
			.monster-preview {
				--preview-space: 1.5rem;

				padding: var(--preview-space);
				border: 1px solid currentColor;

				&.scary {
					border-color: crimson;
				}
			}
		</style>
	</head>

	<body>
		<h1><?=$title?></h1>

		<ul class='monster-list'>
			<?php foreach ($monsters as $monster) { ?>
				<li class='monster'>
					<article class='monster-preview <?=$monster['isScary'] ? 'scary' : ''?>'>
						<h2><?=$monster['name']?></h2>

						<p>Likes <?=$monster['color']?></p>
					</article>
				</li>
			<?php } ?>
		</ul>

		<script>
			// One listener on the list, not one on every monster
			const list = document.querySelector('.monster-list');

			list.addEventListener('click', function (event) {
				const preview = event.target.closest('.monster-preview');

				if (preview) {
					preview.classList.toggle('is-open');
				}
			});
		</script>
	</body>
</html>
