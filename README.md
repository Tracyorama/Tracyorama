<div align="center">
<pre>
          .:'
      __ :'__
   .'`__`-'__``.
  :          .-'
  : Καλλίστῃ  :
   :         `-;
    `.__.-.__.'
</pre>

<sub>Apple outline by Joan Stark (jgs), 1996</sub>
</div>

[<img src="assets/icepick.png" height="21" alt="ice pick" align="absmiddle" style="vertical-align:middle"> Buy me a lobotomy](https://buymeacoffee.com/tracyorama)

## About Termux

Termux gives you a Linux terminal on Android. Get it from [F-Droid](https://f-droid.org/packages/com.termux/) or [GitHub](https://github.com/termux/termux-app), not the Play Store. The Play Store copy is old and does not work well.

## Neofetch with the Kallisti apple

Neofetch shows a small picture beside your system details. This guide makes the Kallisti apple that picture.

1. Install neofetch:

```
pkg install neofetch
```

If it is already installed, Termux tells you.

2. Get the apple file. Open `termux/kallisti.txt` in this repo and save a copy of it as `kallisti.txt` in your home folder.
3. Run neofetch one time:

```
neofetch --ascii ~/kallisti.txt
```

Look at the screen. The apple shows on the left. The Greek word sits inside the apple. The details show on the right.

4. Show it every time you open Termux. Add one line to your shell file:

```
echo 'neofetch --ascii ~/kallisti.txt' >> ~/.bashrc
```

Close Termux and open it again. The apple shows at the start.

To stop it, remove the line from your shell file:

```
sed -i '/kallisti.txt/d' ~/.bashrc
```

More notes and the file list are in [termux/NEOFETCH-HOWTO.md](termux/NEOFETCH-HOWTO.md).

Want GitHub stats next to the Kallisti apple? See [NEOFETCH-GITHUB-STATS-HOWTO](termux/NEOFETCH-GITHUB-STATS-HOWTO.md).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="dark_mode.svg" />
  <source media="(prefers-color-scheme: light)" srcset="light_mode.svg" />
  <img alt="Tracyorama's GitHub profile" src="dark_mode.svg" />
</picture>

<div align="center">
<sub>Card made with <a href="https://gh.crafter.run">gh.crafter.run</a></sub><br>
<sub>This card does not show well in Termux. See below for a card made for Termux.</sub>
</div>

<div align="center">
<img alt="gh-ascii card in Termux" src="termux/gh-ascii-card.svg" width="400" />
<sub>Card made with <a href="https://www.npmjs.com/package/@sachinthapa572/gh-ascii">gh-ascii</a> by sachinthapa572, in Termux</sub>
</div>

## How to get this card in Termux

1. Install Node.js:

```
pkg install nodejs
```

2. Install the package:

```
npm install -g @sachinthapa572/gh-ascii --force --ignore-scripts
```

The package uses a program called onnxruntime that has no build for Android. `--ignore-scripts` skips that part. `--force` lets the install finish.

3. Run it:

```
npx --yes @sachinthapa572/gh-ascii Tracyorama --no-cutout
```

`--no-cutout` keeps the full avatar. Without it the avatar gets a cut-out shape.

4. Make it short. Add one line to your shell file:

```
echo "alias gh-ascii='npx --yes @sachinthapa572/gh-ascii'" >> ~/.bashrc
source ~/.bashrc
```

Then type this to see the card:

```
gh-ascii Tracyorama --no-cutout
```

More options and credits are in [termux/GH-ASCII-HOWTO.md](termux/GH-ASCII-HOWTO.md).

## Gentoo on Termux

Run Gentoo Linux inside Termux on an Android phone with proot-distro, no root. My tested guide is here: [gentoo-on-termux](https://github.com/Tracyorama/gentoo-on-termux)
