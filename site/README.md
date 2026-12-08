# Challah Bake 2027 — Landing page

Static site (HTML/CSS/JS, no build step).

## Deploy on Vercel
1. Vercel → **Add New Project** → import this repo.
2. **Root Directory:** `site` · Framework preset: **Other** · no build command.
3. Deploy. Point `marjcc.org/challahbake` to the Vercel URL (redirect or domain).

## Add the ticket and donation embeds
Edit `site/config.js`:
```js
ticketsEmbed: "https://JCCAventura.ticketspice.com/9th-annual-challah-bake",  // already set (TicketSpice form inside the page)
givingFuelEmbed: "https://JCCAventura.givingfuel.com/challah-bake",  // already set (shows the form inside the page)
```
A plain URL becomes an iframe. A full embed snippet (`<script>`/`<iframe>`) also works.
While the value is empty, the page shows a "coming soon" card.

## Add gallery photos
1. Put the photos in `site/gallery/` (JPG/WebP, about 1600px wide).
2. List them in `site/gallery.json`:
```json
[
  { "src": "/gallery/2026-01.jpg", "alt": "Braiding at Challah Bake 2026", "year": 2026 },
  { "src": "/gallery/2025-03.jpg", "alt": "Hundreds of bakers on the plaza", "year": 2025, "tall": true }
]
```
`tall: true` makes the photo take up two rows.

## Local preview
`cd site && python3 -m http.server` → http://localhost:8000
