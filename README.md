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
