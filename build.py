#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Assembles every HTML page for Noble Ink Tattoo with consistent
   header/footer/SEO/schema. Run:  python3 build.py"""
import os, json, html

ROOT = os.path.dirname(os.path.abspath(__file__))
DOMAIN = "https://nobleinktattoo.ca"
BIZ = "Noble Ink Tattoo"
PHONE_DISPLAY = "(780) 555-0142"
PHONE_RAW = "+17805550142"           # placeholder — replace with real number
ADDR_STREET = "10123 Jasper Avenue, Suite 210"
ADDR_CITY = "Edmonton"
ADDR_REGION = "AB"
ADDR_ZIP = "T5J 1V8"
EMAIL = "hello@nobleinktattoo.ca"
INSTAGRAM = "https://instagram.com/nobleinktattoo"
MAPS_EMBED = ("https://www.google.com/maps?q=Jasper+Avenue+Edmonton+AB&output=embed")
MAPS_DIR = "https://www.google.com/maps/dir/?api=1&destination=10123+Jasper+Avenue+Edmonton+AB"

# ---------------- inline icon set (feather-style strokes) ----------------
def ic(name):
    P = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" '
         'stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{}</svg>')
    d = {
      "arrow": '<line x1="4" y1="12" x2="20" y2="12"/><polyline points="14 6 20 12 14 18"/>',
      "check": '<polyline points="20 6 9 17 4 12"/>',
      "x": '<line x1="18" y1="6" x2="6" y2="18"/><line x1="6" y1="6" x2="18" y2="18"/>',
      "phone": '<path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72c.13.96.36 1.9.7 2.81a2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45c.91.34 1.85.57 2.81.7A2 2 0 0 1 22 16.92z"/>',
      "sms": '<path d="M21 11.5a8.38 8.38 0 0 1-.9 3.8 8.5 8.5 0 0 1-7.6 4.7 8.38 8.38 0 0 1-3.8-.9L3 21l1.9-5.7a8.38 8.38 0 0 1-.9-3.8 8.5 8.5 0 0 1 4.7-7.6 8.38 8.38 0 0 1 3.8-.9h.5a8.48 8.48 0 0 1 8 8v.5z"/>',
      "mail": '<rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 7-10 6L2 7"/>',
      "pin": '<path d="M21 10c0 7-9 13-9 13s-9-6-9-13a9 9 0 0 1 18 0z"/><circle cx="12" cy="10" r="3"/>',
      "clock": '<circle cx="12" cy="12" r="9"/><polyline points="12 7 12 12 15 14"/>',
      "ig": '<rect x="2" y="2" width="20" height="20" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1.2" fill="currentColor" stroke="none"/>',
      "shield": '<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><polyline points="9 12 11 14 15 10"/>',
      "needle": '<path d="M3 21 14 10"/><path d="M14 10l5-5a2.8 2.8 0 0 1 4 4l-5 5"/><circle cx="6" cy="18" r="1.4"/>',
      "palette": '<circle cx="12" cy="12" r="9"/><circle cx="8.5" cy="9" r="1.2" fill="currentColor" stroke="none"/><circle cx="15" cy="8.5" r="1.2" fill="currentColor" stroke="none"/><circle cx="16.5" cy="13" r="1.2" fill="currentColor" stroke="none"/><path d="M12 21a3 3 0 0 0 0-6 2 2 0 0 1 0-4"/>',
      "spark": '<path d="M12 2v6m0 8v6M4.9 4.9l4.2 4.2m5.8 5.8 4.2 4.2M2 12h6m8 0h6M4.9 19.1l4.2-4.2m5.8-5.8 4.2-4.2"/>',
      "user": '<circle cx="12" cy="8" r="4"/><path d="M4 21c0-4 4-6 8-6s8 2 8 6"/>',
      "leaf": '<path d="M11 20A7 7 0 0 1 4 13c0-6 9-9 16-9 0 7-3 16-9 16z"/><path d="M4 20c4-3 6-6 8-10"/>',
      "drop": '<path d="M12 2.7C8 7 6 10.5 6 14a6 6 0 0 0 12 0c0-3.5-2-7-6-11.3z"/>',
      "ruler": '<rect x="3" y="9" width="18" height="6" rx="1.5"/><path d="M7 9v3M11 9v4M15 9v3M19 9v4"/>',
      "star": '<path d="M12 3.5l2.6 5.3 5.9.8-4.3 4.1 1 5.8L12 16.9 6.8 19.5l1-5.8-4.3-4.1 5.9-.8z" fill="currentColor" stroke="none"/>',
      "quote": '<path d="M7 7h4v4l-2 4H6l1.5-4H7zM15 7h4v4l-2 4h-3l1.5-4H15z" fill="currentColor" stroke="none"/>',
      "cal": '<rect x="3" y="4" width="18" height="18" rx="2"/><line x1="3" y1="9" x2="21" y2="9"/><line x1="8" y1="2" x2="8" y2="6"/><line x1="16" y1="2" x2="16" y2="6"/>',
      "compass": '<circle cx="12" cy="12" r="9"/><polygon points="15.5 8.5 11 10.5 8.5 15.5 13 13.5"/>',
    }
    return P.format(d[name])

STARS = '<span class="stars" aria-label="5 out of 5 stars">★★★★★</span>'

# ---------------- shared chrome ----------------
NAV_ITEMS = [
    ("Home", "index.html"),
    ("About", "about.html"),
    ("Portfolio", "portfolio.html"),
    ("Tattoo Styles", "styles.html"),
    ("Aftercare", "aftercare.html"),
    ("FAQ", "faq.html"),
    ("Contact", "contact.html"),
]

def head(title, desc, page_url, depth=0, schema_blocks=None, og_img="assets/images/hero-art.svg"):
    pfx = "../" if depth else ""
    canonical = DOMAIN + "/" + page_url
    og_image_abs = DOMAIN + "/" + ("" if depth==0 else "") + og_img
    schema_html = ""
    if schema_blocks:
        for s in schema_blocks:
            schema_html += '\n<script type="application/ld+json">%s</script>' % json.dumps(s, ensure_ascii=False)
    return f"""<!DOCTYPE html>
<html lang="en-CA">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{canonical}">
<meta name="theme-color" content="#F8F8F6">
<meta name="robots" content="index, follow, max-image-preview:large">
<meta name="author" content="{BIZ}">
<meta name="geo.region" content="CA-AB">
<meta name="geo.placename" content="Edmonton">
<!-- Open Graph -->
<meta property="og:type" content="website">
<meta property="og:site_name" content="{BIZ}">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{canonical}">
<meta property="og:locale" content="en_CA">
<meta property="og:image" content="{og_image_abs}">
<!-- Twitter -->
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{html.escape(title)}">
<meta name="twitter:description" content="{html.escape(desc)}">
<meta name="twitter:image" content="{og_image_abs}">
<link rel="icon" href="{pfx}assets/images/mark.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="{pfx}assets/images/mark.svg">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,400;0,9..144,500;1,9..144,400&family=Manrope:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{pfx}assets/css/style.css">{schema_html}
</head>
<body>
<a class="skip-link" href="#main">Skip to content</a>"""

def header(active, depth=0):
    pfx = "../" if depth else ""
    links = ""
    mlinks = ""
    for label, href in NAV_ITEMS:
        cur = ' aria-current="page"' if href == active else ""
        links += f'<a href="{pfx}{href}"{cur}>{label}</a>'
        mlinks += f'<a href="{pfx}{href}"{cur}>{label}</a>'
    return f"""
<header class="site-header">
  <div class="container nav">
    <a class="brand" href="{pfx}index.html" aria-label="{BIZ} home">
      <img src="{pfx}assets/images/mark.svg" alt="" width="32" height="32">
      <span>Noble Ink<small>Tattoo · Edmonton</small></span>
    </a>
    <nav class="nav-links" aria-label="Primary">{links}</nav>
    <div class="nav-cta">
      <a class="btn btn--primary" href="{pfx}booking.html">Book Consultation</a>
      <button class="nav-toggle" aria-label="Open menu" aria-expanded="false"><span></span></button>
    </div>
  </div>
  <div class="mobile-menu" aria-label="Mobile">
    {mlinks}
    <a class="btn btn--primary" href="{pfx}booking.html">Book Consultation</a>
  </div>
</header>"""

def fabs():
    return f"""
<div class="fab-stack">
  <a class="fab fab--sms" href="sms:{PHONE_RAW}" aria-label="Text the studio"><span class="tip">Text us</span>{ic('sms')}</a>
  <a class="fab fab--call" href="tel:{PHONE_RAW}" aria-label="Call the studio"><span class="tip">Call {PHONE_DISPLAY}</span>{ic('phone')}</a>
</div>"""

def lightbox():
    return """
<div class="lightbox" aria-hidden="true" role="dialog" aria-label="Image viewer">
  <button class="lb-close" aria-label="Close">&times;</button>
  <button class="lb-nav lb-prev" aria-label="Previous">&#8249;</button>
  <img src="" alt="">
  <button class="lb-nav lb-next" aria-label="Next">&#8250;</button>
</div>"""

def footer(depth=0):
    pfx = "../" if depth else ""
    col_explore = "".join(f'<a href="{pfx}{h}">{l}</a>' for l,h in NAV_ITEMS)
    locs = [("Downtown Edmonton","locations/tattoo-downtown-edmonton.html"),
            ("South Edmonton","locations/tattoo-south-edmonton.html"),
            ("North Edmonton","locations/tattoo-north-edmonton.html"),
            ("Sherwood Park","locations/tattoo-sherwood-park.html"),
            ("St. Albert","locations/tattoo-st-albert.html"),
            ("Leduc","locations/tattoo-leduc.html"),
            ("Beaumont","locations/tattoo-beaumont.html")]
    col_areas = "".join(f'<a href="{pfx}{h}">{l}</a>' for l,h in locs)
    return f"""
<footer class="site-footer">
  <div class="container">
    <div class="footer-top">
      <div class="footer-brand">
        <a class="brand" href="{pfx}index.html"><img src="{pfx}assets/images/mark.svg" alt="" width="32" height="32"><span>Noble Ink<small>Tattoo · Edmonton</small></span></a>
        <p>Custom tattoos designed to tell your story. A calm, fully-licensed studio in the heart of Edmonton.</p>
        <div class="social">
          <a href="{INSTAGRAM}" aria-label="Instagram" target="_blank" rel="noopener">{ic('ig')}</a>
          <a href="tel:{PHONE_RAW}" aria-label="Call">{ic('phone')}</a>
          <a href="mailto:{EMAIL}" aria-label="Email">{ic('mail')}</a>
        </div>
      </div>
      <div class="footer-col"><h5>Explore</h5>{col_explore}<a href="{pfx}booking.html">Booking</a></div>
      <div class="footer-col"><h5>Service Areas</h5>{col_areas}</div>
      <div class="footer-col"><h5>Visit</h5>
        <a href="{MAPS_DIR}" target="_blank" rel="noopener">{ADDR_STREET}<br>{ADDR_CITY}, {ADDR_REGION} {ADDR_ZIP}</a>
        <a href="tel:{PHONE_RAW}">{PHONE_DISPLAY}</a>
        <a href="mailto:{EMAIL}">{EMAIL}</a>
      </div>
    </div>
    <div class="footer-bottom">
      <span>© <span id="year">2026</span> {BIZ}. All rights reserved.</span>
      <span>Tue–Sat 11am–7pm · By appointment</span>
      <a href="{pfx}privacy.html">Privacy Policy</a>
    </div>
  </div>
</footer>"""

def page_end(depth=0):
    pfx = "../" if depth else ""
    return f'{fabs()}\n{footer(depth)}\n<script src="{pfx}assets/js/script.js"></script>\n</body>\n</html>'

def write(path, content):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full) or ".", exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(content)
    print("wrote", path)

# ---------------- schema builders ----------------
def schema_localbusiness():
    return {
      "@context":"https://schema.org","@type":["TattooParlor","LocalBusiness"],
      "@id":DOMAIN+"/#business","name":BIZ,
      "image":DOMAIN+"/assets/images/studio-01.svg","url":DOMAIN,
      "telephone":PHONE_RAW,"email":EMAIL,"priceRange":"$$–$$$",
      "address":{"@type":"PostalAddress","streetAddress":ADDR_STREET,"addressLocality":ADDR_CITY,
                 "addressRegion":ADDR_REGION,"postalCode":ADDR_ZIP,"addressCountry":"CA"},
      "geo":{"@type":"GeoCoordinates","latitude":53.5417,"longitude":-113.4900},
      "areaServed":["Edmonton","Sherwood Park","St. Albert","Leduc","Beaumont","Alberta"],
      "openingHoursSpecification":[{"@type":"OpeningHoursSpecification",
        "dayOfWeek":["Tuesday","Wednesday","Thursday","Friday","Saturday"],
        "opens":"11:00","closes":"19:00"}],
      "sameAs":[INSTAGRAM],
      "aggregateRating":{"@type":"AggregateRating","ratingValue":"5.0","reviewCount":"187"}
    }

def schema_breadcrumb(items):
    return {"@context":"https://schema.org","@type":"BreadcrumbList",
      "itemListElement":[{"@type":"ListItem","position":i+1,"name":n,"item":DOMAIN+"/"+u}
                         for i,(n,u) in enumerate(items)]}

print("Build helpers ready.")

# ================= PAGE BODIES =================

def home():
    schema = [schema_localbusiness(),
              schema_breadcrumb([("Home","index.html")]),
              {"@context":"https://schema.org","@type":"WebSite","name":BIZ,"url":DOMAIN}]
    title = "Noble Ink Tattoo | Custom Tattoo Studio in Edmonton, Alberta"
    desc = ("Premium custom tattoo studio in Edmonton specializing in fine line, realism, "
            "black & grey and custom artwork. Licensed, single-use needles. Book a consultation with Navjot Singh.")
    services = [
        ("Fine Line","Delicate single-needle linework — botanicals, script and minimal symbols that age gracefully.","From $160"),
        ("Black & Grey","Smooth gradients and depth built in greyscale, from soft portraits to bold statement pieces.","From $180"),
        ("Realism","Photoreal portraits and nature studies rendered with patient, layered detail.","Custom quote"),
        ("Custom Sleeves","Full and half sleeves composed as one flowing story across multiple sessions.","Day rate"),
        ("Cover-Ups","Thoughtful redesigns that transform older work into something you're proud of.","Consult first"),
    ]
    svc_rows = ""
    for i,(n,p,m) in enumerate(services,1):
        svc_rows += f'''<a class="svc-row" href="styles.html" data-reveal>
          <span class="svc-no">{i:02d}</span>
          <div><h3>{n}</h3><p>{p}</p></div>
          <span class="svc-meta">{m}</span></a>'''
    tiles = [("finework-01","Fine Line"),("blackgrey-01","Black & Grey"),("realism-01","Realism"),
             ("sleeves-01","Sleeves"),("minimal-01","Minimal"),("portrait-01","Portrait")]
    tile_html = ""
    for src,cat in tiles:
        tile_html += f'''<figure class="tile" data-cat="{cat}"><img loading="lazy" src="assets/images/{src}.svg" data-full="assets/images/{src}.svg" alt="{cat} tattoo by Noble Ink Tattoo, Edmonton" width="900" height="1100"></figure>'''
    whychoose = [
        ("shield","Fully Licensed Studio","Inspected and permitted to Alberta Health standards — your safety is never an afterthought."),
        ("needle","Single-Use Needles","Every needle and tube is new, sealed and disposed of after one client. No exceptions."),
        ("palette","Premium Inks","Vegan-friendly, professional-grade pigments selected to stay crisp and true for years."),
        ("user","One-on-One Design","You work directly with your artist from first sketch to final line — never a template."),
    ]
    why_html = "".join(f'''<div class="card" data-reveal data-reveal-delay="{(i%4)+1}">
        <div class="ic">{ic(k)}</div><h3>{t}</h3><p>{d}</p></div>''' for i,(k,t,d) in enumerate(whychoose))
    steps = [("Consultation","We talk through your idea, placement and budget — in person or over the phone."),
             ("Custom Design","Navjot draws a one-of-a-kind piece for you and refines it until it feels right."),
             ("Tattoo Day","A calm, sterile session at your pace, with breaks whenever you need them."),
             ("Aftercare","You leave with a clear healing plan and a standing line to us for any questions.")]
    step_html = "".join(f'''<div class="step" data-reveal data-reveal-delay="{i+1}">
        <span class="step-no">{i+1:02d}</span><h3>{t}</h3><p>{d}</p></div>''' for i,(t,d) in enumerate(steps))
    reviews = [
        ("My fine-line florals healed perfectly and look exactly like the drawing. The studio is spotless and calm — easily the best tattoo experience I've had in Edmonton.","Priya M.","Fine line · Forearm"),
        ("Navjot covered an old piece I'd hidden for years. The new design is unbelievable. He took the time to get it right instead of rushing me into the chair.","Daniel R.","Cover-up · Half sleeve"),
        ("Booked my first tattoo here and was nervous. They walked me through everything, and the black & grey work is so smooth. I've already booked my next session.","Alyssa T.","Black & grey · Shoulder"),
    ]
    rev_html = ""
    for q,who,meta in reviews:
        init = who[0]
        rev_html += f'''<figure class="review" data-reveal>{STARS}<p>{q}</p>
          <figcaption class="who"><span class="avatar">{init}</span><span><b>{who}</b><span>{meta}</span></span></figcaption></figure>'''
    ig_imgs = ["finework-02","blackgrey-02","realism-02","sleeves-02","traditional-01","coverup-01"]
    ig_html = "".join(f'''<a href="{INSTAGRAM}" target="_blank" rel="noopener" aria-label="View on Instagram">
        <img loading="lazy" src="assets/images/{s}.svg" alt="Recent tattoo work by Noble Ink Tattoo" width="600" height="600"></a>''' for s in ig_imgs)

    body = f"""
<main id="main">
  <!-- HERO -->
  <section class="hero">
    <img class="hero-ornament" src="assets/images/hero-art.svg" alt="" aria-hidden="true">
    <div class="container hero-grid">
      <div class="hero-copy">
        <span class="eyebrow" data-reveal>Custom Tattoo Studio · Edmonton</span>
        <h1 class="display" data-reveal data-reveal-delay="1">Custom tattoos designed to <span class="serif-em">tell your story.</span></h1>
        <p class="lead" data-reveal data-reveal-delay="2">A premium custom tattoo studio in Edmonton specializing in fine line, realism, black &amp; grey, and original custom artwork by Navjot Singh.</p>
        <div class="hero-actions" data-reveal data-reveal-delay="3">
          <a class="btn btn--primary" href="booking.html">Book a consultation {ic('arrow')}</a>
          <a class="btn btn--ghost" href="portfolio.html">View portfolio</a>
        </div>
        <div class="hero-trust" data-reveal data-reveal-delay="4">
          <div class="trust-item"><b>10+</b><span>Years tattooing</span></div>
          <div class="trust-item"><b>5.0</b><span>Google rating</span></div>
          <div class="trust-item"><b>2,000+</b><span>Pieces completed</span></div>
        </div>
      </div>
      <div class="hero-visual" data-reveal data-reveal-delay="2">
        <div class="frame"><img src="assets/images/studio-01.svg" alt="Noble Ink Tattoo studio interior in Edmonton" width="900" height="1100"></div>
        <div class="hero-badge">{STARS.replace('class="stars"','class="stars"')}
          <div><b>5.0</b><span>187 Google reviews</span></div></div>
      </div>
    </div>
  </section>

  <!-- PROOF -->
  <section class="section--tight section--white">
    <div class="container proof" data-reveal>
      <span>Licensed Studio</span><span>Single-Use Needles</span><span>Vegan Inks</span>
      <span>Fully Sterilized</span><span>Custom Designs Only</span><span>By Appointment</span>
    </div>
  </section>

  <!-- ABOUT TEASER -->
  <section class="section section--paper">
    <div class="container split split--media-right">
      <div class="split-body" data-reveal>
        <span class="eyebrow">The Artist</span>
        <h2>Meet Navjot Singh</h2>
        <p>Noble Ink began with a simple belief: a tattoo should feel as considered as the story behind it. For over a decade, Navjot has helped clients across Edmonton turn ideas — a memory, a name, a quiet symbol — into artwork made to last.</p>
        <p>Every piece is drawn by hand, never pulled from a catalogue. You'll sit with one artist from sketch to final line, in a studio kept calm, bright and immaculately clean.</p>
        <div class="stat-strip">
          <div><b>1,000+</b><span>Custom designs</span></div>
          <div><b>100%</b><span>Original artwork</span></div>
          <div><b>5★</b><span>Client rated</span></div>
        </div>
        <p class="mt-m"><a class="link-arrow" href="about.html">Read the full story {ic('arrow')}</a></p>
      </div>
      <div class="split-media" data-reveal data-reveal-delay="1">
        <img src="assets/images/artist-portrait.svg" alt="Navjot Singh, founder and tattoo artist at Noble Ink Tattoo" width="900" height="1100">
      </div>
    </div>
  </section>

  <!-- SERVICES / STYLES -->
  <section class="section section--white">
    <div class="container">
      <div class="section-head" data-reveal>
        <span class="eyebrow">Signature Styles</span>
        <h2>Artistry across every style</h2>
        <p class="lead">From the most delicate fine line to full custom sleeves, each style is approached as its own craft.</p>
      </div>
      {svc_rows}
      <p class="mt-l" data-reveal><a class="link-arrow" href="styles.html">Explore all tattoo styles {ic('arrow')}</a></p>
    </div>
  </section>

  <!-- PORTFOLIO PREVIEW -->
  <section class="section section--paper">
    <div class="container">
      <div class="section-head center" data-reveal>
        <span class="eyebrow eyebrow--center">Selected Work</span>
        <h2>A portfolio built on detail</h2>
      </div>
      <div class="gallery" data-reveal>{tile_html}</div>
      <p class="center mt-l" data-reveal><a class="btn btn--ghost" href="portfolio.html">View full portfolio {ic('arrow')}</a></p>
    </div>
  </section>

  <!-- WHY CHOOSE US -->
  <section class="section section--white">
    <div class="container">
      <div class="section-head center" data-reveal>
        <span class="eyebrow eyebrow--center">Why Noble Ink</span>
        <h2>Held to a higher standard</h2>
        <p class="lead measure" style="margin-inline:auto">Premium artistry means nothing without trust. Here's what's behind every appointment.</p>
      </div>
      <div class="cards cards--4">{why_html}</div>
    </div>
  </section>

  <!-- PROCESS -->
  <section class="section section--mist">
    <div class="container">
      <div class="section-head" data-reveal>
        <span class="eyebrow">How It Works</span>
        <h2>From idea to inked, in four steps</h2>
      </div>
      <div class="steps">{step_html}</div>
    </div>
  </section>

  <!-- REVIEWS -->
  <section class="section section--white">
    <div class="container">
      <div class="section-head center" data-reveal>
        <span class="eyebrow eyebrow--center">Client Reviews</span>
        <h2>Trusted across Edmonton</h2>
      </div>
      <div class="reviews">{rev_html}</div>
    </div>
  </section>

  <!-- INSTAGRAM -->
  <section class="section section--paper">
    <div class="container">
      <div class="section-head center" data-reveal>
        <span class="eyebrow eyebrow--center">@nobleinktattoo</span>
        <h2>Fresh from the studio</h2>
      </div>
      <div class="ig-grid" data-reveal>{ig_html}</div>
      <p class="center mt-l" data-reveal><a class="btn btn--ghost" href="{INSTAGRAM}" target="_blank" rel="noopener">{ic('ig')} Follow on Instagram</a></p>
    </div>
  </section>

  <!-- CTA -->
  <section class="section--tight section--paper">
    <div class="container">
      <div class="cta-band" data-reveal>
        <img class="ornament" src="assets/images/hero-art.svg" alt="" aria-hidden="true">
        <span class="eyebrow" style="color:#9fc0e0">Ready when you are</span>
        <h2>Let's design something you'll wear for life.</h2>
        <p>Tell us your idea and we'll start sketching. Consultations are relaxed, pressure-free and always with your artist.</p>
        <div class="hero-actions">
          <a class="btn btn--light" href="booking.html">Book a consultation {ic('arrow')}</a>
          <a class="btn btn--ghost" href="tel:{PHONE_RAW}">{ic('phone')} {PHONE_DISPLAY}</a>
        </div>
      </div>
    </div>
  </section>
  {lightbox()}
</main>"""
    return head(title, desc, "index.html", 0, schema) + header("index.html") + body + page_end()

write("index.html", home())

def page_hero(eyebrow, title, lead, crumbs):
    cb = '<nav class="breadcrumb" aria-label="Breadcrumb">'
    parts=[]
    for i,(n,u) in enumerate(crumbs):
        if i < len(crumbs)-1:
            parts.append(f'<a href="{u}">{n}</a>')
        else:
            parts.append(f'<span aria-current="page">{n}</span>')
    cb += '<span>/</span>'.join(parts) + '</nav>'
    return f'''<section class="page-hero">
      <div class="container">
        {cb}
        <span class="eyebrow" data-reveal>{eyebrow}</span>
        <h1 data-reveal data-reveal-delay="1">{title}</h1>
        <p class="lead" data-reveal data-reveal-delay="2">{lead}</p>
      </div></section>'''

def about():
    title="About Navjot Singh | Noble Ink Tattoo Edmonton"
    desc=("Meet Navjot Singh, founder of Noble Ink Tattoo in Edmonton. A decade of custom artistry, "
          "rigorous sterilization, premium inks and a one-on-one design process built on trust.")
    schema=[schema_localbusiness(),schema_breadcrumb([("Home","index.html"),("About","about.html")])]
    values=[("palette","Art-first philosophy","A tattoo is collaboration. We start with your story and let the design follow — never the other way around."),
            ("shield","Safety without compromise","Hospital-grade sterilization, single-use needles and an Alberta Health-licensed space, every single day."),
            ("user","Truly custom work","No flash sheets, no repeats. Every piece is drawn for one person and one body."),
            ("spark","Built to last","Technique and ink chosen so your tattoo still reads clearly in ten, twenty, thirty years.")]
    val_html="".join(f'''<div class="card" data-reveal data-reveal-delay="{(i%4)+1}"><div class="ic">{ic(k)}</div><h3>{t}</h3><p>{d}</p></div>''' for i,(k,t,d) in enumerate(values))
    certs=["Alberta Health Services personal services permit","Bloodborne pathogen &amp; cross-contamination certified",
           "First aid &amp; CPR current","Single-use, sealed needle protocol","Medical-grade autoclave sterilization",
           "Vegan, professional-grade pigments"]
    cert_html="".join(f'<li>{ic("check")}<span>{c}</span></li>' for c in certs)
    body=f"""
<main id="main">
  {page_hero("Our Story","An Edmonton studio built on craft and care.","Noble Ink is a quiet, light-filled space where custom tattooing is treated as fine art — and your comfort is treated as non-negotiable.",[("Home","index.html"),("About","about.html")])}

  <section class="section section--white">
    <div class="container split">
      <div class="split-media" data-reveal><img src="assets/images/artist-portrait.svg" alt="Portrait of Navjot Singh at work in the studio" width="900" height="1100"></div>
      <div class="split-body" data-reveal data-reveal-delay="1">
        <span class="eyebrow">Founder &amp; Lead Artist</span>
        <h2>A decade of patient, deliberate work</h2>
        <p>Navjot Singh has been tattooing for over ten years, drawn to the discipline of fine line and the depth of black &amp; grey. What began as sketchbooks filled with portraits became a calling: helping people carry meaning on their skin.</p>
        <p>He opened Noble Ink to do things his own way — fewer clients per day, more time per piece, and a studio that feels closer to an art space than a shop. The result is work that's unhurried, personal and made to be lived in.</p>
        <p>Whether it's your first tattoo or your fifteenth, you'll be met with the same calm attention and honest guidance.</p>
        <div class="stat-strip">
          <div><b>10+</b><span>Years experience</span></div>
          <div><b>2,000+</b><span>Tattoos completed</span></div>
          <div><b>5.0</b><span>Average rating</span></div>
        </div>
      </div>
    </div>
  </section>

  <section class="section section--paper">
    <div class="container">
      <div class="section-head center" data-reveal><span class="eyebrow eyebrow--center">What Guides Us</span><h2>The philosophy behind every piece</h2></div>
      <div class="cards cards--4">{val_html}</div>
    </div>
  </section>

  <section class="section section--white">
    <div class="container split split--media-right">
      <div class="split-body" data-reveal>
        <span class="eyebrow">Safety &amp; Sterilization</span>
        <h2>Clean is not a feature. It's the baseline.</h2>
        <p>Trust is earned in the details you don't see. Noble Ink runs a fully-licensed, medical-grade sterilization process and a single-use protocol on every needle, tube and barrier.</p>
        <ul class="aside-card" style="background:var(--blue-tint);border-radius:var(--radius);padding:24px;margin-top:8px;display:flex;flex-direction:column;gap:0">
          {cert_html}
        </ul>
      </div>
      <div class="split-media" data-reveal data-reveal-delay="1"><img src="assets/images/studio-02.svg" alt="Sterile, organized tattoo workstation at Noble Ink" width="900" height="1100"></div>
    </div>
  </section>

  <section class="section section--mist">
    <div class="container">
      <div class="section-head" data-reveal><span class="eyebrow">The Process</span><h2>How a custom piece comes together</h2></div>
      <div class="steps">
        <div class="step" data-reveal data-reveal-delay="1"><span class="step-no">01</span><h3>Listen</h3><p>We start with your idea, references and the meaning you want to carry.</p></div>
        <div class="step" data-reveal data-reveal-delay="2"><span class="step-no">02</span><h3>Draw</h3><p>Navjot creates an original design, sized and placed for your body.</p></div>
        <div class="step" data-reveal data-reveal-delay="3"><span class="step-no">03</span><h3>Refine</h3><p>We adjust together until it's exactly right — no rushing the chair.</p></div>
        <div class="step" data-reveal data-reveal-delay="4"><span class="step-no">04</span><h3>Tattoo</h3><p>A calm, comfortable session, followed by a clear aftercare plan.</p></div>
      </div>
    </div>
  </section>

  <section class="section--tight section--paper"><div class="container"><div class="cta-band" data-reveal>
    <img class="ornament" src="assets/images/hero-art.svg" alt="" aria-hidden="true">
    <h2>Come see the space for yourself.</h2>
    <p>Book a relaxed consultation with Navjot — bring your ideas, ask anything, no commitment required.</p>
    <div class="hero-actions"><a class="btn btn--light" href="booking.html">Book a consultation {ic('arrow')}</a><a class="btn btn--ghost" href="contact.html">Visit the studio</a></div>
  </div></div></section>
</main>"""
    return head(title,desc,"about.html",0,schema)+header("about.html")+body+page_end()
write("about.html", about())

def portfolio():
    title="Tattoo Portfolio | Fine Line, Black & Grey, Realism — Edmonton"
    desc=("Browse the Noble Ink Tattoo portfolio: fine line, black & grey, realism, traditional, "
          "minimal, sleeves, portraits and cover-ups by Edmonton artist Navjot Singh.")
    schema=[schema_localbusiness(),schema_breadcrumb([("Home","index.html"),("Portfolio","portfolio.html")])]
    cats=["All","Fine Line","Black & Grey","Realism","Traditional","Minimal","Sleeves","Portrait","Cover Up"]
    fbtns=""
    for i,c in enumerate(cats):
        f="all" if c=="All" else c.lower()
        active=" active" if c=="All" else ""
        fbtns+=f'<button class="filterbtn{active}" data-filter="{f}">{c}</button>'
    pieces=[("finework-01","Fine Line","fine line"),("finework-02","Fine Line","fine line"),
            ("blackgrey-01","Black & Grey","black & grey"),("blackgrey-02","Black & Grey","black & grey"),
            ("realism-01","Realism","realism"),("realism-02","Realism","realism"),
            ("traditional-01","Traditional","traditional"),("minimal-01","Minimal","minimal"),
            ("sleeves-01","Sleeves","sleeves"),("sleeves-02","Sleeves","sleeves"),
            ("portrait-01","Portrait","portrait"),("coverup-01","Cover Up","cover up"),
            ("studio-01","Fine Line","fine line"),("studio-02","Black & Grey","black & grey"),
            ("artist-portrait","Realism","realism")]
    tiles=""
    for src,cat,f in pieces:
        tiles+=f'''<figure class="tile" data-filter="{f}" data-cat="{cat}"><img loading="lazy" src="assets/images/{src}.svg" data-full="assets/images/{src}.svg" alt="{cat} tattoo by Noble Ink Tattoo Edmonton" width="900" height="1100"></figure>'''
    body=f"""
<main id="main">
  {page_hero("Portfolio","Work that speaks before words do.","A selection of recent custom pieces across every style. Tap any image to view it larger.",[("Home","index.html"),("Portfolio","portfolio.html")])}
  <section class="section--tight section--white">
    <div class="container">
      <div class="filterbar" data-reveal>{fbtns}</div>
      <div class="gallery">{tiles}</div>
      <p class="center mt-l" data-reveal><a class="btn btn--primary" href="booking.html">Start your custom piece {ic('arrow')}</a></p>
    </div>
  </section>
  {lightbox()}
</main>"""
    return head(title,desc,"portfolio.html",0,schema)+header("portfolio.html")+body+page_end()
write("portfolio.html", portfolio())

def styles():
    title="Tattoo Styles & Services | Noble Ink Tattoo Edmonton"
    desc=("Custom tattoos, sleeves, fine line, black & grey, colour, portrait, cover-ups, consultations "
          "and touch-ups in Edmonton. Explore every style and service at Noble Ink Tattoo.")
    schema=[schema_localbusiness(),schema_breadcrumb([("Home","index.html"),("Tattoo Styles","styles.html")])]
    styles_data=[
        ("finework-01","Fine Line","Single-needle precision for botanicals, lettering, fine script and minimal symbols. Elegant, understated and made to age softly.",["Botanical","Script","Symbols","Micro"]),
        ("blackgrey-01","Black &amp; Grey","Built entirely in greyscale, from whisper-soft shading to bold high-contrast work. The backbone of timeless tattooing.",["Shading","Portraits","Religious","Statement"]),
        ("realism-01","Realism","Photoreal portraits, animals and nature studies rendered in patient, layered detail that holds up over time.",["Portrait","Nature","Animals","Objects"]),
        ("sleeves-01","Custom Sleeves","Half and full sleeves composed as one connected story, planned across sessions so every element flows.",["Half sleeve","Full sleeve","Themed","Free-flow"]),
        ("traditional-01","Colour Tattoos","Saturated, clean colour work with bold structure and longevity built in. From neo-traditional to modern illustrative.",["Neo-traditional","Illustrative","Watercolour-style","Bold"]),
        ("coverup-01","Cover-Ups &amp; Reworks","Thoughtful redesigns that transform older or unwanted tattoos into something you'll be proud to show.",["Cover-up","Rework","Scar work","Refresh"]),
    ]
    blocks=""
    for i,(img,name,desc_t,tags) in enumerate(styles_data):
        side="" if i%2==0 else " split--media-right"
        chips="".join(f'<span class="chip">{t}</span>' for t in tags)
        blocks+=f'''<div class="split{side}" data-reveal>
          <div class="split-media"><img loading="lazy" src="assets/images/{img}.svg" alt="{name} tattoo example by Noble Ink" width="900" height="1100"></div>
          <div class="split-body"><span class="eyebrow">{i+1:02d} — Style</span><h2>{name}</h2><p>{desc_t}</p>
          <div class="chips">{chips}</div></div></div>'''
    extra=[("compass","Tattoo Consultation","A relaxed sit-down to shape your idea, placement, sizing and budget before any needle touches skin."),
           ("drop","Touch-Ups","Complimentary touch-ups on healed Noble Ink work within the first few months — we stand behind every line."),
           ("ruler","Sizing &amp; Placement","Honest guidance on what will read well on your body now and decades from now.")]
    extra_html="".join(f'<div class="card" data-reveal data-reveal-delay="{i+1}"><div class="ic">{ic(k)}</div><h3>{t}</h3><p>{d}</p></div>' for i,(k,t,d) in enumerate(extra))
    body=f"""
<main id="main">
  {page_hero("Styles & Services","Every style, approached as its own craft.","Whatever you're imagining, there's a way to do it well. Here's how we work across each tattoo style — plus the services that surround them.",[("Home","index.html"),("Tattoo Styles","styles.html")])}
  <section class="section section--white"><div class="container" style="display:flex;flex-direction:column;gap:clamp(56px,9vw,120px)">{blocks}</div></section>
  <section class="section section--paper"><div class="container">
    <div class="section-head center" data-reveal><span class="eyebrow eyebrow--center">Beyond the Ink</span><h2>Services that surround the work</h2></div>
    <div class="cards cards--3">{extra_html}</div>
  </div></section>
  <section class="section--tight section--paper"><div class="container"><div class="cta-band" data-reveal>
    <h2>Not sure which style fits your idea?</h2><p>That's exactly what a consultation is for. Bring your references and we'll find the right approach together.</p>
    <div class="hero-actions"><a class="btn btn--light" href="booking.html">Book a consultation {ic('arrow')}</a><a class="btn btn--ghost" href="portfolio.html">See the portfolio</a></div>
  </div></div></section>
</main>"""
    return head(title,desc,"styles.html",0,schema)+header("styles.html")+body+page_end()
write("styles.html", styles())

def booking():
    title="Book a Tattoo Consultation | Noble Ink Tattoo Edmonton"
    desc=("Request your custom tattoo consultation at Noble Ink Tattoo in Edmonton. Share your idea, "
          "placement, size and reference images — Navjot will reply with next steps.")
    schema=[schema_localbusiness(),schema_breadcrumb([("Home","index.html"),("Booking","booking.html")])]
    sizes=["Extra small (under 2\")","Small (2–4\")","Medium (4–7\")","Large (7\"+)","Sleeve / multi-session","Not sure yet"]
    budgets=["Under $200","$200–$500","$500–$1,000","$1,000–$2,500","$2,500+","Let's discuss"]
    size_opts="".join(f'<option>{s}</option>' for s in sizes)
    budget_opts="".join(f'<option>{b}</option>' for b in budgets)
    expect=["A reply within 1–2 business days","Honest guidance on size, placement &amp; cost","An original design drawn just for you","A small deposit to lock your date"]
    expect_html="".join(f'<li>{ic("check")}<span>{e}</span></li>' for e in expect)
    body=f"""
<main id="main">
  {page_hero("Booking","Let's start your custom piece.","Tell us about your idea below. The more detail you share, the better we can prepare for your consultation. Prefer to talk? Call or text the studio any time.",[("Home","index.html"),("Booking","booking.html")])}
  <section class="section--tight section--white"><div class="container">
    <div class="form-wrap">
      <div class="form-card" data-reveal>
        <div class="form-success" role="status">
          <div class="check">{ic('check')}</div>
          <h2>Request received</h2>
          <p class="lead">Thank you — your consultation request is in. Navjot will be in touch within 1–2 business days. For anything urgent, call or text {PHONE_DISPLAY}.</p>
        </div>
        <form data-demo novalidate>
          <div class="form-fields">
          <div class="form-grid">
            <div class="field"><label for="name">Full name <span class="req">*</span></label><input id="name" name="name" required autocomplete="name"></div>
            <div class="field"><label for="phone">Phone number <span class="req">*</span></label><input id="phone" name="phone" type="tel" required autocomplete="tel"></div>
            <div class="field full"><label for="email">Email <span class="req">*</span></label><input id="email" name="email" type="email" required autocomplete="email"></div>
            <div class="field full"><label for="idea">Your tattoo idea <span class="req">*</span></label><textarea id="idea" name="idea" required placeholder="Describe what you have in mind — subject, style, meaning, any wording…"></textarea></div>
            <div class="field"><label for="placement">Placement</label><input id="placement" name="placement" placeholder="e.g. inner forearm"></div>
            <div class="field"><label for="size">Estimated size</label><select id="size" name="size">{size_opts}</select></div>
            <div class="field"><label for="date">Preferred date</label><input id="date" name="date" type="date"></div>
            <div class="field"><label for="budget">Budget</label><select id="budget" name="budget">{budget_opts}</select></div>
            <div class="field full"><label for="refs">Reference images</label>
              <label class="file" for="refs" data-default="Tap to attach reference images (optional)">Tap to attach reference images (optional)</label>
              <input id="refs" name="refs" type="file" accept="image/*" multiple hidden></div>
            <div class="field full"><label for="message">Anything else?</label><textarea id="message" name="message" placeholder="Questions, scheduling notes, accessibility needs…" style="min-height:90px"></textarea></div>
          </div>
          <button class="btn btn--primary btn--block mt-m" type="submit">Request consultation {ic('arrow')}</button>
          <p class="form-note">By submitting you agree to be contacted about your enquiry. We never share your details. See our <a href="privacy.html" style="color:var(--blue)">Privacy Policy</a>.</p>
          </div>
        </form>
      </div>
      <aside class="form-aside" data-reveal data-reveal-delay="1">
        <div class="aside-card"><h4>What happens next</h4><ul>{expect_html}</ul></div>
        <div class="aside-card" style="background:#1a1f26;color:#f4f4f2">
          <h4 style="color:#fff">Prefer to talk first?</h4>
          <p style="color:rgba(244,244,242,.75);margin-bottom:16px;font-size:.95rem">We're happy to answer questions before you commit to anything.</p>
          <a class="btn btn--light btn--block" href="tel:{PHONE_RAW}" style="margin-bottom:10px">{ic('phone')} Call {PHONE_DISPLAY}</a>
          <a class="btn btn--ghost btn--block" href="sms:{PHONE_RAW}" style="color:#fff;border-color:rgba(255,255,255,.3)">{ic('sms')} Text the studio</a>
        </div>
        <div class="aside-card"><h4>Deposits</h4><p style="font-size:.95rem;color:var(--ink-soft)">A small deposit secures your appointment and goes toward the final cost. It's fully explained before you book — no surprises.</p></div>
      </aside>
    </div>
  </div></section>
</main>"""
    return head(title,desc,"booking.html",0,schema)+header("booking.html")+body+page_end()
write("booking.html", booking())

def aftercare():
    title="Tattoo Aftercare Guide | Healing Timeline — Noble Ink Edmonton"
    desc=("A complete tattoo aftercare guide from Noble Ink Tattoo Edmonton: healing timeline, "
          "recommended products, what to do and what to avoid for a clean, vibrant heal.")
    schema=[schema_localbusiness(),schema_breadcrumb([("Home","index.html"),("Aftercare","aftercare.html")])]
    timeline=[("Day 1–2","Wrap &amp; first wash","Keep the initial wrap on as advised. Gently wash with lukewarm water and fragrance-free soap, pat dry, and apply a thin layer of recommended balm."),
              ("Day 3–6","Tight &amp; tender","The area may feel tight and look slightly raised. Wash 2–3 times daily and moisturize lightly. Avoid soaking, sweating heavily and direct sun."),
              ("Day 7–14","Peeling &amp; flaking","Light flaking and itching are normal — never pick or scratch. Keep moisturizing. The skin is repairing beneath the surface."),
              ("Week 2–4","Settling in","The surface looks healed but deeper layers are still recovering. Keep it moisturized and protected from the sun."),
              ("Week 4+","Fully healed","Your tattoo has settled into its final look. Long-term, sunscreen is the single best thing for keeping it crisp and bright.")]
    tl_html="".join(f'<div class="tl-item" data-reveal><span class="day">{d}</span><h3>{t}</h3><p>{p}</p></div>' for d,t,p in timeline)
    do=["Wash gently with clean hands and fragrance-free soap","Apply a thin layer of recommended aftercare balm","Keep it moisturized — never let it dry out completely","Wear loose, breathable clothing over the area","Stay hydrated and sleep on clean sheets","Let it breathe; less is more"]
    dont=["Pick, scratch or peel flaking skin","Soak in baths, pools, lakes or hot tubs","Expose it to direct sun or tanning beds","Over-apply product or smother the tattoo","Shave or exfoliate the area while healing","Work out to heavy sweating for the first week"]
    do_html="".join(f'<li>{ic("check")}<span>{x}</span></li>' for x in do)
    dont_html="".join(f'<li>{ic("x")}<span>{x}</span></li>' for x in dont)
    prods=[("drop","Fragrance-free cleanser","A gentle, unscented soap to keep the area clean without irritation."),
           ("leaf","Healing balm / butter","A thin layer of a recommended tattoo balm or unscented moisturizer keeps skin supple."),
           ("shield","Broad-spectrum SPF 30+","Once healed, sunscreen is the #1 way to protect your tattoo's clarity for life.")]
    prod_html="".join(f'<div class="card" data-reveal data-reveal-delay="{i+1}"><div class="ic">{ic(k)}</div><h3>{t}</h3><p>{d}</p></div>' for i,(k,t,d) in enumerate(prods))
    body=f"""
<main id="main">
  {page_hero("Aftercare","Your tattoo, healed beautifully.","Great healing is half artistry, half care. Follow this guide and reach out any time — we're here for the whole journey, not just the session.",[("Home","index.html"),("Aftercare","aftercare.html")])}
  <section class="section section--white"><div class="container">
    <div class="section-head" data-reveal><span class="eyebrow">Healing Timeline</span><h2>What to expect, week by week</h2></div>
    <div class="timeline">{tl_html}</div>
  </div></section>
  <section class="section section--paper"><div class="container">
    <div class="section-head center" data-reveal><span class="eyebrow eyebrow--center">The Essentials</span><h2>Do &amp; don't</h2></div>
    <div class="dd-grid">
      <div class="dd-card do" data-reveal><h3>{ic('check')} Do</h3><ul>{do_html}</ul></div>
      <div class="dd-card dont" data-reveal data-reveal-delay="1"><h3>{ic('x')} Avoid</h3><ul>{dont_html}</ul></div>
    </div>
  </div></section>
  <section class="section section--white"><div class="container">
    <div class="section-head center" data-reveal><span class="eyebrow eyebrow--center">Recommended Products</span><h2>Keep it simple</h2></div>
    <div class="cards cards--3">{prod_html}</div>
    <p class="center mt-l" data-reveal style="max-width:60ch;margin-inline:auto;color:var(--muted)">If anything looks unusually red, swollen or painful after a few days, contact us and consider seeing a healthcare professional. When in doubt, ask — we'd always rather hear from you.</p>
  </div></section>
  <section class="section--tight section--paper"><div class="container"><div class="cta-band" data-reveal>
    <h2>Questions while you heal?</h2><p>Text or call the studio — we answer aftercare questions for every client, no matter how small.</p>
    <div class="hero-actions"><a class="btn btn--light" href="sms:{PHONE_RAW}">{ic('sms')} Text the studio</a><a class="btn btn--ghost" href="faq.html">Read the FAQ</a></div>
  </div></div></section>
</main>"""
    return head(title,desc,"aftercare.html",0,schema)+header("aftercare.html")+body+page_end()
write("aftercare.html", aftercare())

FAQS=[("How much do tattoos cost?","Pricing depends on size, detail, placement and time. Smaller fine-line pieces typically start around $160, while larger or multi-session work is quoted individually or at a day rate. You'll always get a clear estimate at your consultation — never a surprise."),
      ("How do I prepare for my appointment?","Sleep well, eat a proper meal beforehand, and stay hydrated. Wear comfortable clothing that gives easy access to the area. Avoid alcohol for 24 hours before, and skip blood-thinners unless medically required. Bring a valid ID."),
      ("Do you require a deposit?","Yes. A small deposit secures your date and goes toward the final cost of your tattoo. It covers the design time Navjot invests upfront. The full deposit policy is explained before you book."),
      ("How do I book an appointment?","Start with the booking form on this site, or call or text the studio. We'll discuss your idea, confirm sizing and placement, and set a consultation or appointment that works for you."),
      ("How long does healing take?","The surface heals in about 2–3 weeks, with deeper layers settling over 4–6 weeks. Following the aftercare guide closely is the best way to keep your tattoo crisp and vibrant."),
      ("Do you do cover-ups?","Absolutely. Cover-ups and reworks are a specialty. Some older tattoos need a consultation to assess what's possible, so send a clear photo when you enquire and we'll talk through your options honestly."),
      ("Is it your first tattoo?","First-timers are always welcome. We'll walk you through every step, keep the pace comfortable, and answer anything you're unsure about. There's no such thing as a silly question here."),
      ("What ages do you tattoo?","Clients must be 18 or older with valid government-issued photo ID. This is a firm legal requirement in Alberta with no exceptions.")]

def faq():
    title="Tattoo FAQ | Pricing, Deposits, Healing — Noble Ink Edmonton"
    desc=("Answers to common tattoo questions: cost, preparation, deposits, booking, healing time and "
          "cover-ups at Noble Ink Tattoo in Edmonton.")
    faq_schema={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[
        {"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a.replace("&","&amp;")}} for q,a in FAQS]}
    schema=[schema_localbusiness(),schema_breadcrumb([("Home","index.html"),("FAQ","faq.html")]),faq_schema]
    items=""
    for q,a in FAQS:
        items+=f'''<div class="faq-item" data-reveal><button class="faq-q">{q}<span class="pm" aria-hidden="true"></span></button><div class="faq-a"><p>{a}</p></div></div>'''
    body=f"""
<main id="main">
  {page_hero("FAQ","The honest answers, up front.","Everything clients usually want to know before booking. Still unsure about something? Call, text or send us a message — we're glad to help.",[("Home","index.html"),("FAQ","faq.html")])}
  <section class="section--tight section--white"><div class="container"><div class="faq-list">{items}</div>
    <p class="center mt-l" data-reveal><a class="btn btn--primary" href="booking.html">Book a consultation {ic('arrow')}</a></p>
  </div></section>
</main>"""
    return head(title,desc,"faq.html",0,schema)+header("faq.html")+body+page_end()
write("faq.html", faq())

def contact():
    title="Contact & Location | Noble Ink Tattoo, Jasper Avenue Edmonton"
    desc=("Visit Noble Ink Tattoo in downtown Edmonton on Jasper Avenue. Call, text, email or get "
          "directions. Open Tuesday to Saturday, by appointment.")
    schema=[schema_localbusiness(),schema_breadcrumb([("Home","index.html"),("Contact","contact.html")])]
    info=[("pin","Studio","{}<br>{}, {} {}".format(ADDR_STREET,ADDR_CITY,ADDR_REGION,ADDR_ZIP),MAPS_DIR,"Get directions"),
          ("phone","Call",PHONE_DISPLAY,"tel:"+PHONE_RAW,None),
          ("sms","Text",PHONE_DISPLAY,"sms:"+PHONE_RAW,None),
          ("mail","Email",EMAIL,"mailto:"+EMAIL,None),
          ("clock","Hours","Tue–Sat · 11am–7pm<br>Sun–Mon · By appointment",None,None),
          ("ig","Instagram","@nobleinktattoo",INSTAGRAM,None)]
    rows=""
    for k,label,val,link,cta in info:
        inner = f'<a href="{link}" target="_blank" rel="noopener">{val}</a>' if (link and "http" in link) else (f'<a href="{link}">{val}</a>' if link else f'<p>{val}</p>')
        ctah = f'<br><a class="link-arrow" href="{link}" target="_blank" rel="noopener" style="margin-top:6px">{cta} {ic("arrow")}</a>' if cta else ""
        rows+=f'<div class="info-row"><div class="ic">{ic(k)}</div><div><h4>{label}</h4>{inner}{ctah}</div></div>'
    body=f"""
<main id="main">
  {page_hero("Contact","Come find us downtown.","We're on Jasper Avenue in the heart of Edmonton. Reach out however suits you — phone, text, email or the form — and we'll get right back to you.",[("Home","index.html"),("Contact","contact.html")])}
  <section class="section--tight section--white"><div class="container">
    <div class="contact-grid">
      <div data-reveal>
        <div class="map-frame"><iframe src="{MAPS_EMBED}" loading="lazy" title="Map to Noble Ink Tattoo, Edmonton" referrerpolicy="no-referrer-when-downgrade"></iframe></div>
        <a class="btn btn--primary mt-m" href="{MAPS_DIR}" target="_blank" rel="noopener">{ic('pin')} Get directions</a>
      </div>
      <div class="info-list" data-reveal data-reveal-delay="1">{rows}</div>
    </div>
  </div></section>
  <section class="section--tight section--paper"><div class="container"><div class="cta-band" data-reveal>
    <h2>Ready to book your piece?</h2><p>Skip the back-and-forth and send your idea straight through — we'll take it from there.</p>
    <div class="hero-actions"><a class="btn btn--light" href="booking.html">Book a consultation {ic('arrow')}</a><a class="btn btn--ghost" href="tel:{PHONE_RAW}">{ic('phone')} {PHONE_DISPLAY}</a></div>
  </div></div></section>
</main>"""
    return head(title,desc,"contact.html",0,schema)+header("contact.html")+body+page_end()
write("contact.html", contact())

def privacy():
    title="Privacy Policy | Noble Ink Tattoo Edmonton"
    desc="How Noble Ink Tattoo collects, uses and protects your personal information."
    schema=[schema_breadcrumb([("Home","index.html"),("Privacy Policy","privacy.html")])]
    body=f"""
<main id="main">
  {page_hero("Legal","Privacy Policy","Your trust matters to us offline and online. This explains what we collect and how we use it.",[("Home","index.html"),("Privacy","privacy.html")])}
  <section class="section--tight section--white"><div class="container"><div class="prose" data-reveal>
    <p class="updated">Last updated: January 2026</p>
    <p>{BIZ} ("we", "us") operates this website. We respect your privacy and handle your information in line with Canada's Personal Information Protection and Electronic Documents Act (PIPEDA) and Alberta's Personal Information Protection Act (PIPA).</p>
    <h2>Information we collect</h2>
    <p>When you submit a booking or contact form, we collect the details you provide, such as:</p>
    <ul><li>Your name, phone number and email address</li><li>Details about your tattoo idea, placement, size, budget and preferred dates</li><li>Any reference images or messages you choose to share</li></ul>
    <p>We may also collect basic, anonymized analytics about how visitors use this site to improve it.</p>
    <h2>How we use your information</h2>
    <ul><li>To respond to your enquiry and arrange consultations or appointments</li><li>To prepare your custom design and manage your booking</li><li>To send appointment reminders or aftercare information you request</li><li>To meet our legal and health-records obligations as a licensed studio</li></ul>
    <h2>How we protect it</h2>
    <p>We use reasonable administrative and technical safeguards to protect your information and limit access to those who need it to serve you. We never sell your personal information.</p>
    <h2>Sharing</h2>
    <p>We do not share your details with third parties except trusted service providers who help us operate (for example, scheduling or email tools), and only as needed to provide our services, or where required by law.</p>
    <h2>Your choices</h2>
    <p>You may request access to, correction of, or deletion of your personal information at any time by emailing <a href="mailto:{EMAIL}">{EMAIL}</a>. You can opt out of any non-essential messages whenever you like.</p>
    <h2>Cookies &amp; analytics</h2>
    <p>This site may use privacy-friendly analytics and standard cookies to keep the site working and understand general usage. You can control cookies through your browser settings.</p>
    <h2>Contact</h2>
    <p>Questions about this policy? Reach us at <a href="mailto:{EMAIL}">{EMAIL}</a> or {PHONE_DISPLAY}.</p>
    <p style="color:var(--muted);font-size:.86rem;margin-top:30px">This policy is provided for general information and is not legal advice. Please have it reviewed by a qualified professional before publishing.</p>
  </div></div></section>
</main>"""
    return head(title,desc,"privacy.html",0,schema)+header("privacy.html")+body+page_end()
write("privacy.html", privacy())

# ---------------- Local SEO landing pages ----------------
LOCATIONS = {
 "downtown-edmonton": {
   "name":"Downtown Edmonton","kw":"Tattoo Studio Downtown Edmonton",
   "lead":"Right in the core on Jasper Avenue — the most central custom tattoo studio in Edmonton, minutes from the ICE District, Rogers Place and the river valley.",
   "intro":["Noble Ink sits in the heart of downtown Edmonton, a short walk from Jasper Avenue's restaurants, the ICE District and Churchill Square. For anyone living or working in the core, a premium custom tattoo is genuinely around the corner.",
            "Our downtown clients are a mix of professionals on a lunch-hour consultation, students from MacEwan and Grant MacEwan, and creatives from the warehouse district — all looking for fine line, black &amp; grey and realism work that's done right."],
   "near":["Jasper Avenue","ICE District &amp; Rogers Place","Churchill Square","MacEwan University","The river valley"],
   "drive":"Easy LRT and bus access, with parking nearby."},
 "south-edmonton": {
   "name":"South Edmonton","kw":"Tattoo Artist South Edmonton",
   "lead":"Serving South Edmonton, Windermere, Terwillegar and the Magrath area with custom fine line, black & grey and realism — a short, straight drive up to our downtown studio.",
   "intro":["South Edmonton clients come to Noble Ink for work that stands apart from the busier South Common and Whyte Ave shops. The trip downtown is quick via Gateway Boulevard or the Whitemud, and well worth it for a fully custom piece.",
            "Whether you're in Windermere, Terwillegar, Riverbend or near South Edmonton Common, you'll find a calmer, more considered tattoo experience than a walk-in counter — every design drawn for you."],
   "near":["Windermere &amp; Ambleside","Terwillegar &amp; Riverbend","South Edmonton Common","Magrath &amp; Rutherford","Whyte Avenue"],
   "drive":"About 15–20 minutes via Gateway Blvd or the Whitemud."},
 "north-edmonton": {
   "name":"North Edmonton","kw":"Tattoo Shop North Edmonton",
   "lead":"A trusted custom tattoo studio for North Edmonton — from Castle Downs and Griesbach to Clareview — specializing in fine line, black & grey and cover-ups.",
   "intro":["For North Edmonton residents, Noble Ink offers a level of custom artistry that's worth the trip down to the core. Clients from Castle Downs, Griesbach, Beaumaris and Clareview choose us for original work and an immaculate, licensed space.",
            "If you've been searching for a tattoo shop in North Edmonton that focuses on bespoke design rather than flash, our downtown studio is a quick run down 97 Street or St. Albert Trail."],
   "near":["Castle Downs","Griesbach","Clareview","Northgate","St. Albert Trail corridor"],
   "drive":"Roughly 15–20 minutes via 97 Street or St. Albert Trail."},
 "sherwood-park": {
   "name":"Sherwood Park","kw":"Tattoo Artist Sherwood Park",
   "lead":"Sherwood Park's go-to for custom fine line, realism and black & grey tattoos — a short hop across the Henday to our downtown Edmonton studio.",
   "intro":["Sherwood Park and Strathcona County clients regularly make the easy drive to Noble Ink for tattoos with real artistic intent. The Anthony Henday and Sherwood Park Freeway put us within easy reach of Broadmoor, Glen Allan and Summerwood.",
            "Rather than settle for the nearest shop, Park residents come to us for a fully custom process — your idea, drawn by hand, in a calm and spotless studio."],
   "near":["Broadmoor","Glen Allan","Summerwood","Emerald Hills","Baseline Road"],
   "drive":"About 20 minutes via Sherwood Park Freeway or the Henday."},
 "st-albert": {
   "name":"St. Albert","kw":"Tattoo Studio St. Albert",
   "lead":"Custom tattoos for St. Albert — fine line, black & grey, realism and cover-ups — just down St. Albert Trail at our downtown Edmonton studio.",
   "intro":["St. Albert clients value craft, and Noble Ink delivers it. From Grandin and Akinsdale to Erin Ridge and Jensen Lakes, the run down St. Albert Trail to our downtown space is quick and direct.",
            "We're a popular choice for St. Albert residents who want a bespoke, gallery-calm tattoo experience instead of a high-traffic walk-in shop — every piece designed from scratch."],
   "near":["Grandin","Akinsdale","Erin Ridge","Jensen Lakes","St. Albert Trail"],
   "drive":"About 20 minutes straight down St. Albert Trail."},
 "leduc": {
   "name":"Leduc","kw":"Tattoo Artist Leduc",
   "lead":"Serving Leduc and Nisku with premium custom tattoos — fine line, realism, black & grey and cover-ups — a simple drive up the QEII to downtown Edmonton.",
   "intro":["Leduc and Nisku clients make the straightforward trip up Highway 2 to Noble Ink for tattoos that are genuinely one-of-a-kind. It's a clean, direct route to a studio that treats every booking as a custom commission.",
            "If you're near the Leduc Recreation Centre, Telford Lake or anywhere in the county, you'll find our downtown studio an easy, worthwhile destination for serious custom work."],
   "near":["Leduc city centre","Nisku","Telford Lake","Beaumont (nearby)","Edmonton International Airport"],
   "drive":"About 25–30 minutes north on the QEII (Highway 2)."},
 "beaumont": {
   "name":"Beaumont","kw":"Tattoo Studio Beaumont",
   "lead":"Beaumont's choice for custom fine line, black & grey and realism tattoos — a quick drive into our downtown Edmonton studio.",
   "intro":["Beaumont clients come to Noble Ink for artwork with intention. The trip in via 50 Street or the Henday is short, leading to a calm, fully-licensed studio where your design is created just for you.",
            "From Four Seasons and Montrose to Dansereau Meadows, Beaumont residents choose us when they want bespoke tattooing rather than a generic walk-in experience."],
   "near":["Four Seasons","Montrose","Dansereau Meadows","Coloniale","50 Street corridor"],
   "drive":"About 20–25 minutes via 50 Street or the Anthony Henday."},
}

def location_page(slug, d):
    url = "locations/tattoo-"+slug+".html"
    title = f"{d['kw']} | Custom Tattoos near {d['name']} — Noble Ink"
    desc = (f"Looking for a tattoo artist near {d['name']}? Noble Ink Tattoo offers custom fine line, "
            f"black & grey, realism and cover-up tattoos for {d['name']} clients. Book a consultation today.")
    biz = schema_localbusiness()
    schema=[biz, schema_breadcrumb([("Home","index.html"),(d['name'],url)])]
    near_html = "".join(f'<span class="chip">{n}</span>' for n in d["near"])
    intro_html = "".join(f"<p>{p}</p>" for p in d["intro"])
    services=[("finework-01","Fine Line"),("blackgrey-01","Black &amp; Grey"),("realism-01","Realism"),("coverup-01","Cover-Ups")]
    svc_html="".join(f'''<a class="tile" href="../portfolio.html" data-cat="{c}"><img loading="lazy" src="../assets/images/{s}.svg" alt="{c} tattoo for {d['name']} clients" width="900" height="1100"></a>''' for s,c in services)
    why=[("shield","Licensed &amp; spotless","Fully permitted to Alberta Health standards with single-use needles."),
         ("user","One artist, start to finish","Work directly with Navjot from first sketch to final line."),
         ("palette","100% custom","No flash, no repeats — a design made only for you."),
         ("spark","Worth the short drive","{}".format(d["drive"]))]
    why_html="".join(f'<div class="card" data-reveal data-reveal-delay="{i+1}"><div class="ic">{ic(k)}</div><h3>{t}</h3><p>{p}</p></div>' for i,(k,t,p) in enumerate(why))
    body=f"""
<main id="main">
  <section class="page-hero">
    <div class="container">
      <nav class="breadcrumb" aria-label="Breadcrumb"><a href="../index.html">Home</a><span>/</span><span aria-current="page">{d['name']}</span></nav>
      <span class="eyebrow" data-reveal>{d['kw']}</span>
      <h1 data-reveal data-reveal-delay="1">Custom tattoos near <span class="serif-em">{d['name']}</span></h1>
      <p class="lead" data-reveal data-reveal-delay="2">{d['lead']}</p>
      <div class="hero-actions mt-m" data-reveal data-reveal-delay="3">
        <a class="btn btn--primary" href="../booking.html">Book a consultation {ic('arrow')}</a>
        <a class="btn btn--ghost" href="tel:{PHONE_RAW}">{ic('phone')} {PHONE_DISPLAY}</a>
      </div>
    </div>
  </section>

  <section class="section--tight section--white"><div class="container split">
    <div class="split-body" data-reveal>
      <span class="eyebrow">Serving {d['name']}</span>
      <h2>Bespoke tattooing, close to home</h2>
      {intro_html}
      <p class="text-muted" style="font-size:.9rem;margin-top:6px"><strong>Areas we serve nearby:</strong></p>
      <div class="chips">{near_html}</div>
    </div>
    <div class="split-media" data-reveal data-reveal-delay="1"><img src="../assets/images/studio-01.svg" alt="Noble Ink Tattoo studio serving {d['name']}" width="900" height="1100"></div>
  </div></section>

  <section class="section section--paper"><div class="container">
    <div class="section-head center" data-reveal><span class="eyebrow eyebrow--center">Popular with {d['name']} clients</span><h2>Styles we're known for</h2></div>
    <div class="gallery" style="columns:4">{svc_html}</div>
    <p class="center mt-l" data-reveal><a class="btn btn--ghost" href="../portfolio.html">View full portfolio {ic('arrow')}</a></p>
  </div></section>

  <section class="section section--white"><div class="container">
    <div class="section-head center" data-reveal><span class="eyebrow eyebrow--center">Why {d['name']} chooses Noble Ink</span><h2>Premium work, honest care</h2></div>
    <div class="cards cards--4">{why_html}</div>
  </div></section>

  <section class="section--tight section--paper"><div class="container"><div class="cta-band" data-reveal>
    <img class="ornament" src="../assets/images/hero-art.svg" alt="" aria-hidden="true">
    <h2>{d['name']}, let's design your piece.</h2>
    <p>Send your idea through our quick booking form and Navjot will be in touch within a day or two.</p>
    <div class="hero-actions"><a class="btn btn--light" href="../booking.html">Book a consultation {ic('arrow')}</a><a class="btn btn--ghost" href="../contact.html">Get directions</a></div>
  </div></div></section>
</main>"""
    # location pages use depth=1
    return head(title,desc,url,1,schema)+header("",1)+body+page_end(1)

for slug,d in LOCATIONS.items():
    write("locations/tattoo-"+slug+".html", location_page(slug,d))

print("ALL PAGES BUILT")
