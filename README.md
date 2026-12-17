# uwu.directory

Link page for **UwU Underground**, served at <https://uwu.directory> by GitHub Pages.

Built on [LittleLink](https://github.com/sethcottle/littlelink) (MIT, see `LICENSE.md`).

## Editing links

All buttons are in `index.html`, inside `<nav class="button-stack">`. Each one is a single line:

```html
<a class="button button-spotify" href="https://..." target="_blank" rel="noopener"><img class="icon" aria-hidden="true" src="images/icons/spotify.svg" alt="">Spotify</a>
```

- Brand colors live in `css/brands.css`. Upstream classes are at the top; the custom ones added for this site (TIDAL, Deezer, iHeart, Shazam, Beatport, Musixmatch, Freefy) are at the bottom.
- Icons are in `images/icons/`. The TIDAL, Deezer, iHeartRadio, Shazam and Beatport logos come from [Simple Icons](https://simpleicons.org) (CC0), recolored to match the button text.
- Push to `main` to deploy. GitHub Pages publishes from the repo root.

## Preview locally

```sh
python3 -m http.server 8000
# open http://localhost:8000
```
