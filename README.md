# meepl.info

Website for Mohan Enviro Engineering Private Limited (MEEPL), Ghaziabad.
Water and wastewater treatment plants, gas chlorination, MCC/PLC/SCADA.

## Layout

- `site/` static site (HTML + CSS, no build step). Open `site/index.html` or run `python3 -m http.server -d site`.
- `content/site-content.json` everything captured from the live GoDaddy site on 2026-11-28 (company details, SEO metadata, project lists, and the template filler that was left out).
- Brand: `meepl-logo.webp` is the supplied artwork (white plate, indigo wordmark), so it cannot sit on the navy header as-is. `python3 tools/logo-reverse.py` rebuilds it as a two-ink lockup — white wordmark, original green mark — into `site/assets/meepl-logo-reverse.{webp,png}`.
- Colour: `--green` in `site/css/style.css` is `#4DB648`, sampled from the logo artwork; `--mint` is its tint for focus rings. Keep both in sync with the logo if the brand green changes.

## To confirm with the client

- Opening hours (live site shows a placeholder "Today: Closed").
- Whether they want a client testimonials section (live site has an empty one).
- Hero photo: `site/assets/hero-clarifier-{1600,800}.{webp,jpg}`, built by `python3 tools/hero-image.py <source>.jpg` from a 360 capture of a MEEPL clariflocculator on the company's Google Maps listing. Confirm with the client that they own that capture before publishing; replace it with a supplied plant photo when one arrives.
- Expansion of approval acronyms and "LEH" (if it is Leh, Ladakh, the home page "States" stat becomes 6). Stats are derived from the project list: 103 MLD is the single largest plant, not total capacity.
- Filtration stage in the treatment diagram on the home page is shown as context, not as a MEEPL product.
- Company registration details (GST, CIN) if they want them in the footer.

## Deploy

Any static host works (Cloudflare Pages, Netlify, GitHub Pages). DNS for meepl.info is currently managed through GoDaddy.

## Credits

- Hero photo: 360 capture of a MEEPL clariflocculator from the company profile on Google Maps (uploaded as "Shivani Dwivedi"). Usage rights to be confirmed with the client; the footer credits the uploader.
- Project photos in `site/assets/projects/` come from the same Google Maps listing (four UGC photos plus one 360 capture). Confirm usage rights with the client before launch.


# Nice Websites

1. tulip interface
2. standardvolumes
