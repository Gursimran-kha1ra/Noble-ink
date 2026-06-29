# Noble Ink Tattoo — Website

A production-ready, custom-built website for **Noble Ink Tattoo**, a premium custom tattoo studio in Edmonton, Alberta. Hand-coded with no frameworks: fast, accessible, SEO-ready, and fully responsive.

- **Owner:** Navjot Singh
- **Stack:** Static HTML5 + custom CSS + vanilla JavaScript (zero dependencies)
- **Design:** Editorial-luxury — Fraunces display serif + Manrope, off-white palette, deep-blue accent
- **Pages:** 9 core pages + 7 local-SEO landing pages = 16 pages

---

## 1. Quick start (preview locally)

Because pages use root-relative-friendly **relative** asset paths, the easiest way to preview is a tiny local server (opening files directly also works for most pages):

```bash
cd noble-ink-tattoo
python3 -m http.server 8000
# then open http://localhost:8000
```

---

## 2. Folder structure

```
noble-ink-tattoo/
├── index.html              # Home
├── about.html              # About Navjot / philosophy / safety
├── portfolio.html          # Filterable gallery + lightbox
├── styles.html             # Tattoo styles & services
├── booking.html            # Consultation booking form
├── aftercare.html          # Healing timeline + do/don't + products
├── faq.html                # Accordion FAQ (with FAQ schema)
├── contact.html            # Map, hours, call/text/email
├── privacy.html            # Privacy policy
│
├── locations/              # Local-SEO landing pages (unique content each)
│   ├── tattoo-downtown-edmonton.html
│   ├── tattoo-south-edmonton.html
│   ├── tattoo-north-edmonton.html
│   ├── tattoo-sherwood-park.html
│   ├── tattoo-st-albert.html
│   ├── tattoo-leduc.html
│   └── tattoo-beaumont.html
│
├── assets/
│   ├── css/style.css       # Full custom design system
│   ├── js/script.js        # Nav, reveal, gallery filter, lightbox, FAQ, form
│   └── images/             # SVG placeholder artwork + favicon mark
│
├── config.json             # Central business/brand/SEO config (reference)
├── robots.txt
├── sitemap.xml
├── build.py                # Source generator for the HTML (optional, dev only)
└── README.md
```

> `build.py` is the script that generated the HTML. You don't need it to run the
> site — it's included so future edits to shared header/footer/SEO can be made in
> one place and re-stamped across all pages with `python3 build.py`.

---

## 3. Before you launch — customization checklist

All real-world values are **placeholders**. Replace them everywhere (a global
find-and-replace across the folder is fastest):

| Find | Replace with | Where |
|---|---|---|
| `555-0142` / `+17805550142` | Real phone number | Header, footer, FABs, booking, contact, schema |
| `hello@nobleinktattoo.ca` | Real email | Footer, contact, privacy |
| `nobleinktattoo.ca` | Real domain | Canonicals, OG, sitemap, robots |
| `10123 Jasper Avenue, Suite 210` … | Real street address | Footer, contact, schema |
| `instagram.com/nobleinktattoo` | Real Instagram URL | Header social, footer, IG section |
| `53.5417 / -113.49` | Real lat/lng | LocalBusiness schema (`build.py`) |
| `187` reviews / `5.0` | Real review counts | Hero badge, schema |

Then:

1. **Photos** — Replace the SVGs in `assets/images/` with real studio
   photography. Export as **WebP** (with JPG fallback) for performance, keep the
   same filenames, and update `alt` text to describe each piece. Recommended:
   portrait images ~900×1100, square IG images ~600×600.
2. **Google Map** — The contact page embeds a keyless Google Maps iframe by
   address. Swap the `src` for the exact "Share → Embed a map" link for your
   pin once your Google Business Profile is live.
3. **Booking form** — The form currently shows a success state client-side only
   (no email is sent). Connect it to a backend before launch (see §6).
4. **Legal** — Have the Privacy Policy reviewed by a professional.

---

## 4. SEO included

- Unique **meta title + description** per page
- **Open Graph** + **Twitter Card** tags
- **Canonical** URLs on every page
- `robots.txt` + `sitemap.xml` (16 URLs)
- **JSON-LD schema:** `TattooParlor`/`LocalBusiness`, `BreadcrumbList`,
  `FAQPage`, `AggregateRating`, `WebSite`
- 7 **local landing pages** with genuinely unique, keyword-aligned copy for
  Downtown / South / North Edmonton, Sherwood Park, St. Albert, Leduc, Beaumont
- Target keywords: *Tattoo Artist Edmonton, Tattoo Shop Edmonton, Custom Tattoos
  Edmonton, Fine Line Tattoo Edmonton, Black & Grey Tattoo Edmonton, Tattoo
  Studio Alberta*

After launch: submit `sitemap.xml` in **Google Search Console**, and create/claim
your **Google Business Profile** (the single biggest local-SEO lever).

---

## 5. Performance & accessibility

- No frameworks, no render-blocking JS (script is deferred at end of body)
- Native `loading="lazy"` on imagery; `width`/`height` set to avoid layout shift
- System-friendly font loading via `display=swap` + preconnect
- `prefers-reduced-motion` fully respected
- Keyboard-accessible nav, focus-visible outlines, skip link, ARIA labels
- Single CSS file, single JS file — easy to minify

To squeeze the last points: minify `style.css`/`script.js`, serve images as
WebP/AVIF, and enable gzip/Brotli + caching on your host (most do this
automatically).

---

## 6. Connecting the booking form

The form posts nowhere by default. Two easy options:

**A. Formspree (no backend):**
```html
<!-- in booking.html, change the form tag -->
<form action="https://formspree.io/f/yourID" method="POST" data-demo>
```
Then remove `e.preventDefault()` behaviour or keep the JS success screen — either
works. Reference images upload requires a paid Formspree plan or a service like
Basin/Web3Forms.

**B. Your host's mail handler / a serverless function** (Netlify Forms, Cloudflare
Workers, etc.). Point the form `action` at your endpoint.

---

## 7. Deployment — Hostinger

Hostinger serves static sites directly from `public_html`.

**Option 1 — File Manager (simplest):**
1. Log in to **hPanel → Files → File Manager**.
2. Open `public_html` and delete the default placeholder files.
3. Zip this project's **contents** (not the parent folder) and upload, or drag
   the files in. Ensure `index.html` sits at the root of `public_html`.
4. Keep the folder structure intact (`assets/`, `locations/`).
5. Visit your domain — you're live.

**Option 2 — FTP (FileZilla):**
1. hPanel → **Files → FTP Accounts**, note host/username/password.
2. Connect in FileZilla, navigate to `public_html`.
3. Upload all files/folders, preserving structure.

**Then:**
- hPanel → **SSL** → enable the free SSL certificate, and force HTTPS.
- Confirm `https://yourdomain.ca/sitemap.xml` and `/robots.txt` load.
- Update every `nobleinktattoo.ca` reference to your real domain first.

---

## 8. Deployment — GitHub (Pages)

1. Create a new repository, e.g. `noble-ink-tattoo`.
2. Push the project:
   ```bash
   git init
   git add .
   git commit -m "Initial site"
   git branch -M main
   git remote add origin https://github.com/<you>/noble-ink-tattoo.git
   git push -u origin main
   ```
3. Repo → **Settings → Pages** → Source: `Deploy from a branch` → Branch `main`
   / folder `/ (root)` → **Save**.
4. Your site publishes at `https://<you>.github.io/noble-ink-tattoo/`.

**Custom domain (recommended for SEO):**
- In **Settings → Pages → Custom domain**, enter your domain and save (this adds
  a `CNAME` file).
- At your DNS provider, add a `CNAME` record for `www` → `<you>.github.io`, and
  the four GitHub `A` records for the apex domain.
- Tick **Enforce HTTPS** once the certificate is issued.

> Note: relative asset paths in this project work on a custom domain at the root.
> If you host under a project subpath (`…github.io/repo/`), the relative paths
> still resolve correctly because location pages use `../` prefixes.

---

## 9. Editing tips

- **Global header/footer/SEO:** edit `build.py` and re-run `python3 build.py`,
  or edit each HTML file directly if you prefer not to use the generator.
- **Colours / type / spacing:** all controlled by CSS variables at the top of
  `assets/css/style.css` (`:root { … }`).
- **Add a portfolio image:** drop the file in `assets/images/`, then add a
  `<figure class="tile" …>` block in `portfolio.html` with a `data-filter`
  matching one of the category buttons.

---

© Noble Ink Tattoo. Built as a bespoke, agency-grade static site.
