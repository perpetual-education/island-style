# PE Island Style

Syntax colors where every language is its own island, for Perpetual Education's courses: the same colors in Sublime Text, Zed and on the web. What it is and who it's for: [README.md](README.md).

**The goal, which decides the rest:** a student sees where one language stops and the next starts, and sees the same colors in a lesson and in their editor. A change that makes one editor prettier but different from the others is the wrong change.

## How it's built

- Every color is set once, in [colors.json](colors.json). `python3 build.py` writes the Sublime scheme, the Zed extension and [css/island-style.css](css/island-style.css) from it.
- Never edit a built file by hand: change `colors.json` or `build.py`, then build. `python3 -m unittest` fails if a built file doesn't match.
- Each part has a note beside it saying what it's for, what we decided and what we tried: [sublime/README.md](sublime/README.md), [zed/README.md](zed/README.md).

## The examples

[examples/](examples) is the shared test set: the same files are opened in each editor and shown on the web, and they have to read the same. Code in them is written the way students should write it:

- PHP's short echo and Vue's interpolation are tight: `<?=$name?>`, `{{name}}`. An object in a binding keeps its spaces: `:class='{ scary: monster.isScary }'`.
- Lines stay narrow: a long element's content goes on its own line.
- Names say what a thing does, not how it looks: a monster *preview*, not a card.
- Values are tokens, not raw numbers: `var(--space-large)`.

## Notes that stay on this computer

`next-up.md` (where we stopped) and `future.md` (ideas not for now) are gitignored, so working notes never reach the public repo.
