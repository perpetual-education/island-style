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
			.monster-card {
				--card-space: 1.5rem;

				padding: var(--card-space);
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
				<li class='monster-card <?=$monster['isScary'] ? 'scary' : ''?>'>
					<h2><?=$monster['name']?></h2>

					<p>Likes <?=$monster['color']?></p>
				</li>
			<?php } ?>
		</ul>

		<script>
			// One listener on the list, not one on every card
			const list = document.querySelector('.monster-list');

			list.addEventListener('click', function (event) {
				const card = event.target.closest('.monster-card');

				if (card) {
					card.classList.toggle('is-open');
				}
			});
		</script>
	</body>
</html>
