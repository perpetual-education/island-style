<script setup>
	import { computed } from 'vue';

	const props = defineProps({
		monster: Object,
	});

	defineEmits(['pet']);

	const name = computed(function () {
		return props.monster.name ?? 'Unknown Monster';
	});
</script>

<template>
	<article class='monster-preview' :class='{ scary: monster.isScary }'>
		<h2>{{name}}</h2>

		<p v-if='monster.favoriteColor'>Likes {{monster.favoriteColor}}</p>

		<button type='button' @click='$emit("pet")'>Pet {{name}}</button>
	</article>
</template>

<style scoped>
	.monster-preview {
		padding: var(--space-large);

		&.scary {
			border: 1px solid var(--ink-error);
		}
	}
</style>
