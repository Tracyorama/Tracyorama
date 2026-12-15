# The GitHub ASCII card in Termux: gh-ascii

gh-ascii draws your GitHub profile as an ASCII picture in the terminal.
It shows your avatar on one side and your live GitHub numbers on the other.

## 1. Install Node.js

```
pkg install nodejs
```

## 2. Install the package

```
npm install -g @sachinthapa572/gh-ascii --force --ignore-scripts
```

The package uses a program called onnxruntime that has no build for Android.
`--ignore-scripts` skips that part. `--force` lets the install finish.

## 3. Run it

```
npx --yes @sachinthapa572/gh-ascii Tracyorama --no-cutout
```

`--no-cutout` keeps the full avatar. Without it the avatar gets a cut-out shape.

## 4. Make it short

Add one line to your shell file:

```
echo "alias gh-ascii='npx --yes @sachinthapa572/gh-ascii'" >> ~/.bashrc
source ~/.bashrc
```

Then type this to see the card:

```
gh-ascii Tracyorama --no-cutout
```

## Options

- `--theme dark` or `--theme light` - colors for your terminal.
- `--cols 40` to `--cols 160` - how wide the card can be.
- `--side-by-side` or `--stacked` - put the avatar and the numbers beside or above each other.
- `--no-color` - plain text, no colors.

## Notes

- The card reads your GitHub Website field for the website line. That is https://flow.page/tracyorama on your profile.
- The card is easy to read on a phone screen. That is why it replaced the wide repo card.

## Credits

- gh-ascii by sachinthapa572. MIT licence. Package page: https://www.npmjs.com/package/@sachinthapa572/gh-ascii
- The Kallisti apple in `termux/kallisti.txt` and `termux/apple.txt` follows the ASCII art of Joan Stark (jgs), 1996.
- Neofetch is free software under the MIT licence.
