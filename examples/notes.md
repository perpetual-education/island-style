# Monster notes

Every monster gets a preview. The markup:

```html
<article class='monster-preview'>
	<h2>Grumble</h2>
</article>
```

Its style:

```css
.monster-preview {
	--preview-space: 1.5rem;

	padding: var(--preview-space);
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
	const preview = event.target.closest('.monster-preview');
});
```
