# meepl.info

Website for Mohan Enviro Engineering Private Limited (MEEPL), Ghaziabad.
Water and wastewater treatment plants, gas chlorination, MCC/PLC/SCADA.

## Layout
- `site/` static site (HTML + CSS, no build step). Open `site/index.html` or run `python3 -m http.server -d site`.
- `content/site-content.json` everything captured from the live GoDaddy site on 2026-11-28 (company details, SEO metadata, project lists, and the template filler that was left out).

## To confirm with the client
- Opening hours (live site shows a placeholder "Today: Closed").
- Whether they want a client testimonials section (live site has an empty one).
- Real photos of plants and equipment; the live site uses GoDaddy stock images only.
- Expansion of approval acronyms (RUIDP, AUSSB, PWSSB) and "LEH" in the 3 MLD STP entry.
- Filtration stage in the treatment diagram on the home page is shown as context, not as a MEEPL product.
- Company registration details (GST, CIN) if they want them in the footer.

## Deploy
Any static host works (Cloudflare Pages, Netlify, GitHub Pages). DNS for meepl.info is currently managed through GoDaddy.
