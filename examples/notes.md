# Monster notes

Every monster is a card. The markup:

```html
<article class='monster-card'>
	<h2>Grumble</h2>
</article>
```

Its style:

```css
.monster-card {
	--card-space: 1.5rem;

	padding: var(--card-space);
}
```

The PHP that writes one for each monster:

```php
<?php foreach ($monsters as $monster) { ?>
	<h2><?=$monster['name']?></h2>
<?php } ?>
```

And the click, once for the whole list:

```js
list.addEventListener('click', function (event) {
	const card = event.target.closest('.monster-card');
});
```
