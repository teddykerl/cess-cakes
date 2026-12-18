# Cess Cakes and Pastries website

A one-page site for Cess Cakes and Pastries (Chicken Soup Factory, Turning Point, Monrovia). It is built on the Town Bakery template, with the same sections and effects, filled with Cess's own photos and details.

## Before it goes live

1. **Get permission for the photos.** The photos come from the Cess Cakes and Pastries Facebook page and belong to the business. Ask the owner before publishing.
2. **Check the logo with the owner.** It is a redrawn version, not their exact artwork (see `docs/01-research-notes.md`).
3. **Ask for opening hours.** None are posted, so the site says "Not posted online. Message before you come." Add them once known.
4. **Ask about the next training intake.** The page only mentions the one announced in May 2026.

## Preview it

```
cd C:\Users\msker\Websites\cess-cakes
python -m http.server 8771
```

Then open http://localhost:8771.

## What's where

- `index.html`: all the content.
- `css/site.css`: styles. The colours are at the top (`:root`).
- `js/app.js`: effects and the WhatsApp order builder. The phone number is in `PHONE` and `WHATSAPP` at the top.
- `assets/img/`:
  - photos: `pNNN.webp` at full size, `pNNN-sm.webp` for the spiral
  - logo: `cess-logo.png`
  - the hero's particle mark: `cess-mark.png`
  - the cupcake layers: `cupcake/`
- `docs/`:
  - `01-research-notes.md`: sources for every fact
  - `build_images.py`: rebuilds the images from `src/fb/`
  - `make_logo.py`: redraws the logo
- `src/`: the original downloads and fonts. It doesn't need to be uploaded with the site.

## Sections

| Section | Effect |
|---|---|
| Hero | Sugar particles form the logo, then blow apart on scroll |
| Showpieces | Four cakes melt into each other as you scroll |
| Then & now | A drag slider between an early cake and today's |
| Recent work | A 3D spiral of photos |
| Anatomy of a cupcake | An exploded illustration |
| What we make | A five-panel photo accordion |
| Training institute | The course, fees and contacts |
| Order | A gooey WhatsApp button and an order builder that writes the message |

Each effect has a plain version for people who turn off motion on their device.
