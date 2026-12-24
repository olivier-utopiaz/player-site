# player.utopiaz.net

Product website of [Player](https://github.com/olivier-utopiaz/player): your radio stations, podcasts and albums in one app.

Static site, no framework, no cookie, no analytics, nothing loaded from another domain.

| Page | French | English |
|---|---|---|
| Home | `/` | `/en/` |
| Privacy (App Store privacy URL) | `/confidentialite/` | `/en/privacy/` |
| Support (App Store support URL) | `/assistance/` | `/en/support/` |
| Legal notice | `/mentions-legales/` | `/en/legal/` |
| Terms of use | `/conditions-utilisation/` | `/en/terms/` |

## Editing texts

All texts live in `tools/build.py` (one dictionary per language). Edit, then regenerate the pages:

```sh
python3 tools/build.py
```

`LEGAL_NAME` is the seller name shown on the App Store; `APP_STORE` holds the App Store links (French and international) of the iPhone and iPad app.

## Lifestyle photos

The "Through your day" section shows `assets/photos/matin.jpg`, `bureau.jpg`, `trajet.jpg` and `soir.jpg` (about 1600 × 1100, JPEG). Until a photo is there, the card shows a coloured gradient.

## 3D animation

`src/scene.js` is the three.js scene (particles that turn into radio waves while scrolling). It is bundled with three.js into `assets/js/scene.min.js`:

```sh
npm i --no-save three@0.187.0
npx esbuild src/scene.js --bundle --minify --format=esm --target=es2020 --outfile=assets/js/scene.min.js
```

The scene respects "reduce motion" and falls back to a gradient without WebGL.

## Preview

```sh
python3 -m http.server 8080   # then open http://localhost:8080
```

## Hosting

GitHub Pages, branch `main`, root folder, custom domain `player.utopiaz.net` (file `CNAME`). DNS: a `CNAME` record `player` → `olivier-utopiaz.github.io`.

## License

GNU GPL v3, like Player. three.js is under the MIT license.
