<script setup>
	import { computed } from 'vue';

	const props = defineProps({
		monster: Object,
	});

	const emit = defineEmits(['pet']);

	const mood = computed(function () {
		return props.monster.isScary ? 'scary' : 'friendly';
	});
</script>

<template>
	<article class='monster-card' :class='mood'>
		<h2>{{monster.name}}</h2>

		<ul v-if='monster.friends.length'>
			<li v-for='friend in monster.friends' :key='friend'>
				{{friend}}
			</li>
		</ul>

		<button type='button' @click='emit("pet")'>
			Pet {{monster.name}}
		</button>
	</article>
</template>

<style scoped>
	.monster-card {
		--card-space: 1.5rem;

		padding: var(--card-space);

		&.scary {
			border: 1px solid crimson;
		}
	}
</style>
