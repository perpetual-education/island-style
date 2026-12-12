const monster = {
	name: 'Grumble',
	favoriteColor: 'green',
	isScary: false,
};

function describe(monster) {
	const mood = monster.isScary ? 'scary' : 'friendly';

	return `${monster.name} is ${mood} and likes ${monster.favoriteColor}.`;
}

// One listener on the list, not one on every card
document.querySelector('.monster-list').addEventListener('click', function (event) {
	const card = event.target.closest('.monster-card');

	if (card) {
		card.classList.toggle('is-open');
	}
});
