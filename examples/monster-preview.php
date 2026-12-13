<?php
	$name = $monster['name'] ?? 'Unknown Monster';
	$image = $monster['image'] ?? 'default.png';
?>

<!doctype html>

<html lang='en'>
	<head>
		<title><?=$name?></title>

		<style>
			.monster-preview {
				--preview-space: 1.5rem;

				padding: var(--preview-space);
			}
		</style>
	</head>

	<body>
		<article class='monster-preview'>
			<img src='<?=$image?>' alt='' />

			<h2><?=$name?></h2>

			<?php if ($monster['isScary']) { ?>
				<p>Watch out!</p>
			<?php } ?>
		</article>

		<script>
			const name = '<?=$name?>';

			console.log(`${name} is here`);
		</script>
	</body>
</html>
