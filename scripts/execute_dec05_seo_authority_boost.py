#!/usr/bin/env python3
"""
Dec 05, 2026 SEO Authority, Schema, Clean DOM & Internal Link Boost:
1. Fixes all 21 broken image/logo URLs in OG/Twitter meta & JSON-LD Schema across 10 HTML files.
2. Adds missing BreadcrumbList JSON-LD schema to ayodhya-tour-package.html and kashi-vishwanath-tour-package.html.
3. Cleans index.html: removes misplaced duplicate Dev Deepawali package cards inside blog & testimonials grids,
   removes duplicate Kashi Darshan blog card, updates stale Nov card to Dec 2026 Winter Yatra Guide, and refreshes announcement bar.
4. Boosts sitewide internal linking graph across city guides & flagship money pages so underlinked Metro-to-Ayodhya,
   Mathura-Vrindavan, Lucknow-Ayodhya, Ramayana Circuit, Winter, New Year 2027 & Magh Mela 2027 pages gain strong PageRank flow.
5. Updates blog.html with the new December 2026 Winter Yatra Guide card at top.
6. Pretty-prints sitemap.xml cleanly with all active 104 URLs (2026-12-05), updates rss.xml, llms.txt & schema dateModified.
"""

import os
import re
import glob
import xml.etree.ElementTree as ET
from xml.dom import minidom

BASE_DIR = "/Users/rishabhjaiswal/.gemini/antigravity/scratch/kashidharshan"
TODAY_DATE = "2026-12-05"
TODAY_DATETIME = "2026-12-05T20:45:00+05:30"
TODAY_RSS_DATE = "Sat, 05 Dec 2026 20:45:00 +0530"

NEW_BLOG_SLUG = "blog-varanasi-ayodhya-december-winter-tour-package-guide"
NEW_BLOG_URL = f"https://www.kashidharshan.com/{NEW_BLOG_SLUG}"

# 1. Replace broken asset URLs across all HTML
IMAGE_REPLACEMENTS = {
    "chitrakoot-tour-package.html": [
        ("https://www.kashidharshan.com/images/kashi-dharshan-logo.png", "https://www.kashidharshan.com/assets/logo.png"),
        ("https://www.kashidharshan.com/images/og-main.jpg", "https://www.kashidharshan.com/assets/destinations/mandakini-river.webp"),
    ],
    "mathura-tour-package.html": [
        ("https://www.kashidharshan.com/images/kashi-dharshan-logo.png", "https://www.kashidharshan.com/assets/logo.png"),
        ("https://www.kashidharshan.com/images/og-main.jpg", "https://www.kashidharshan.com/assets/destinations/vishram-ghat.webp"),
    ],
    "vrindavan-tour-package.html": [
        ("https://www.kashidharshan.com/images/kashi-dharshan-logo.png", "https://www.kashidharshan.com/assets/logo.png"),
        ("https://www.kashidharshan.com/images/og-main.jpg", "https://www.kashidharshan.com/assets/destinations/prem-mandir.webp"),
    ],
    "prayagraj-tour-package.html": [
        ("https://www.kashidharshan.com/images/kashi-dharshan-logo.png", "https://www.kashidharshan.com/assets/logo.png"),
        ("https://www.kashidharshan.com/images/og-main.jpg", "https://www.kashidharshan.com/assets/destinations/triveni-sangam.webp"),
    ],
    "vindhyachal-tour-package.html": [
        ("https://www.kashidharshan.com/images/kashi-dharshan-logo.png", "https://www.kashidharshan.com/assets/logo.png"),
        ("https://www.kashidharshan.com/images/og-main.jpg", "https://www.kashidharshan.com/assets/vindhyachal.webp"),
    ],
    "naimisharanya-tour-package.html": [
        ("https://www.kashidharshan.com/images/kashi-dharshan-logo.png", "https://www.kashidharshan.com/assets/logo.png"),
        ("https://www.kashidharshan.com/images/og-main.jpg", "https://www.kashidharshan.com/assets/reviews/kashi-temple.jpg"),
    ],
    "about.html": [
        ("https://www.kashidharshan.com/images/kashi-dharshan-logo.png", "https://www.kashidharshan.com/assets/logo.png"),
        ("https://www.kashidharshan.com/images/og-main.jpg", "https://www.kashidharshan.com/assets/reviews/kashi-temple.jpg"),
    ],
    "feedback.html": [
        ("https://www.kashidharshan.com/images/og-main.jpg", "https://www.kashidharshan.com/assets/reviews/ayodhya-family.jpg"),
    ],
    "thankyou.html": [
        ("https://www.kashidharshan.com/images/og-main.jpg", "https://www.kashidharshan.com/assets/reviews/kashi-temple.jpg"),
    ],
    "blog-varanasi-local-sightseeing-tour-package.html": [
        ("https://www.kashidharshan.com/images/og-main.jpg", "https://www.kashidharshan.com/assets/destinations/ganga-aarti.webp"),
    ],
    "blog-varanasi-dev-deepawali-2026-vip-boat-booking-guide.html": [
        ("https://www.kashidharshan.com/assets/reviews/ganga-aarti-night.jpg", "https://www.kashidharshan.com/assets/destinations/ganga-aarti.webp"),
    ],
}

def fix_broken_images():
    fixed = 0
    for fn, pairs in IMAGE_REPLACEMENTS.items():
        fp = os.path.join(BASE_DIR, fn)
        if not os.path.exists(fp):
            continue
        with open(fp, "r", encoding="utf-8") as f:
            c = f.read()
        orig = c
        for old, new in pairs:
            c = c.replace(old, new)
        if c != orig:
            with open(fp, "w", encoding="utf-8") as f:
                f.write(c)
            fixed += 1
            print(f"✅ Fixed broken meta/schema image URLs in {fn}")
    print(f"Total files fixed for broken image/logo URLs: {fixed}")

# 2. Add missing BreadcrumbList JSON-LD to ayodhya-tour-package & kashi-vishwanath-tour-package
def fix_missing_breadcrumbs_schema():
    ayodhya_fp = os.path.join(BASE_DIR, "ayodhya-tour-package.html")
    with open(ayodhya_fp, "r", encoding="utf-8") as f:
        ac = f.read()
    if '"BreadcrumbList"' not in ac:
        crumb_obj = """,
    {
      "@type": "BreadcrumbList",
      "itemListElement": [
        { "@type": "ListItem", "position": 1, "name": "Home", "item": "https://www.kashidharshan.com/" },
        { "@type": "ListItem", "position": 2, "name": "Services", "item": "https://www.kashidharshan.com/services" },
        { "@type": "ListItem", "position": 3, "name": "Ayodhya Tour Package", "item": "https://www.kashidharshan.com/ayodhya-tour-package" }
      ]
    }
  ]
}"""
        ac = re.sub(r'\n\s*\]\s*\}\s*</script>', crumb_obj + "\n</script>", ac, count=1)
        with open(ayodhya_fp, "w", encoding="utf-8") as f:
            f.write(ac)
        print("✅ Added BreadcrumbList schema to ayodhya-tour-package.html")

    kv_fp = os.path.join(BASE_DIR, "kashi-vishwanath-tour-package.html")
    with open(kv_fp, "r", encoding="utf-8") as f:
        kc = f.read()
    if '"BreadcrumbList"' not in kc:
        kv_crumb = """
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "BreadcrumbList",
  "itemListElement": [
    { "@type": "ListItem", "position": 1, "name": "Home", "item": "https://www.kashidharshan.com/" },
    { "@type": "ListItem", "position": 2, "name": "Services", "item": "https://www.kashidharshan.com/services" },
    { "@type": "ListItem", "position": 3, "name": "Kashi Vishwanath Tour Package", "item": "https://www.kashidharshan.com/kashi-vishwanath-tour-package" }
  ]
}
</script>"""
        kc = kc.replace("</head>", kv_crumb + "\n</head>", 1)
        with open(kv_fp, "w", encoding="utf-8") as f:
            f.write(kc)
        print("✅ Added BreadcrumbList schema to kashi-vishwanath-tour-package.html")

# 3. Clean index.html misplaced/duplicate cards and refresh seasonal content
def clean_index_html():
    idx_fp = os.path.join(BASE_DIR, "index.html")
    with open(idx_fp, "r", encoding="utf-8") as f:
        c = f.read()

    # Update announcement bar
    c = re.sub(
        r'<span>🚩 Official UP Sacred Yatra Agency [^<]+</span>',
        '<span>🚩 Official UP Sacred Yatra Agency — Dec 2026 Winter &amp; Christmas Yatra · New Year 2027 &amp; Prayagraj Magh Mela 2027 Bookings Open! &nbsp;&nbsp;&nbsp;&nbsp;•&nbsp;&nbsp;&nbsp;&nbsp; ⭐ 4.9★ Rated · 12,000+ Happy Pilgrims &nbsp;&nbsp;&nbsp;&nbsp;•&nbsp;&nbsp;&nbsp;&nbsp; 💬 WhatsApp +91 70119 60307</span>',
        c
    )

    # Remove misplaced <!-- DEV DEEPAWALI 2026 FESTIVAL PACKAGE CARD --> blocks inside blog grid & testimonials grid
    c = re.sub(
        r'\s*<!-- DEV DEEPAWALI 2026 FESTIVAL PACKAGE CARD -->\s*<a class="card pkg reveal"[^>]*blog-varanasi-dev-deepawali-tour-package-2026-complete-itinerary-cost[^>]*>.*?</a>',
        '',
        c,
        flags=re.S
    )
    print("✅ Removed misplaced Dev Deepawali package cards from index.html grids")

    # Replace expired Ganga Mahotsav 2026 blog card on homepage with December 2026 Winter Yatra Guide card
    ganga_mahotsav_pattern = r'<!-- VARANASI GANGA MAHOTSAV 2026 CARD -->\s*<article class="card blog-card reveal"[^>]*>.*?</article>'
    dec_winter_card = """<!-- DECEMBER 2026 WINTER YATRA CARD -->
      <article class="card blog-card reveal" style="border: 2px solid #b45309; background: #fffcf7;">
        <a href="blog-varanasi-ayodhya-december-winter-tour-package-guide" class="bc-img"><img width="600" height="400" src="assets/destinations/ganga-aarti.webp" alt="December 2026 Winter Kashi and Ayodhya Tour Guide" loading="lazy" decoding="async"></a>
        <div class="bc-body">
          <span class="bc-meta" style="color:#b45309; font-weight:800;">❄️ Dec 2026 · Christmas &amp; Winter Guide</span>
          <h3><a href="blog-varanasi-ayodhya-december-winter-tour-package-guide">December 2026 Kashi &amp; Ayodhya Winter Tour Guide</a></h3>
          <p>6:00 PM winter Ganga Aarti timings, Christmas holiday VIP slots, fog-safe highway travel hours &amp; heated hotel rates.</p>
          <a class="link-arrow bc-foot" href="blog-varanasi-ayodhya-december-winter-tour-package-guide" style="color:#b45309; font-weight:700;">Read Winter Guide <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M5 12h14M13 6l6 6-6 6"/></svg></a>
        </div>
      </article>"""
    c = re.sub(ganga_mahotsav_pattern, dec_winter_card, c, count=1, flags=re.S)

    # Remove duplicate <!-- KASHI DARSHAN PILLAR GUIDE CARD -->
    dup_kashi_pattern = r'\s*<!-- KASHI DARSHAN PILLAR GUIDE CARD -->\s*<article class="card blog-card reveal"[^>]*>.*?</article>'
    c = re.sub(dup_kashi_pattern, '', c, count=1, flags=re.S)
    print("✅ Refreshed index.html seasonal cards & removed duplicate Kashi Darshan card")

    with open(idx_fp, "w", encoding="utf-8") as f:
        f.write(c)

# 4. Boost internal linking graph on City Guides & Money Pages
CROSS_LINKS = {
    "ayodhya-guide.html": """
<section class="section" style="padding-top:10px;">
  <div class="container" style="max-width:980px;">
    <div style="background:#fffcf7; border:1.5px solid #e5d5bc; border-radius:14px; padding:22px 24px;">
      <h3 style="color:var(--maroon); font-family:var(--font-display); margin-top:0; margin-bottom:10px; font-size:1.3rem;">🚩 Book City-Wise &amp; Express Ayodhya Tour Packages</h3>
      <p style="margin:0 0 12px; color:var(--ink-2); font-size:0.95rem;">Plan your Ram Mandir VIP Darshan from any major Indian city with verified hotels &amp; AC cabs:</p>
      <div style="display:flex; flex-wrap:wrap; gap:10px 18px; font-size:0.92rem;">
        <a href="ayodhya-tour-package" style="color:var(--maroon); font-weight:700;">Ayodhya Tour Package 2026</a>
        <a href="ayodhya-same-day-tour" style="color:var(--maroon); font-weight:700;">1-Day Same Day Ayodhya Tour</a>
        <a href="ayodhya-dharshan-tour-package" style="color:var(--maroon); font-weight:700;">3-Day Ayodhya Family Package</a>
        <a href="lucknow-to-ayodhya-same-day-tour-package" style="color:var(--maroon); font-weight:700;">Lucknow to Ayodhya Cab Tour</a>
        <a href="delhi-to-ayodhya-tour-package" style="color:var(--maroon); font-weight:700;">Delhi to Ayodhya Package</a>
        <a href="mumbai-to-ayodhya-tour-package" style="color:var(--maroon); font-weight:700;">Mumbai to Ayodhya Package</a>
        <a href="bengaluru-to-ayodhya-tour-package" style="color:var(--maroon); font-weight:700;">Bengaluru to Ayodhya Package</a>
        <a href="ahmedabad-to-ayodhya-tour-package" style="color:var(--maroon); font-weight:700;">Ahmedabad to Ayodhya Package</a>
        <a href="hyderabad-to-ayodhya-tour-package" style="color:var(--maroon); font-weight:700;">Hyderabad to Ayodhya Package</a>
        <a href="kolkata-to-ayodhya-tour-package" style="color:var(--maroon); font-weight:700;">Kolkata to Ayodhya Package</a>
        <a href="chennai-to-ayodhya-tour-package" style="color:var(--maroon); font-weight:700;">Chennai to Ayodhya Package</a>
        <a href="patna-to-ayodhya-tour-package" style="color:var(--maroon); font-weight:700;">Patna to Ayodhya Package</a>
        <a href="blog-varanasi-ayodhya-december-winter-tour-package-guide" style="color:var(--saffron-deep); font-weight:700;">December 2026 Winter Yatra Guide</a>
        <a href="blog-varanasi-ayodhya-new-year-2027-tour-package-guide" style="color:var(--saffron-deep); font-weight:700;">New Year 2027 Ayodhya Guide</a>
      </div>
    </div>
  </div>
</section>
""",
    "ayodhya-tour-package.html": """
<section class="section" style="padding-top:0; padding-bottom:24px;">
  <div class="container" style="max-width:980px;">
    <div style="background:#fffcf7; border:1.5px solid #e5d5bc; border-radius:14px; padding:22px 24px;">
      <h3 style="color:var(--maroon); font-family:var(--font-display); margin-top:0; margin-bottom:10px; font-size:1.25rem;">🧭 Departing From Another City or Combining Circuits?</h3>
      <div style="display:flex; flex-wrap:wrap; gap:10px 18px; font-size:0.92rem;">
        <a href="lucknow-to-ayodhya-same-day-tour-package" style="color:var(--maroon); font-weight:700;">Lucknow to Ayodhya Same Day Cab</a>
        <a href="delhi-to-ayodhya-tour-package" style="color:var(--maroon); font-weight:700;">Delhi to Ayodhya Tour</a>
        <a href="mumbai-to-ayodhya-tour-package" style="color:var(--maroon); font-weight:700;">Mumbai to Ayodhya Tour</a>
        <a href="bengaluru-to-ayodhya-tour-package" style="color:var(--maroon); font-weight:700;">Bengaluru to Ayodhya Tour</a>
        <a href="ahmedabad-to-ayodhya-tour-package" style="color:var(--maroon); font-weight:700;">Ahmedabad to Ayodhya Tour</a>
        <a href="ayodhya-varanasi-tour-package" style="color:var(--maroon); font-weight:700;">Ayodhya + Varanasi 4-Day Tour</a>
        <a href="ayodhya-prayagraj-varanasi-tour-package" style="color:var(--maroon); font-weight:700;">Ayodhya + Prayagraj + Kashi 3-Dham</a>
        <a href="full-ramayana-circuit-tour-package" style="color:var(--maroon); font-weight:700;">8-Day Full Ramayana Circuit</a>
        <a href="blog-ram-mandir-vip-pass-booking-guide" style="color:var(--saffron-deep); font-weight:700;">Ram Mandir VIP Pass Guide</a>
        <a href="blog-varanasi-ayodhya-december-winter-tour-package-guide" style="color:var(--saffron-deep); font-weight:700;">Dec 2026 Winter Yatra Guide</a>
      </div>
    </div>
  </div>
</section>
""",
    "varanasi-guide.html": """
<section class="section" style="padding-top:10px;">
  <div class="container" style="max-width:980px;">
    <div style="background:#fffcf7; border:1.5px solid #e5d5bc; border-radius:14px; padding:22px 24px;">
      <h3 style="color:var(--maroon); font-family:var(--font-display); margin-top:0; margin-bottom:10px; font-size:1.3rem;">🔱 Essential Kashi Booking Services &amp; Winter 2026 Guides</h3>
      <div style="display:flex; flex-wrap:wrap; gap:10px 18px; font-size:0.92rem;">
        <a href="varanasi-tour-package" style="color:var(--maroon); font-weight:700;">Varanasi Tour Package 2026</a>
        <a href="kashi-tour-package" style="color:var(--maroon); font-weight:700;">Kashi Tour Package (3D/2N)</a>
        <a href="varanasi-same-day-tour-package" style="color:var(--maroon); font-weight:700;">1-Day Same Day Kashi Tour</a>
        <a href="kashi-vishwanath-tour-package" style="color:var(--maroon); font-weight:700;">Kashi Vishwanath VIP Tour</a>
        <a href="kashi-vishwanath-sugam-darshan-vip-pass" style="color:var(--maroon); font-weight:700;">VIP Sugam Darshan Pass</a>
        <a href="varanasi-ganga-aarti-boat-booking-cost" style="color:var(--maroon); font-weight:700;">Ganga Aarti Boat Rates</a>
        <a href="varanasi-airport-to-kashi-vishwanath-taxi-fare" style="color:var(--maroon); font-weight:700;">Varanasi Airport Cab Fare</a>
        <a href="hotels-in-varanasi-near-kashi-vishwanath-ghats" style="color:var(--maroon); font-weight:700;">Hotels Near Kashi Vishwanath</a>
        <a href="blog-kashi-vishwanath-corridor-tourist-guide" style="color:var(--saffron-deep); font-weight:700;">Corridor Gates &amp; Map Guide</a>
        <a href="blog-varanasi-ganga-aarti-winter-timings-2026-2027-schedule-guide" style="color:var(--saffron-deep); font-weight:700;">Winter 6 PM Ganga Aarti Schedule</a>
        <a href="blog-varanasi-ayodhya-december-winter-tour-package-guide" style="color:var(--saffron-deep); font-weight:700;">December 2026 Winter Yatra</a>
        <a href="blog-varanasi-ayodhya-new-year-2027-tour-package-guide" style="color:var(--saffron-deep); font-weight:700;">New Year 2027 Kashi Guide</a>
        <a href="blog-prayagraj-magh-mela-2027-makar-sankranti-snan-dates-guide" style="color:var(--saffron-deep); font-weight:700;">Magh Mela 2027 Snan Dates</a>
      </div>
    </div>
  </div>
</section>
""",
    "prayagraj-guide.html": """
<section class="section" style="padding-top:10px;">
  <div class="container" style="max-width:980px;">
    <div style="background:#fffcf7; border:1.5px solid #e5d5bc; border-radius:14px; padding:22px 24px;">
      <h3 style="color:var(--maroon); font-family:var(--font-display); margin-top:0; margin-bottom:10px; font-size:1.3rem;">🌊 Prayagraj Sangam Packages &amp; Magh Mela 2027 Guides</h3>
      <div style="display:flex; flex-wrap:wrap; gap:10px 18px; font-size:0.92rem;">
        <a href="prayagraj-tour-package" style="color:var(--maroon); font-weight:700;">Prayagraj Sangam Tour Package</a>
        <a href="blog-prayagraj-magh-mela-2027-makar-sankranti-snan-dates-guide" style="color:var(--maroon); font-weight:700;">Prayagraj Magh Mela 2027 Snan Dates</a>
        <a href="blog-prayagraj-sangam-tour-guide" style="color:var(--maroon); font-weight:700;">Triveni Sangam Boat &amp; Rituals Guide</a>
        <a href="ayodhya-prayagraj-varanasi-tour-package" style="color:var(--maroon); font-weight:700;">Kashi + Prayagraj + Ayodhya 3-Dham Tour</a>
        <a href="ayodhya-prayagraj-tour-package" style="color:var(--maroon); font-weight:700;">Ayodhya &amp; Prayagraj 3-Day Tour</a>
        <a href="ayodhya-prayagraj-chitrakoot-varanasi-tour-package" style="color:var(--maroon); font-weight:700;">4-City Sacred Circuit Package</a>
        <a href="full-ramayana-circuit-tour-package" style="color:var(--saffron-deep); font-weight:700;">Full 8-Day Ramayana Circuit</a>
      </div>
    </div>
  </div>
</section>
""",
    "mathura-guide.html": """
<section class="section" style="padding-top:10px;">
  <div class="container" style="max-width:980px;">
    <div style="background:#fffcf7; border:1.5px solid #e5d5bc; border-radius:14px; padding:22px 24px;">
      <h3 style="color:var(--maroon); font-family:var(--font-display); margin-top:0; margin-bottom:10px; font-size:1.3rem;">🦚 Braj Bhoomi Packages &amp; Darshan Guides</h3>
      <div style="display:flex; flex-wrap:wrap; gap:10px 18px; font-size:0.92rem;">
        <a href="mathura-tour-package" style="color:var(--maroon); font-weight:700;">Mathura Tour Package 2026</a>
        <a href="vrindavan-tour-package" style="color:var(--maroon); font-weight:700;">Vrindavan Tour Package 2026</a>
        <a href="mathura-vrindavan-tour-package" style="color:var(--maroon); font-weight:700;">Mathura Vrindavan Combined 3D/2N Package</a>
        <a href="vrindavan-guide" style="color:var(--maroon); font-weight:700;">Vrindavan City &amp; Temple Guide</a>
        <a href="blog-mathura-vrindavan-vip-darshan-guide" style="color:var(--saffron-deep); font-weight:700;">Banke Bihari &amp; Prem Mandir VIP Guide</a>
      </div>
    </div>
  </div>
</section>
""",
    "vrindavan-guide.html": """
<section class="section" style="padding-top:10px;">
  <div class="container" style="max-width:980px;">
    <div style="background:#fffcf7; border:1.5px solid #e5d5bc; border-radius:14px; padding:22px 24px;">
      <h3 style="color:var(--maroon); font-family:var(--font-display); margin-top:0; margin-bottom:10px; font-size:1.3rem;">🪷 Vrindavan &amp; Mathura Yatra Packages</h3>
      <div style="display:flex; flex-wrap:wrap; gap:10px 18px; font-size:0.92rem;">
        <a href="vrindavan-tour-package" style="color:var(--maroon); font-weight:700;">Vrindavan Banke Bihari Tour Package</a>
        <a href="mathura-vrindavan-tour-package" style="color:var(--maroon); font-weight:700;">Mathura Vrindavan 3-Day Braj Package</a>
        <a href="mathura-tour-package" style="color:var(--maroon); font-weight:700;">Mathura Janmabhoomi Tour</a>
        <a href="mathura-guide" style="color:var(--maroon); font-weight:700;">Mathura Complete Travel Guide</a>
        <a href="blog-mathura-vrindavan-vip-darshan-guide" style="color:var(--saffron-deep); font-weight:700;">Banke Bihari VIP Slot Guide</a>
      </div>
    </div>
  </div>
</section>
""",
    "prayagraj-tour-package.html": """
<section class="section" style="padding-top:0; padding-bottom:24px;">
  <div class="container" style="max-width:980px;">
    <div style="background:#fffcf7; border:1.5px solid #e5d5bc; border-radius:14px; padding:22px 24px;">
      <h3 style="color:var(--maroon); font-family:var(--font-display); margin-top:0; margin-bottom:10px; font-size:1.25rem;">🌊 Upcoming Prayagraj Magh Mela 2027 &amp; Combined Circuits</h3>
      <div style="display:flex; flex-wrap:wrap; gap:10px 18px; font-size:0.92rem;">
        <a href="blog-prayagraj-magh-mela-2027-makar-sankranti-snan-dates-guide" style="color:var(--maroon); font-weight:700;">Prayagraj Magh Mela 2027 Snan Calendar</a>
        <a href="blog-prayagraj-sangam-tour-guide" style="color:var(--maroon); font-weight:700;">Sangam Boat Rates &amp; Snan Rituals</a>
        <a href="ayodhya-prayagraj-varanasi-tour-package" style="color:var(--maroon); font-weight:700;">Kashi + Prayagraj + Ayodhya 3-Dham Tour</a>
        <a href="ayodhya-prayagraj-tour-package" style="color:var(--maroon); font-weight:700;">Ayodhya &amp; Prayagraj 3-Day Tour</a>
        <a href="full-ramayana-circuit-tour-package" style="color:var(--saffron-deep); font-weight:700;">8-Day Full Ramayana Circuit</a>
      </div>
    </div>
  </div>
</section>
""",
    "mathura-tour-package.html": """
<section class="section" style="padding-top:0; padding-bottom:24px;">
  <div class="container" style="max-width:980px;">
    <div style="background:#fffcf7; border:1.5px solid #e5d5bc; border-radius:14px; padding:22px 24px;">
      <h3 style="color:var(--maroon); font-family:var(--font-display); margin-top:0; margin-bottom:10px; font-size:1.25rem;">🦚 Related Braj Bhoomi Tours &amp; Darshan Guides</h3>
      <div style="display:flex; flex-wrap:wrap; gap:10px 18px; font-size:0.92rem;">
        <a href="mathura-vrindavan-tour-package" style="color:var(--maroon); font-weight:700;">Mathura Vrindavan Combined 3D/2N Package</a>
        <a href="vrindavan-tour-package" style="color:var(--maroon); font-weight:700;">Vrindavan Tour Package</a>
        <a href="vrindavan-guide" style="color:var(--maroon); font-weight:700;">Vrindavan City Guide</a>
        <a href="blog-mathura-vrindavan-vip-darshan-guide" style="color:var(--saffron-deep); font-weight:700;">Banke Bihari &amp; Prem Mandir VIP Guide</a>
      </div>
    </div>
  </div>
</section>
""",
    "vrindavan-tour-package.html": """
<section class="section" style="padding-top:0; padding-bottom:24px;">
  <div class="container" style="max-width:980px;">
    <div style="background:#fffcf7; border:1.5px solid #e5d5bc; border-radius:14px; padding:22px 24px;">
      <h3 style="color:var(--maroon); font-family:var(--font-display); margin-top:0; margin-bottom:10px; font-size:1.25rem;">🪷 Combine Vrindavan With Mathura &amp; Sacred UP</h3>
      <div style="display:flex; flex-wrap:wrap; gap:10px 18px; font-size:0.92rem;">
        <a href="mathura-vrindavan-tour-package" style="color:var(--maroon); font-weight:700;">Mathura Vrindavan 3-Day Braj Package</a>
        <a href="mathura-tour-package" style="color:var(--maroon); font-weight:700;">Mathura Krishna Janmabhoomi Package</a>
        <a href="mathura-guide" style="color:var(--maroon); font-weight:700;">Mathura City Guide</a>
        <a href="blog-mathura-vrindavan-vip-darshan-guide" style="color:var(--saffron-deep); font-weight:700;">Banke Bihari VIP Slot Guide</a>
      </div>
    </div>
  </div>
</section>
""",
    "varanasi-tour-package.html": """
<section class="section" style="padding-top:0; padding-bottom:24px;">
  <div class="container" style="max-width:980px;">
    <div style="background:#fffcf7; border:1.5px solid #e5d5bc; border-radius:14px; padding:22px 24px;">
      <h3 style="color:var(--maroon); font-family:var(--font-display); margin-top:0; margin-bottom:10px; font-size:1.25rem;">🔱 Winter 2026 Kashi Guides &amp; Connected Yatra Circuits</h3>
      <div style="display:flex; flex-wrap:wrap; gap:10px 18px; font-size:0.92rem;">
        <a href="blog-varanasi-ayodhya-december-winter-tour-package-guide" style="color:var(--maroon); font-weight:700;">December 2026 Winter Yatra Guide</a>
        <a href="blog-varanasi-ayodhya-new-year-2027-tour-package-guide" style="color:var(--maroon); font-weight:700;">New Year 2027 Kashi &amp; Ayodhya Yatra</a>
        <a href="blog-prayagraj-magh-mela-2027-makar-sankranti-snan-dates-guide" style="color:var(--maroon); font-weight:700;">Magh Mela 2027 Snan Dates</a>
        <a href="blog-kashi-vishwanath-corridor-tourist-guide" style="color:var(--maroon); font-weight:700;">Kashi Corridor Gates &amp; Map</a>
        <a href="blog-varanasi-ganga-aarti-winter-timings-2026-2027-schedule-guide" style="color:var(--maroon); font-weight:700;">6:00 PM Winter Ganga Aarti Timings</a>
        <a href="full-ramayana-circuit-tour-package" style="color:var(--saffron-deep); font-weight:700;">Full 8-Day Ramayana Circuit</a>
      </div>
    </div>
  </div>
</section>
""",
}

def inject_cross_links():
    for fn, block in CROSS_LINKS.items():
        fp = os.path.join(BASE_DIR, fn)
        with open(fp, "r", encoding="utf-8") as f:
            c = f.read()
        if "Book City-Wise" in c or "Upcoming Prayagraj Magh Mela" in c or "Winter 2026 Kashi Guides" in c or "Essential Kashi Booking" in c or "Related Braj Bhoomi" in c or "Combine Vrindavan With" in c or "Departing From Another City" in c or "Prayagraj Sangam Packages" in c or "Braj Bhoomi Packages" in c or "Vrindavan &amp; Mathura Yatra Packages" in c:
            continue
        marker = "<!-- Search Index Cloud"
        if marker in c:
            c = c.replace(marker, block + "\n" + marker, 1)
        elif "<footer" in c:
            c = c.replace("<footer", block + "\n<footer", 1)
        with open(fp, "w", encoding="utf-8") as f:
            f.write(c)
        print(f"✅ Injected contextual internal links into {fn}")

# 5. Update blog.html with new Dec 2026 Winter Yatra Guide card
def update_blog_hub():
    bp = os.path.join(BASE_DIR, "blog.html")
    with open(bp, "r", encoding="utf-8") as f:
        b = f.read()
    if NEW_BLOG_SLUG not in b:
        card = """      <!-- DECEMBER 2026 WINTER & CHRISTMAS KASHI AYODHYA GUIDE -->
      <article class="card blog-card reveal" style="border: 2.5px solid #d97706; background: #fffcf7;">
        <a href="blog-varanasi-ayodhya-december-winter-tour-package-guide" class="bc-img"><img width="600" height="400" src="assets/destinations/ganga-aarti.webp" alt="December 2026 Kashi &amp; Ayodhya Winter Tour Package Guide" loading="lazy" decoding="async"></a>
        <div class="bc-body">
          <span class="bc-meta" style="color:#b45309; font-weight:800;">❄️ DEC 2026 WINTER · Christmas &amp; Fog Guide · 5 min read</span>
          <h3><a href="blog-varanasi-ayodhya-december-winter-tour-package-guide">December 2026 Kashi &amp; Ayodhya Winter Tour Guide</a></h3>
          <p>6:00 PM winter Ganga Aarti timings, Christmas holiday VIP passes, fog-safe highway travel hours &amp; heated hotel rates.</p>
          <a class="link-arrow bc-foot" href="blog-varanasi-ayodhya-december-winter-tour-package-guide" style="color:#b45309; font-weight:700;">Read Winter Guide <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M5 12h14M13 6l6 6-6 6"/></svg></a>
        </div>
      </article>
"""
        b = b.replace('<div class="blog-grid">\n', '<div class="blog-grid">\n' + card, 1)
        with open(bp, "w", encoding="utf-8") as f:
            f.write(b)
        print(f"✅ Added {NEW_BLOG_SLUG} card to top of blog.html")

# 6. Pretty-print sitemap.xml & update rss.xml, llms.txt & dateModified
def update_freshness_feeds():
    # Sitemap: cleanly regenerate pretty XML from existing URLs + NEW_BLOG_URL
    sm_path = os.path.join(BASE_DIR, "sitemap.xml")
    tree = ET.parse(sm_path)
    root = tree.getroot()
    ns = {'sm': 'http://www.sitemaps.org/schemas/sitemap/0.9'}

    urls = []
    seen = set()
    for url_el in root.findall('sm:url', ns):
        loc = url_el.find('sm:loc', ns)
        cf = url_el.find('sm:changefreq', ns)
        prio = url_el.find('sm:priority', ns)
        if loc is not None and loc.text:
            u = loc.text.strip()
            if u.endswith("blog-varanasi-local-sightseeing-tour-package"):
                continue
            if u not in seen:
                seen.add(u)
                urls.append((u, cf.text.strip() if cf is not None and cf.text else "weekly", prio.text.strip() if prio is not None and prio.text else "0.8"))

    if NEW_BLOG_URL not in seen:
        urls.append((NEW_BLOG_URL, "daily", "0.9"))
        seen.add(NEW_BLOG_URL)

    lines = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for u, cf, prio in sorted(urls, key=lambda x: (0 if x[0] == "https://www.kashidharshan.com/" else 1, x[0])):
        lines.append("  <url>")
        lines.append(f"    <loc>{u}</loc>")
        lines.append(f"    <lastmod>{TODAY_DATE}</lastmod>")
        lines.append(f"    <changefreq>{cf}</changefreq>")
        lines.append(f"    <priority>{prio}</priority>")
        lines.append("  </url>")
    lines.append("</urlset>\n")

    with open(sm_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    print(f"✅ Cleanly formatted sitemap.xml with {len(urls)} URLs at lastmod {TODAY_DATE}")

    # RSS
    rss_path = os.path.join(BASE_DIR, "rss.xml")
    with open(rss_path, "r", encoding="utf-8") as f:
        rss = f.read()
    rss = re.sub(r'<lastBuildDate>.*?</lastBuildDate>', f'<lastBuildDate>{TODAY_RSS_DATE}</lastBuildDate>', rss)
    if NEW_BLOG_URL not in rss:
        item = f"""    <item>
      <title>December 2026 Kashi &amp; Ayodhya Winter Tour Package: Christmas Holiday, Fog &amp; VIP Darshan Guide</title>
      <link>{NEW_BLOG_URL}</link>
      <guid>{NEW_BLOG_URL}</guid>
      <description>Complete December 2026 winter pilgrimage guide for Varanasi &amp; Ayodhya: 6:00 PM winter Ganga Aarti timings, Christmas VIP slots &amp; heated hotel packages.</description>
      <pubDate>{TODAY_RSS_DATE}</pubDate>
    </item>"""
        rss = re.sub(r'(<atom:link[^>]+/>)', r'\1\n' + item, rss, count=1)
    with open(rss_path, "w", encoding="utf-8") as f:
        f.write(rss)
    print(f"✅ Updated rss.xml to {TODAY_RSS_DATE}")

    # llms.txt
    llms_path = os.path.join(BASE_DIR, "llms.txt")
    with open(llms_path, "r", encoding="utf-8") as f:
        llms = f.read()
    entry = f"- [December 2026 Winter Kashi & Ayodhya Tour Guide]({NEW_BLOG_URL}): Complete December 2026 winter & Christmas weekend pilgrimage guide covering 6:00 PM winter Ganga Aarti timings, Kashi Vishwanath VIP Sugam Darshan passes, fog-safe highway travel hours, and heated ghat hotels.\n"
    if NEW_BLOG_URL not in llms:
        target = "## Logistical Travel Guides, Aarti Timings & Festival Insights\n\n"
        llms = llms.replace(target, target + entry, 1)
        with open(llms_path, "w", encoding="utf-8") as f:
            f.write(llms)
        print("✅ Updated llms.txt with December 2026 Winter Tour Guide")

    # dateModified across all HTML files
    dm_cnt = 0
    for fp in sorted(glob.glob(os.path.join(BASE_DIR, "*.html"))):
        if os.path.basename(fp).startswith("google"):
            continue
        with open(fp, "r", encoding="utf-8", errors="ignore") as f:
            cnt = f.read()
        if '"dateModified"' in cnt:
            new_cnt = re.sub(r'"dateModified":\s*"[^"]*"', f'"dateModified": "{TODAY_DATETIME}"', cnt)
            if new_cnt != cnt:
                with open(fp, "w", encoding="utf-8") as f:
                    f.write(new_cnt)
                dm_cnt += 1
    print(f"✅ Updated schema dateModified to {TODAY_DATETIME} on {dm_cnt} HTML pages")

def main():
    print(f"🚀 Running Dec 05, 2026 SEO Authority & Schema Boost...")
    fix_broken_images()
    fix_missing_breadcrumbs_schema()
    clean_index_html()
    inject_cross_links()
    update_blog_hub()
    update_freshness_feeds()
    print("✨ All Dec 05, 2026 SEO upgrades complete!")

if __name__ == "__main__":
    main()
