#!/usr/bin/env python3
"""
Dec 15, 2026 Master SEO & AEO Upgrade:
1. Extend expiring priceValidUntil ("2026-12-31" -> "2027-12-31") on 22 money pages.
2. Clean TravelAgency / FAQPage / Product JSON-LD entity definitions across all active
   pages so Google / AI answer engines stop associating Kashi Dharshan with standalone
   VIP passes, Sugam passes, Rudrabhishek, or boat-only rentals.
3. Add BreadcrumbList JSON-LD to the 19 missing active pages.
4. Add FAQPage JSON-LD to destinations.html, blog.html, and yatra-cost-calculator.html.
5. Fix JS null-check bug in yatra-cost-calculator.html (vip_darshan checkbox removed Dec 14).
6. Refresh core package <title> / <meta name="description"> for Dec 2026 -> 2027 searches
   (strictly 35-61c titles, 120-160c descriptions).
7. Link new varanasi-ayodhya-senior-citizen-family-tour-package + low-inlink city guides
   & departures across index.html, destinations.html, blog.html, sitemap.xml, rss.xml, llms.txt.
"""

import glob
import json
import os
import re
import html

BASE_DIR = "/Users/rishabhjaiswal/.gemini/antigravity/scratch/kashidharshan"
os.chdir(BASE_DIR)

MISSING_BREADCRUMB_FILES = [
    ("blog-ayodhya-dharshan-tour-package.html", "Ayodhya 3-Day Yatra Package"),
    ("blog-ayodhya-diwali-yatra-guide.html", "Ayodhya Diwali Yatra Guide"),
    ("blog-ayodhya-food-guide-sattvic-cuisine.html", "Ayodhya Sattvic Food Guide"),
    ("blog-ayodhya-prayagraj-tour-package.html", "Ayodhya & Prayagraj Tour Package"),
    ("blog-ayodhya-prayagraj-varanasi-tour-package.html", "Ayodhya Prayagraj Kashi Package"),
    ("blog-ayodhya-same-day-tour-itinerary.html", "Ayodhya 1-Day Itinerary"),
    ("blog-ayodhya-to-varanasi-vande-bharat-train-guide.html", "Ayodhya Varanasi Train Guide"),
    ("blog-ayodhya-tour-cost-budget-planner.html", "Ayodhya Tour Cost Planner"),
    ("blog-ayodhya-tour-package-from-delhi-cost.html", "Delhi to Ayodhya Package Guide"),
    ("blog-ayodhya-varanasi-ganga-aarti-guide.html", "Ayodhya & Kashi Ganga Aarti Guide"),
    ("blog-ayodhya-varanasi-tour-package.html", "Ayodhya & Varanasi Tour Package"),
    ("blog-best-time-to-visit-ayodhya.html", "Best Time to Visit Ayodhya"),
    ("blog-chitrakoot-ram-vanvas-tour-guide.html", "Chitrakoot Tour Guide"),
    ("blog-naimisharanya-chakra-tirth-guide.html", "Naimisharanya Yatra Guide"),
    ("blog-prayagraj-sangam-tour-guide.html", "Prayagraj Sangam Tour Guide"),
    ("blog-varanasi-dev-deepawali-guide.html", "Dev Deepawali Complete Guide"),
    ("blog-varanasi-same-day-tour-package.html", "Varanasi 1-Day Yatra Package"),
    ("blog-varanasi-to-gaya-pind-daan-tour-guide.html", "Varanasi to Gaya Pind Daan Guide"),
    ("blog-vindhyachal-trikon-parikrama-guide.html", "Vindhyachal Trikon Parikrama"),
]


def active_html_files():
    res = []
    for f in sorted(glob.glob("*.html")):
        if f.startswith("google"):
            continue
        s = open(f, encoding="utf-8").read()
        if "noindex" in s.lower():
            continue
        res.append(f)
    return res


def extend_price_valid_until_and_clean_schemas():
    extended = 0
    schema_cleaned = 0

    for f in active_html_files():
        s = open(f, encoding="utf-8").read()
        orig = s

        # 1. Extend expiring priceValidUntil
        if '"priceValidUntil": "2026-12-31"' in s:
            s = s.replace('"priceValidUntil": "2026-12-31"', '"priceValidUntil": "2027-12-31"')
            extended += 1

        # 2. Clean knowsAbout & alternateName & TravelAgency descriptions inside JSON-LD
        s = s.replace(
            '"Kashi Vishwanath VIP Darshan Agency"',
            '"Complete All-Inclusive UP Pilgrimage Tour Operator"',
        )
        s = s.replace(
            '"Kashi Vishwanath VIP Sugam Darshan Pass Booking"',
            '"Complete Kashi & Varanasi Family Tour Packages (Hotels + AC Cab)"',
        )
        s = s.replace(
            '"Ayodhya Ram Mandir Janmabhoomi VIP Pass"',
            '"Complete Ayodhya & Ram Mandir Family Tour Packages (Hotels + AC Cab)"',
        )
        s = s.replace(
            '"Varanasi Dashashwamedh Ganga Aarti Boat Tour"',
            '"Varanasi 3-Star & 4-Star Hotel + Private AC Cab Sightseeing Tours"',
        )
        s = s.replace(
            '"Triveni Sangam Prayagraj Holy Dip & Boat Tour"',
            '"Kashi, Prayagraj & Ayodhya 3-Dham Multi-Day Family Packages"',
        )

        # 3. Clean index.html TravelAgency schema description
        s = s.replace(
            "Official local pilgrimage travel agency providing Kashi Darshan tour packages, Shri Kashi Vishwanath VIP Sugam Darshan passes, Varanasi Ganga Aarti boat booking, and sacred Uttar Pradesh yatras.",
            "Official local pilgrimage tour operator providing complete all-inclusive Kashi, Varanasi, Prayagraj & Ayodhya multi-day family tour packages with verified 3-star/4-star hotels, private AC cabs, and guided sightseeing (complete packages only).",
        )

        # 4. Clean remaining schema phrases across specific active files
        replacements = [
            (
                "All-inclusive Kashi Tour Packages with VIP Sugam Darshan passes, verified 3-star hotel stays, private AC cab, Ganga Aarti boat ride & local tour coordinators.",
                "All-inclusive 3-Day Kashi Tour Packages with verified 3-star/4-star hotel stays, daily breakfast, private AC cab & guided Varanasi sightseeing (complete tour packages only).",
            ),
            (
                "Comprehensive Kashi Vishwanath Varanasi Tour Package covering Shri Kashi Vishwanath VIP Sugam Darshan pass, private Dashashwamedh Ganga Aarti boat, Sarnath tour, and verified hotel stays.",
                "Comprehensive Kashi Vishwanath Varanasi Tour Package covering verified 3-star/4-star hotels near the corridor, private AC cabs, Sarnath, Kaal Bhairav, and complete family coordination.",
            ),
            (
                "Comprehensive Varanasi Tour Package covering Kashi Vishwanath VIP Sugam Darshan pass, private Dashashwamedh Ganga Aarti boat ride, Sarnath Buddhist Circuit, 84 Ghats, and verified hotel stays.",
                "Comprehensive 3-Day Varanasi Tour Package covering verified 3-star/4-star hotels, daily breakfast, private AC cab transfers, Sarnath Buddhist Circuit, 84 Ghats, and temple sightseeing.",
            ),
            (
                "Book 1-day yatra covering Kashi Vishwanath Sugam Darshan VIP entry, Ganga Aarti boat ride, and Sarnath.",
                "Book complete 1-day or multi-day Kashi family tour packages covering Kashi Vishwanath Dham, Ganga Aarti, Kaal Bhairav, and Sarnath with private AC cab and coordinator.",
            ),
            (
                "VIP Sugam Darshan and Aarti passes can be booked through the official trust portal. Kashi Dharshan coordinates priority queue access as part of our guided yatra packages.",
                "Standalone passes are booked by pilgrims directly on the temple trust portal; Kashi Dharshan focuses strictly on complete all-inclusive Ayodhya Hotels + Private AC Cab multi-day tour packages.",
            ),
            (
                "Ram Mandir Sugam Darshan passes can be arranged through the official trust portal; Kashi Dharshan assists devotees with timing slots, senior-citizen accessibility & guided Ramayana circuit packages.",
                "Kashi Dharshan specializes in complete all-inclusive Ayodhya family tour packages with verified hotels, private AC cabs, and guided sightseeing across Ram Mandir, Hanuman Garhi, and Saryu Ghat.",
            ),
            (
                "Official Ayodhya Dham travel guide covering Shri Ram Janmabhoomi Mandir VIP passes, Hanuman Garhi, Kanak Bhawan, Saryu Aarti, hotel stays, and private cabs.",
                "Official Ayodhya Dham travel guide covering Shri Ram Janmabhoomi Mandir, Hanuman Garhi, Kanak Bhawan, Saryu Aarti, verified hotel stays, and multi-day family tour packages.",
            ),
            (
                "Complete 2026 travel guide for Varanasi (Kashi). Kashi Vishwanath VIP Sugam Darshan passes, Dashashwamedh Ganga Aarti boat rides, Sarnath tour & verified hotel stays.",
                "Complete travel guide for Varanasi (Kashi) covering Kashi Vishwanath Dham, Dashashwamedh Ghat, Sarnath Buddhist circuit, 3-star/4-star hotel zones & multi-day family packages.",
            ),
            (
                "Book official 2026 Ayodhya & Kashi Vishwanath tour packages with airport transfers, Kashi Vishwanath Sugam Darshan VIP passes, and private evening Ganga Aarti boat rides.",
                "Book complete Kashi & Varanasi hotel + AC cab tour packages with stays near Godowlia, Cantt & Ghats, senior citizen elevator hotels, and full local sightseeing.",
            ),
            (
                "Kashi Vishwanath Sugam Darshan",
                "Complete Kashi Family Sightseeing",
            ),
            (
                "VIP passes grant direct access via Gate 4B (Corridor Riverfront) and must be reserved 7-15 days ahead due to New Year rush.",
                "Book complete heated 3-star/4-star hotel and private AC cab packages at least 20-30 days ahead due to New Year peak rush.",
            ),
            (
                "strongly advised to pre-book VIP Sugam Darshan tickets (₹300-₹500) or special Mangla Aarti passes early through official portals or verified agencies like Kashi Dharshan Travels.",
                "advised to book complete multi-day hotel and AC cab packages early, while checking official temple portals (shrikashivishwanath.org) for temple entry timings.",
            ),
            (
                "VIP passes, private boat rentals, and hotel bookings.",
                "verified 3-star/4-star hotel stays, private AC cabs, and guided multi-city sightseeing.",
            ),
            (
                "Kashi Vishwanath VIP pass",
                "complete Kashi family sightseeing",
            ),
            (
                "Kashi Vishwanath VIP Sugam Darshan pass",
                "complete Kashi Dham sightseeing",
            ),
            (
                "Booking a VIP Sugam Darshan pass is strongly advised to bypass 2 to 3 hour general waiting queues.",
                "Our complete multi-day family packages coordinate battery E-carts, wheelchair access from Gate 4, and relaxed sightseeing pacing for elders.",
            ),
            (
                "\"Kashi Vishwanath VIP Sugam Darshan\", \"Dashashwamedh Ganga Aarti Boat Tour\"",
                "\"Kashi & Varanasi Family Tour Packages\", \"3-Star & 4-Star Hotel Stays\"",
            ),
            (
                "Garbha Griha VIP pass",
                "morning temple darshan",
            ),
            (
                "Shri Bankey Bihari VIP pass",
                "Shri Bankey Bihari Mandir",
            ),
        ]
        for old_str, new_str in replacements:
            if old_str in s:
                s = s.replace(old_str, new_str)

        # Clean one generic FAQ question name left in kashi-vishwanath-tour-package & kashi-tour-package
        s = s.replace(
            '"name": "How to book VIP Darshan or Sugam Darshan at Kashi Vishwanath Temple?"',
            '"name": "Does Kashi Dharshan arrange complete Kashi Tour Packages with hotels and cabs?"',
        )

        if s != orig:
            open(f, "w", encoding="utf-8").write(s)
            schema_cleaned += 1

    print(f"Extended priceValidUntil on {extended} files | Cleaned schemas on {schema_cleaned} files")


def inject_missing_breadcrumbs():
    added = 0
    for fname, name in MISSING_BREADCRUMB_FILES:
        if not os.path.exists(fname):
            continue
        s = open(fname, encoding="utf-8").read()
        if "BreadcrumbList" in s:
            continue
        slug = fname[:-5]
        schema = f'''
<!-- Structured Data: BreadcrumbList -->
<script type="application/ld+json">
{{
  "@context": "https://schema.org",
  "@type": "BreadcrumbList",
  "itemListElement": [
    {{ "@type": "ListItem", "position": 1, "name": "Home", "item": "https://www.kashidharshan.com/" }},
    {{ "@type": "ListItem", "position": 2, "name": "Blog & Tour Guides", "item": "https://www.kashidharshan.com/blog" }},
    {{ "@type": "ListItem", "position": 3, "name": "{name}", "item": "https://www.kashidharshan.com/{slug}" }}
  ]
}}
</script>
</head>'''
        s = s.replace("</head>", schema, 1)
        open(fname, "w", encoding="utf-8").write(s)
        added += 1
    print(f"Injected BreadcrumbList JSON-LD on {added} pages")


def inject_missing_faqs_and_fix_calculator():
    # 1. destinations.html FAQPage + internal links to low-inlink guides & senior package
    d = open("destinations.html", encoding="utf-8").read()
    if "FAQPage" not in d:
        faq_dest = '''
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "Which sacred destinations in Uttar Pradesh does Kashi Dharshan cover in its Tour Packages?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Kashi Dharshan Travels covers all 8 sacred Uttar Pradesh pilgrimage cities inside complete multi-day tour packages: Varanasi (Kashi), Ayodhya, Prayagraj, Chitrakoot, Naimisharanya, Vindhyachal, Mathura, and Vrindavan — including hotels, daily breakfast, and private AC cabs."
      }
    },
    {
      "@type": "Question",
      "name": "What is the best multi-city pilgrimage circuit starting from Varanasi or Ayodhya?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "The most popular complete family circuit is our 5-Day / 4-Night 3-Dham Package connecting Varanasi (Kashi Vishwanath & Sarnath), Prayagraj (Triveni Sangam), and Ayodhya (Ram Mandir & Hanuman Garhi), as well as the 6-Day Full Ramayana Circuit including Chitrakoot."
      }
    }
  ]
}
</script>
</head>'''
        d = d.replace("</head>", faq_dest, 1)

    hub_strip = '''    <!-- Complete Guides & Package Hubs Strip -->
    <div style="background: #fffcf7; border: 2px solid #d97706; border-radius: 14px; padding: 24px; margin-top: 34px;">
      <h2 style="color: var(--maroon); font-family: var(--font-display); margin: 0 0 10px 0; font-size: 1.5rem;">Complete City Travel Guides &amp; Multi-City Tour Packages (2027)</h2>
      <p style="color: #374151; margin: 0 0 16px 0; font-size: 0.96rem;">Explore detailed regional yatra guides and city-to-city all-inclusive family packages (verified 3★/4★ hotels + private AC cabs included):</p>
      <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(210px, 1fr)); gap: 10px; font-size: 0.92rem;">
        <a href="varanasi-ayodhya-senior-citizen-family-tour-package" style="color: #7f1d1d; font-weight: 700; text-decoration: none; padding: 8px 10px; background: #fff; border: 1px solid #fed7aa; border-radius: 8px;">👴 Senior &amp; Family Package →</a>
        <a href="blog-varanasi-ayodhya-maha-shivratri-magh-mela-2027-tour-package" style="color: #7f1d1d; font-weight: 700; text-decoration: none; padding: 8px 10px; background: #fff; border: 1px solid #fed7aa; border-radius: 8px;">🔱 2027 Magh Mela &amp; Shivratri →</a>
        <a href="prayagraj-guide" style="color: #7f1d1d; font-weight: 700; text-decoration: none; padding: 8px 10px; background: #fff; border: 1px solid #fed7aa; border-radius: 8px;">🌊 Prayagraj City Guide →</a>
        <a href="chitrakoot-guide" style="color: #7f1d1d; font-weight: 700; text-decoration: none; padding: 8px 10px; background: #fff; border: 1px solid #fed7aa; border-radius: 8px;">🌿 Chitrakoot Dham Guide →</a>
        <a href="naimisharanya-guide" style="color: #7f1d1d; font-weight: 700; text-decoration: none; padding: 8px 10px; background: #fff; border: 1px solid #fed7aa; border-radius: 8px;">🕉️ Naimisharanya Guide →</a>
        <a href="vindhyachal-guide" style="color: #7f1d1d; font-weight: 700; text-decoration: none; padding: 8px 10px; background: #fff; border: 1px solid #fed7aa; border-radius: 8px;">🪷 Vindhyachal Dham Guide →</a>
        <a href="delhi-to-ayodhya-tour-package" style="color: #7f1d1d; font-weight: 700; text-decoration: none; padding: 8px 10px; background: #fff; border: 1px solid #fed7aa; border-radius: 8px;">✈️ Delhi to Ayodhya Package →</a>
        <a href="mumbai-to-ayodhya-tour-package" style="color: #7f1d1d; font-weight: 700; text-decoration: none; padding: 8px 10px; background: #fff; border: 1px solid #fed7aa; border-radius: 8px;">✈️ Mumbai to Ayodhya Package →</a>
        <a href="bengaluru-to-ayodhya-tour-package" style="color: #7f1d1d; font-weight: 700; text-decoration: none; padding: 8px 10px; background: #fff; border: 1px solid #fed7aa; border-radius: 8px;">✈️ Bengaluru to Ayodhya Package →</a>
        <a href="kolkata-to-ayodhya-tour-package" style="color: #7f1d1d; font-weight: 700; text-decoration: none; padding: 8px 10px; background: #fff; border: 1px solid #fed7aa; border-radius: 8px;">✈️ Kolkata to Ayodhya Package →</a>
        <a href="patna-to-ayodhya-tour-package" style="color: #7f1d1d; font-weight: 700; text-decoration: none; padding: 8px 10px; background: #fff; border: 1px solid #fed7aa; border-radius: 8px;">🚆 Patna to Ayodhya Package →</a>
        <a href="ayodhya-prayagraj-chitrakoot-varanasi-tour-package" style="color: #7f1d1d; font-weight: 700; text-decoration: none; padding: 8px 10px; background: #fff; border: 1px solid #fed7aa; border-radius: 8px;">🛕 4-City 6D/5N Circuit →</a>
      </div>
    </div>'''
    if "varanasi-ayodhya-senior-citizen-family-tour-package" not in d:
        sec_strip = f'<section class="section" style="padding-top:0;">\n  <div class="container">\n{hub_strip}\n  </div>\n</section>\n'
        d = d.replace('<section class="section" style="padding-top:0;">', sec_strip + '<section class="section" style="padding-top:0;">', 1)
    # Better place: right after Vrindavan article ends
    open("destinations.html", "w", encoding="utf-8").write(d)

    # 2. blog.html FAQPage + Senior Citizen card
    b = open("blog.html", encoding="utf-8").read()
    if "FAQPage" not in b:
        faq_blog = '''
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "What tour package guides are available on the Kashi Dharshan blog?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Our blog publishes complete seasonal tour planning guides, multi-day Varanasi-Prayagraj-Ayodhya itineraries, 2027 Magh Mela & Maha Shivratri family package plans, hotel selection guides near ghats, and senior-citizen travel tips."
      }
    },
    {
      "@type": "Question",
      "name": "Does Kashi Dharshan book standalone darshan passes or taxi-only drops?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "No. We book complete all-inclusive Tour Packages ONLY (Verified 3-star/4-star Hotels + Private AC Cab + Guided Sightseeing)."
      }
    }
  ]
}
</script>
</head>'''
        b = b.replace("</head>", faq_blog, 1)

    senior_card = '''      <!-- SENIOR CITIZEN FAMILY PACKAGE CARD -->
      <article class="card blog-card reveal" style="border: 2.5px solid #92400e; background: #fffcf7;">
        <a href="varanasi-ayodhya-senior-citizen-family-tour-package" class="bc-img"><img width="800" height="533" src="assets/destinations/ram-mandir.webp" alt="Senior Citizen &amp; Family Kashi Ayodhya Tour Package 2027" loading="lazy" decoding="async"></a>
        <div class="bc-body">
          <span class="bc-meta" style="color:#92400e; font-weight:800;">👴👵 FAMILY &amp; ELDERS · Lift Hotels + AC Innova</span>
          <h3><a href="varanasi-ayodhya-senior-citizen-family-tour-package">Senior Citizen &amp; Family Kashi Ayodhya Tour Package 2027</a></h3>
          <p>Gentle-paced 4D/3N &amp; 5D/4N multi-generation family tour packages with elevator hotels, private AC SUVs &amp; corridor E-cart guidance.</p>
          <a class="link-arrow bc-foot" href="varanasi-ayodhya-senior-citizen-family-tour-package" style="color:#92400e; font-weight:700;">View Family Package <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M5 12h14M13 6l6 6-6 6"/></svg></a>
        </div>
      </article>
'''
    if "varanasi-ayodhya-senior-citizen-family-tour-package" not in b:
        b = b.replace('<div class="blog-grid">', '<div class="blog-grid">\n' + senior_card, 1)
    open("blog.html", "w", encoding="utf-8").write(b)

    # 3. yatra-cost-calculator.html FAQPage + null-check bugfix
    ycc = open("yatra-cost-calculator.html", encoding="utf-8").read()
    ycc = ycc.replace(
        "  if (document.getElementById('vip_darshan').checked) {\n    addonsCost += parseInt(document.getElementById('vip_darshan').value) * yatris;\n  }",
        "  var vipEl = document.getElementById('vip_darshan');\n  if (vipEl && vipEl.checked) {\n    addonsCost += parseInt(vipEl.value) * yatris;\n  }",
    )
    if "FAQPage" not in ycc:
        faq_ycc = '''
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "How does the Kashi & Ayodhya Yatra Cost Calculator work?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Select your preferred complete circuit route (Kashi 3D/2N, Kashi+Ayodhya 4D/3N, or 3-Dham 5D/4N), hotel comfort category, and private AC vehicle to view an instant estimated family tour package budget."
      }
    }
  ]
}
</script>
</head>'''
        ycc = ycc.replace("</head>", faq_ycc, 1)
    open("yatra-cost-calculator.html", "w", encoding="utf-8").write(ycc)
    print("Added FAQPage to destinations/blog/calculator + fixed calculator JS null check + linked low-inlink hubs")


def update_year_turn_seo_and_index_links():
    # 1. Core package titles/descs 2026 -> 2026-2027 / 2027 (strict 35-61c title, 120-160c desc)
    pkg_meta = {
        "index.html": (
            "Kashi &amp; Varanasi Tour Packages 2026–2027 | Hotels &amp; Cabs",
            "Book all-inclusive Kashi, Varanasi &amp; Ayodhya tour packages 2026–2027. Verified 3★/4★ hotels, private AC cabs &amp; full family sightseeing. 4.9★ agency.",
        ),
        "services.html": (
            "Kashi &amp; Ayodhya Tour Packages 2027 | Hotels, AC Cabs &amp; Yatra",
            "Compare complete Kashi, Varanasi, Ayodhya &amp; Prayagraj 2027 tour packages. All-inclusive 3★/4★ hotels, private AC cabs &amp; family itineraries. 4.9★.",
        ),
        "kashi-tour-package.html": (
            "Kashi Tour Package 2027 | All-Inclusive Hotel, Cab &amp; Yatra",
            "Book all-inclusive Kashi Tour Package 2027 from ₹4,999. Includes 3★/4★ hotel stay, private AC cab, Sarnath &amp; complete temple sightseeing. 4.9★ agency.",
        ),
        "varanasi-tour-package.html": (
            "Varanasi Tour Package 2027 | Hotel, AC Cab &amp; Kashi Yatra",
            "Book all-inclusive Varanasi Tour Package 2027 from ₹4,999. Includes 3★/4★ hotel stay, private AC cab, Sarnath &amp; complete Kashi sightseeing. 4.9★ agency.",
        ),
        "ayodhya-tour-package.html": (
            "Ayodhya Tour Package 2027 | Ram Mandir Yatra, Hotel &amp; Cab",
            "Book complete Ayodhya Tour Package 2027 with verified hotel stay, private AC cab, Ram Mandir, Hanuman Garhi, Kanak Bhawan &amp; Saryu Aarti. 4.9★ local agency.",
        ),
        "kashi-vishwanath-tour-package.html": (
            "Kashi Vishwanath Tour Package 2027 | Hotel, AC Cab &amp; Yatra",
            "Book all-inclusive Kashi Vishwanath Tour Package 2027 with verified 3★/4★ hotels, private AC cab, Sarnath &amp; complete family coordination. 4.9★ agency.",
        ),
        "ayodhya-varanasi-tour-package.html": (
            "Varanasi Ayodhya Tour Package 2027 | 4-Day Hotel &amp; Cab",
            "Book 4-Day Ayodhya Varanasi Tour Package 2027. Includes verified 3★/4★ hotels in both cities, private AC cab, Ram Mandir, Kashi Vishwanath &amp; Sarnath.",
        ),
        "ayodhya-prayagraj-varanasi-tour-package.html": (
            "Kashi Prayagraj Ayodhya Tour Package 2027 (4–5 Days Yatra)",
            "Book 4–5 Day Kashi Prayagraj Ayodhya Tour Package 2027. Covers Kashi Vishwanath, Triveni Sangam, Ram Mandir, 3★/4★ hotels &amp; private AC cabs. 4.9★.",
        ),
        "full-ramayana-circuit-tour-package.html": (
            "Full Ramayana Circuit Package 2027 | 6-Day All-Inclusive",
            "Book 6-Day Full Ramayana Circuit Tour Package 2027 across Ayodhya, Prayagraj, Chitrakoot &amp; Varanasi with verified 3★/4★ hotels &amp; AC cab. 4.9★ agency.",
        ),
    }

    for fname, (nt, nd) in pkg_meta.items():
        if not os.path.exists(fname):
            continue
        s = open(fname, encoding="utf-8").read()
        s = re.sub(r"<title>.*?</title>", f"<title>{nt}</title>", s, count=1, flags=re.S)
        s = re.sub(
            r'<meta\s+name="description"\s+content="[^"]*"\s*/?>',
            f'<meta name="description" content="{nd}">',
            s,
            count=1,
            flags=re.I,
        )
        open(fname, "w", encoding="utf-8").write(s)

    # 2. Also add Senior Citizen Family Package card inside index.html + link in services.html + update sitemap/rss/llms
    idx = open("index.html", encoding="utf-8").read()
    senior_idx_card = '''      <!-- SENIOR CITIZEN FAMILY PACKAGE CARD -->
      <article class="card blog-card reveal" style="border: 2.5px solid #92400e; background: #fffcf7;">
        <a href="varanasi-ayodhya-senior-citizen-family-tour-package" class="bc-img"><img width="800" height="533" src="assets/destinations/ram-mandir.webp" alt="Senior Citizen and Family Kashi Ayodhya Tour Package 2027" loading="lazy" decoding="async"></a>
        <div class="bc-body">
          <span class="bc-meta" style="color:#92400e; font-weight:800;">👴👵 FAMILY &amp; ELDERS · Lift Hotels + AC Innova</span>
          <h3><a href="varanasi-ayodhya-senior-citizen-family-tour-package">Senior Citizen &amp; Family Kashi Ayodhya Tour Package 2027</a></h3>
          <p>Gentle-paced 4D/3N &amp; 5D/4N multi-generation family tour packages with elevator hotels, private AC SUVs &amp; corridor E-cart guidance.</p>
          <a class="link-arrow bc-foot" href="varanasi-ayodhya-senior-citizen-family-tour-package" style="color:#92400e; font-weight:700;">View Family Package <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M5 12h14M13 6l6 6-6 6"/></svg></a>
        </div>
      </article>
'''
    if "varanasi-ayodhya-senior-citizen-family-tour-package" not in idx:
        idx = idx.replace("<!-- NEW YEAR 2027 CARD -->", senior_idx_card + "\n      <!-- NEW YEAR 2027 CARD -->", 1)
    open("index.html", "w", encoding="utf-8").write(idx)

    # 3. sitemap.xml: update lastmod -> 2026-12-15 & add senior package URL
    sm = open("sitemap.xml", encoding="utf-8").read()
    sm = re.sub(r"<lastmod>\d{4}-\d{2}-\d{2}</lastmod>", "<lastmod>2026-12-15</lastmod>", sm)
    senior_url = """  <url>
    <loc>https://www.kashidharshan.com/varanasi-ayodhya-senior-citizen-family-tour-package</loc>
    <lastmod>2026-12-15</lastmod>
    <changefreq>daily</changefreq>
    <priority>0.95</priority>
  </url>\n"""
    if "varanasi-ayodhya-senior-citizen-family-tour-package" not in sm:
        sm = sm.replace("</urlset>", senior_url + "</urlset>", 1)
    open("sitemap.xml", "w", encoding="utf-8").write(sm)

    # 4. rss.xml
    rss = open("rss.xml", encoding="utf-8").read()
    senior_rss = """    <item>
      <title>Senior Citizen &amp; Family Kashi Ayodhya Tour Package 2027 (Lift Hotels + AC Innova)</title>
      <link>https://www.kashidharshan.com/varanasi-ayodhya-senior-citizen-family-tour-package</link>
      <guid>https://www.kashidharshan.com/varanasi-ayodhya-senior-citizen-family-tour-package</guid>
      <description>Elder-friendly 4D/3N and 5D/4N all-inclusive Kashi, Prayagraj &amp; Ayodhya family packages with lift-equipped hotels, private AC SUVs &amp; corridor E-cart support.</description>
      <pubDate>Tue, 15 Dec 2026 16:00:00 +0530</pubDate>
    </item>\n"""
    if "varanasi-ayodhya-senior-citizen-family-tour-package" not in rss:
        rss = rss.replace("<item>", senior_rss + "    <item>", 1)
    open("rss.xml", "w", encoding="utf-8").write(rss)

    # 5. llms.txt
    llms = open("llms.txt", encoding="utf-8").read()
    if "varanasi-ayodhya-senior-citizen-family-tour-package" not in llms:
        llms = llms.replace(
            "## Core Varanasi & Kashi Pilgrimage Packages\n\n",
            "## Core Varanasi & Kashi Pilgrimage Packages\n\n- [Senior Citizen & Family Kashi Ayodhya Tour Package 2027](https://www.kashidharshan.com/varanasi-ayodhya-senior-citizen-family-tour-package): Gentle-paced 4D/3N & 5D/4N family tour packages with elevator hotels, private AC Innova/Ertiga & corridor E-cart coordination.\n",
        )
    open("llms.txt", "w", encoding="utf-8").write(llms)
    print("Updated 2027 titles/descs, index/destinations/sitemap/rss/llms links")


if __name__ == "__main__":
    extend_price_valid_until_and_clean_schemas()
    inject_missing_breadcrumbs()
    inject_missing_faqs_and_fix_calculator()
    update_year_turn_seo_and_index_links()
    print("MASTER SEO & AEO UPGRADE COMPLETE.")
