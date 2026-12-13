<?php
	// One page, four files: the data, a partial for each card, the styles, the script
	$title = 'Monster Gallery';
	$monsters = json_decode(file_get_contents('monsters.json'), true);
?>

<!doctype html>

<html lang='en'>
	<head>
		<title><?=$title?></title>

		<link rel='stylesheet' href='style.css' />
	</head>

	<body>
		<h1><?=$title?></h1>

		<ul class='monster-list'>
			<?php foreach ($monsters as $monster) { ?>
				<li>
					<?php include('card.php'); ?>
				</li>
			<?php } ?>
		</ul>

		<script src='script.js'></script>
	</body>
</html>
