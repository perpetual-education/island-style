<script setup>
	import { computed } from 'vue';

	const props = defineProps({
		monster: Object,
	});

	const emit = defineEmits(['pet']);

	const name = computed(function () {
		return props.monster.name ?? 'Unknown Monster';
	});
</script>

<template>
	<article class='monster-card' :class='{ scary: monster.isScary }'>
		<h2>{{name}}</h2>

		<p v-if='monster.favoriteColor'>
			Favorite color: {{monster.favoriteColor}}
		</p>

		<ul v-if='monster.friends'>
			<li v-for='friend in monster.friends' :key='friend'>
				{{friend}}
			</li>
		</ul>

		<button type='button' @click='emit("pet")'>
			Pet {{name}}
		</button>
	</article>
</template>

<style scoped>
	.monster-card {
		--card-space: 1.5rem;

		display: grid;
		gap: var(--card-space);
		padding: var(--card-space);

		&.scary {
			border: 1px solid crimson;
		}
	}
</style>
