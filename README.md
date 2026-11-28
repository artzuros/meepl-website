# meepl.info

Website for Mohan Enviro Engineering Private Limited (MEEPL), Ghaziabad.
Water and wastewater treatment plants, gas chlorination, MCC/PLC/SCADA.

## Layout
- `site/` static site (HTML + CSS, no build step). Open `site/index.html` or run `python3 -m http.server -d site`.
- `content/site-content.json` everything captured from the live GoDaddy site on 2026-11-28 (company details, SEO metadata, project lists, and the template filler that was left out).

## To confirm with the client
- Opening hours (live site shows a placeholder "Today: Closed").
- Whether they want a client testimonials section (live site has an empty one).
- Real plant photo for the hero: replace the placeholder `site/assets/clarifier.svg` background in `site/css/style.css` with a photo (duotone navy/green works well); live site only has stock images.
- Expansion of approval acronyms and "LEH" (if it is Leh, Ladakh, the home page "States" stat becomes 6). Stats are derived from the project list: 103 MLD is the single largest plant, not total capacity.
- Filtration stage in the treatment diagram on the home page is shown as context, not as a MEEPL product.
- Company registration details (GST, CIN) if they want them in the footer.

## Deploy
Any static host works (Cloudflare Pages, Netlify, GitHub Pages). DNS for meepl.info is currently managed through GoDaddy.
