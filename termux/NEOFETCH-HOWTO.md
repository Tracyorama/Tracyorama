# Neofetch with the Kallisti apple

Neofetch shows a small picture beside your system details.
This guide makes the Kallisti apple that picture.

## 1. Install neofetch

```
pkg install neofetch
```

If it is already installed, Termux tells you.

## 2. Get the apple file

Open the file in this repo:

```
termux/kallisti.txt
```

Save a copy of it as kallisti.txt in your home folder.

## 3. Run neofetch one time

```
neofetch --ascii ~/kallisti.txt
```

Look at the screen. The apple shows on the left.
The Greek word sits inside the apple.
The details show on the right.

## 4. Show it every time you open Termux

Add one line to your shell file:

```
echo 'neofetch --ascii ~/kallisti.txt' >> ~/.bashrc
```

Close Termux and open it again. The apple shows at the start.

## Stop it

Remove the line from your shell file:

```
sed -i '/kallisti.txt/d' ~/.bashrc
```

## Notes

- The apple is 16 letters wide. The details fit beside it.
- Greek letters take one space each, the same as Latin letters.
- If one line of the apple looks short, add one space before the `:` on that line.
- If the details run past the right edge, turn the phone sideways.
- The full card from the repo is 1072 pixels wide. It is too wide for a phone screen. That is why the apple is the logo here.

## Files

- `termux/kallisti.txt` - the apple, for neofetch.
- `termux/apple.txt` - the apple with the credit line, for reading.

# The GitHub ASCII card: gh-ascii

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
