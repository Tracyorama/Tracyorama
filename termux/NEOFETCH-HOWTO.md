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

` and `termux/apple.txt` follows the ASCII art of Joan Stark (jgs), 1996.
- Neofetch is free software under the MIT licence.
