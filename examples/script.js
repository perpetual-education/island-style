const monster = {
	name: 'Grumble',
	favoriteColor: 'green',
	isScary: false,
};

function describe(monster) {
	const mood = monster.isScary ? 'scary' : 'friendly';

	return `${monster.name} is ${mood} and likes ${monster.favoriteColor}.`;
}

// One listener on the list, not one on every monster
const list = document.querySelector('.monster-list');

list.addEventListener('click', function (event) {
	const preview = event.target.closest('.monster-preview');

	if (preview) {
		preview.classList.toggle('is-open');
	}
});
