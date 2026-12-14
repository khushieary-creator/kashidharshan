#!/usr/bin/env python3
"""
Dec 14, 2026 SEO & Lead Quality Overhaul:
1. De-index (noindex, follow) 25 standalone pass/boat/VIP-darshan/cab-only pages
   and drop them from sitemap.xml & blog.html so Google concentrates crawl & ranking
   power on Complete All-Inclusive Multi-Day Tour Packages.
2. Eliminate ALL car-only, taxi-only, and pass-only WhatsApp links across all 108 HTML files
   (including index.html cab fare table, blog-kashi-darshan table, services.html, calculator, etc.).
3. Upgrade policy notice banner across all pass/boat/cab/itinerary guide pages to explicitly
   block BOTH standalone passes/boats AND standalone taxi/cab drops.
4. Clean all remaining "VIP pass" / "boat booking" mentions in tour-package titles/descriptions
   and register the new 2027 Magh Mela & Maha Shivratri Family Tour Package Guide.
"""

import glob
import os
import re
import urllib.parse

BASE_DIR = "/Users/rishabhjaiswal/.gemini/antigravity/scratch/kashidharshan"
os.chdir(BASE_DIR)

POLICY_ID = "kashi-full-package-policy"

NEW_POLICY_BANNER = f"""<div id="{POLICY_ID}" style="background: #fffbeb; border: 2px solid #d97706; border-left: 6px solid #7f1d1d; border-radius: 12px; padding: 18px 20px; margin: 22px 0; box-shadow: 0 4px 12px rgba(127,29,29,0.08);">
  <p style="margin: 0 0 8px 0; font-weight: 800; color: #7f1d1d; font-size: 1.05rem;">📢 Booking Policy Notice — Complete Tour Packages Only</p>
  <p style="margin: 0 0 12px 0; color: #374151; font-size: 0.95rem; line-height: 1.55;">
    <strong>Kashi Dharshan Travels</strong> books <strong>complete all-inclusive multi-day Tour Packages ONLY</strong> (Verified 3★/4★ Hotels + Private AC Cab + Guided Sightseeing). We <strong>do NOT</strong> book standalone VIP Sugam Darshan passes, Sparsh Darshan, Rudrabhishek, Mangla Aarti tickets, boat-only rides, or standalone airport/city taxi drops. For standalone temple passes, use <code>shrikashivishwanath.org</code>.
  </p>
  <div style="display: flex; flex-wrap: wrap; gap: 10px;">
    <a href="kashi-tour-package" style="background: #7f1d1d; color: #fff; padding: 8px 14px; border-radius: 8px; text-decoration: none; font-weight: 700; font-size: 0.9rem;">🛕 View Full Kashi Packages (3D/2N · 4D/3N)</a>
    <a href="https://wa.me/917011960307?text=Har%20Har%20Mahadev!%20I%20want%20to%20book%20a%20Complete%20All-Inclusive%20Kashi%20Tour%20Package%20(Hotels%20%2B%20AC%20Cab%20%2B%20Sightseeing)." target="_blank" rel="noopener" style="background: #16a34a; color: #fff; padding: 8px 14px; border-radius: 8px; text-decoration: none; font-weight: 700; font-size: 0.9rem;">💬 WhatsApp for Full Tour Package Quote</a>
  </div>
</div>"""

# 25 standalone pass-only, boat-only, VIP-darshan-only, or cab/taxi-only pages -> noindex, follow
NOINDEX_FILES = [
    "kashi-vishwanath-sugam-darshan-vip-pass.html",
    "mangla-aarti-kashi-vishwanath-booking-guide.html",
    "varanasi-ganga-aarti-boat-booking-cost.html",
    "varanasi-airport-to-kashi-vishwanath-taxi-fare.html",
    "blog-ayodhya-to-varanasi-taxi-fare-cab-booking.html",
    "blog-lucknow-to-ayodhya-travel-guide-taxi.html",
    "blog-ayodhya-to-prayagraj-distance-travel-guide.html",
    "blog-ayodhya-to-varanasi-distance-travel-guide.html",
    "blog-kashi-vishwanath-vip-pass-booking-online.html",
    "blog-kashi-vishwanath-vip-pass-online-booking-price-guide.html",
    "blog-kashi-vishwanath-sparsh-darshan-booking-rules-2026.html",
    "blog-kashi-vishwanath-mangla-aarti-online-booking-guide-2026.html",
    "blog-kashi-vishwanath-all-aarti-timings-ticket-price-booking-guide-2026.html",
    "blog-kashi-vishwanath-vip-darshan-booking-guide.html",
    "blog-kashi-vishwanath-sawan-vip-darshan-guide.html",
    "blog-varanasi-kashi-vishwanath-vip-darshan-guide.html",
    "blog-varanasi-ganga-aarti-vip-boat-booking.html",
    "blog-varanasi-ganga-cruise-booking-guide.html",
    "blog-varanasi-dev-deepawali-2026-vip-boat-booking-guide.html",
    "blog-varanasi-dev-deepawali-boat-booking-guide.html",
    "blog-ram-mandir-vip-pass-booking-guide.html",
    "blog-vip-darshan-ayodhya-ram-mandir.html",
    "blog-ayodhya-kashi-vip-darshan-complete-guide.html",
    "blog-sawan-yatra-vip-darshan-guide.html",
    "blog-mathura-vrindavan-vip-darshan-guide.html",
]

POLICY_BANNER_FILES = sorted(
    set(NOINDEX_FILES)
    | {
        "blog-ayodhya-varanasi-ganga-aarti-guide.html",
        "blog-subah-e-banaras-assi-ghat-morning-aarti-timings-guide.html",
        "blog-varanasi-chhath-puja-2026-ghat-arghya-timings-boat-booking-guide.html",
        "blog-varanasi-dev-deepawali-2026-schedule-timings-laser-show-boat-guide.html",
        "blog-varanasi-dev-deepawali-2026-traffic-advisory-parking-boat-safety-rules.html",
        "blog-varanasi-dev-deepawali-tour-package-2026-complete-itinerary-cost.html",
        "blog-varanasi-ganga-aarti-winter-timings-2026-2027-schedule-guide.html",
        "blog-vindhyachal-trikon-parikrama-guide.html",
        "blog-kashi-darshan-places-to-visit-1-day-2-days-itinerary-guide-2026.html",
        "varanasi-guide.html",
    }
)

FULL_PKG_WA = "https://wa.me/917011960307?text=Har%20Har%20Mahadev!%20I%20want%20to%20book%20a%20Complete%20All-Inclusive%20Kashi%20/%20Ayodhya%20Tour%20Package%20(Hotels%20%2B%20AC%20Cab%20%2B%20Sightseeing)."
FLOAT_PKG_WA = "https://wa.me/917011960307?text=Har%20Har%20Mahadev!%20I%20want%20to%20enquire%20about%20a%20Complete%20Multi-Day%20Tour%20Package%20(Hotels%20%2B%20AC%20Cab%20%2B%20Sightseeing)."


def replace_first(text, old, new, label=""):
    if old not in text:
        print(f"  [WARN] pattern not found ({label})")
        return text
    return text.replace(old, new, 1)


def set_noindex_on_pass_cab_pages():
    changed = 0
    for f in NOINDEX_FILES:
        if not os.path.exists(f):
            print(f"  [MISS] {f}")
            continue
        s = open(f, encoding="utf-8").read()
        s_new = re.sub(
            r'<meta\s+name="robots"\s+content="[^"]*"\s*/?>',
            '<meta name="robots" content="noindex, follow">',
            s,
            count=1,
            flags=re.I,
        )
        if s_new == s and '<meta name="robots"' not in s.lower():
            s_new = s.replace("<head>", '<head>\n<meta name="robots" content="noindex, follow">', 1)
        if s_new != s:
            open(f, "w", encoding="utf-8").write(s_new)
            changed += 1
    print(f"Set noindex, follow on {changed} pass/boat/cab-only pages")


def update_and_inject_policy_banners():
    old_banner_pat = re.compile(
        r'<div id="kashi-full-package-policy"[^>]*>.*?</div>\s*</div>', re.S
    )
    injected = 0
    upgraded = 0
    for f in POLICY_BANNER_FILES:
        if not os.path.exists(f):
            print(f"  [MISS] {f}")
            continue
        s = open(f, encoding="utf-8").read()
        if POLICY_ID in s:
            s_new = old_banner_pat.sub(NEW_POLICY_BANNER, s, count=1)
            if s_new != s:
                open(f, "w", encoding="utf-8").write(s_new)
                upgraded += 1
        else:
            if '<div class="featured-image-container"' in s:
                s = s.replace(
                    '<div class="featured-image-container"',
                    NEW_POLICY_BANNER + '\n\n  <div class="featured-image-container"',
                    1,
                )
                injected += 1
            elif '<div class="post-hero' in s:
                s = s.replace(
                    '<div class="post-hero',
                    NEW_POLICY_BANNER + '\n\n    <div class="post-hero',
                    1,
                )
                injected += 1
            elif "</h1>" in s:
                s = s.replace("</h1>", "</h1>\n\n" + NEW_POLICY_BANNER, 1)
                injected += 1
            open(f, "w", encoding="utf-8").write(s)
    print(f"Policy banner: upgraded {upgraded}, newly injected {injected}")


def fix_index():
    path = "index.html"
    s = open(path, encoding="utf-8").read()

    # 1. Remove 1-Day cab option from hero select
    s = replace_first(
        s,
        '<option value="1-Day Varanasi Sightseeing Cab Package">🚖 1-Day Complete Varanasi AC Cab Sightseeing</option>',
        '<option value="2-Day / 1-Night Kashi Heritage Package (Hotel + Cab)">🏨 2D/1N Kashi Heritage Package (Hotel + AC Cab)</option>',
        "index hero 1-day option",
    )

    # 2. Add New 2027 Magh Mela & Maha Shivratri Family Tour Package Card at top of Latest Pilgrimage Insights
    new_insight_card = '''      <!-- MAGH MELA & MAHA SHIVRATRI 2027 FULL PACKAGE CARD -->
      <article class="card blog-card reveal" style="border: 2.5px solid #7f1d1d; background: #fffcf7;">
        <a href="blog-varanasi-ayodhya-maha-shivratri-magh-mela-2027-tour-package" class="bc-img"><img width="800" height="533" src="assets/destinations/kashi-temple.webp" alt="Varanasi Ayodhya 2027 Magh Mela and Maha Shivratri Family Tour Package" loading="lazy" decoding="async"></a>
        <div class="bc-body">
          <span class="bc-meta" style="color:#7f1d1d; font-weight:800;">🔱 JAN–MAR 2027 · Hotels + AC Cab Only</span>
          <h3><a href="blog-varanasi-ayodhya-maha-shivratri-magh-mela-2027-tour-package">Kashi &amp; Ayodhya 2027: Magh Mela &amp; Shivratri Family Packages</a></h3>
          <p>All-inclusive 3D/2N, 4D/3N &amp; 5D/4N family tour packages with verified 3★/4★ hotels, private AC cabs &amp; full sightseeing.</p>
          <a class="link-arrow bc-foot" href="blog-varanasi-ayodhya-maha-shivratri-magh-mela-2027-tour-package" style="color:#7f1d1d; font-weight:700;">View 2027 Packages <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M5 12h14M13 6l6 6-6 6"/></svg></a>
        </div>
      </article>
'''
    if "blog-varanasi-ayodhya-maha-shivratri-magh-mela-2027-tour-package" not in s:
        s = replace_first(
            s,
            "<!-- VARANASI DEV DEEPAWALI 2026 MASTER SCHEDULE CARD -->",
            new_insight_card + "\n      <!-- NEW YEAR 2027 CARD -->",
            "index add 2027 package insight card",
        )

    # Remove standalone boat card or aarti winter card or pass wording inside insight cards
    s = s.replace(
        "Makar Sankranti (15 Jan), Paush Purnima (22 Jan) &amp; Mauni Amavasya (6 Feb) Snan timings, boat fares &amp; 3-Dham cab tours.",
        "Makar Sankranti (15 Jan), Paush Purnima (22 Jan) &amp; Mauni Amavasya (6 Feb) holy dates with all-inclusive 5D/4N 3-Dham Hotel + Cab packages.",
    )
    s = s.replace(
        "6:00 PM winter Ganga Aarti timings, Christmas holiday VIP slots, fog-safe highway travel hours &amp; heated hotel rates.",
        "Complete December winter &amp; Christmas family packages with 3★/4★ heated hotels, private AC cabs &amp; evening Ganga Aarti timings.",
    )
    s = s.replace(
        "19 Jan Panchang tithi &amp; 22 Jan anniversary schedule, VIP Sugam passes &amp; combined Magh Mela + Kashi cab tours.",
        "19 Jan &amp; 22 Jan 2027 family tour itineraries combining Ram Mandir darshan, Prayagraj Sangam &amp; Kashi with hotels and AC cabs.",
    )

    # 3. Replace index.html Chapter 4 (lines 1896-1959) 7 cab rate WhatsApp quotes
    old_table_hdr = '<th style="padding: 12px; border: 1px solid #ddd;">Recommended Cab Type & Fare</th>'
    new_table_hdr = '<th style="padding: 12px; border: 1px solid #ddd;">Included Inside Full Tour Packages</th>'
    s = replace_first(s, old_table_hdr, new_table_hdr, "index cab table header")

    s = re.sub(
        r'<td style="padding: 12px; border: 1px solid #ddd;">Sedan / SUV · <a href="https://wa\.me/[^"]*"[^>]*>💬 Get Live Quote</a></td>',
        '<td style="padding: 12px; border: 1px solid #ddd;">Private AC Sedan / SUV · <a href="kashi-tour-package" style="color:#7f1d1d; font-weight:700; text-decoration:underline;">Included in Packages →</a></td>',
        s,
    )
    cab_note = '<p style="margin: 0 0 12px 0; padding: 10px 14px; background: #fffbeb; border-left: 4px solid #7f1d1d; color: #374151; font-size: 0.92rem;"><strong>Package Policy:</strong> Airport/railway pickups and inter-city AC cab transfers are included exclusively inside our complete multi-day Tour Packages (not rented as standalone local drops).</p>\n        <div style="overflow-x: auto;">'
    s = replace_first(
        s,
        '<div style="overflow-x: auto;">\n          <table style="width: 100%; border-collapse: collapse; margin-bottom: 20px; font-size: 0.98rem; text-align: left;">',
        cab_note + '\n          <table style="width: 100%; border-collapse: collapse; margin-bottom: 20px; font-size: 0.98rem; text-align: left;">',
        "index cab table policy note",
    )

    open(path, "w", encoding="utf-8").write(s)
    print("Updated index.html (fixed 7 cab quotes, hero dropdown & added 2027 package card)")


def fix_services_calculator_contact_blog():
    # 1. services.html
    s = open("services.html", encoding="utf-8").read()
    s = replace_first(
        s,
        '''      <div class="card svc-lg reveal">
        <div class="ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M12 2l2 4 1.5 2H6l1.5-2zM4 21v-9l8-3 8 3v9M9 21v-5h6v5"/></svg></div>
        <h3>VIP &amp; fast-track darshan</h3>
        <p>Skip the long queues with sugam / suvidha darshan arrangements wherever available.</p>
        <ul><li>Priority entry passes</li><li>Aarti seating &amp; sponsorship</li><li>Wheelchair &amp; senior assistance</li></ul>
      </div>''',
        '''      <div class="card svc-lg reveal">
        <div class="ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M12 2l2 4 1.5 2H6l1.5-2zM4 21v-9l8-3 8 3v9M9 21v-5h6v5"/></svg></div>
        <h3>All-Inclusive Multi-Day Yatras</h3>
        <p>Complete 2-day to 6-day pilgrimage packages with hotels, cabs &amp; guided sightseeing — no standalone passes.</p>
        <ul><li>End-to-end itinerary management</li><li>Dedicated local tour coordinator</li><li>Senior-friendly temple assistance</li></ul>
      </div>''',
        "services card 1",
    )
    s = replace_first(
        s,
        '''      <div class="card svc-lg reveal">
        <div class="ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M5 16l1.5-5h11L19 16M5 16h14v3H5zM7 18v1M17 18v1"/></svg></div>
        <h3>Comfortable travel</h3>
        <p>AC cabs, SUVs and tempo travellers with trusted, courteous drivers — door to door.</p>
        <ul><li>Airport &amp; station pickups</li><li>Inter-city transfers across the circuit</li><li>Clean, well-maintained vehicles</li></ul>
      </div>''',
        '''      <div class="card svc-lg reveal">
        <div class="ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M5 16l1.5-5h11L19 16M5 16h14v3H5zM7 18v1M17 18v1"/></svg></div>
        <h3>Package-Included AC Fleet</h3>
        <p>Dedicated Sedan, Ertiga SUV &amp; Innova included inside multi-day tour packages — no standalone taxi rentals.</p>
        <ul><li>Bundled station &amp; airport transfers</li><li>Multi-city highway AC travel</li><li>Experienced pilgrimage chauffeurs</li></ul>
      </div>''',
        "services card 3",
    )
    s = s.replace(
        "Book all-inclusive packages with direct flight/train ticket coordination, handpicked hotels, AC cab, and VIP entry passes.",
        "Book all-inclusive multi-day family packages with verified 3★/4★ hotels, private AC cabs, and dedicated local coordinators.",
    )
    s = replace_first(
        s,
        '''          <div class="price">₹4,500 <small>/ cab (Up to 4 Guests)</small></div>
          <a href="lucknow-to-ayodhya-same-day-tour-package" class="btn btn-saffron" style="margin-top:8px;">Book Lucknow Cab Tour</a></div>''',
        '''          <div class="price">Full Day Tour Package</div>
          <a href="lucknow-to-ayodhya-same-day-tour-package" class="btn btn-saffron" style="margin-top:8px;">Explore Day Package</a></div>''',
        "services lucknow package cta",
    )
    s = replace_first(
        s,
        '''          <tr>
            <td class="feat-name">Temple Darshan</td>
            <td>General Assisted Entry</td>
            <td>Priority/Sugam Darshan Assistance</td>
            <td>VIP Passes + Special Aarti Seating</td>
          </tr>''',
        '''          <tr>
            <td class="feat-name">Yatra Coordination</td>
            <td>Gate &amp; Locker Guidance</td>
            <td>Dedicated Temple Area Coordinator</td>
            <td>Full-Time Escort + Custom Pacing</td>
          </tr>''',
        "services comfort table row",
    )
    open("services.html", "w", encoding="utf-8").write(s)

    # 2. yatra-cost-calculator.html
    ycc = open("yatra-cost-calculator.html", encoding="utf-8").read()
    ycc = re.sub(
        r'\s*<label class="checkbox-label">\s*<input type="checkbox" id="vip_darshan"[^>]*>\s*VIP Sugam Darshan Passes Assistance[^<]*</label>',
        '\n            <p style="margin:0 0 8px 0; font-size:0.86rem; color:#7f1d1d; font-weight:700;">ℹ️ Full Tour Packages Only (Hotels + AC Cab + Sightseeing). No standalone darshan passes or cab-only drops.</p>',
        ycc,
        count=1,
        flags=re.S,
    )
    open("yatra-cost-calculator.html", "w", encoding="utf-8").write(ycc)

    # 3. contact.html
    c = open("contact.html", encoding="utf-8").read()
    c_note = '''<div id="kashi-full-package-policy" style="background:#fffbeb; border:1.5px solid #d97706; border-left:5px solid #7f1d1d; border-radius:8px; padding:12px 14px; margin-bottom:18px; font-size:0.9rem; color:#374151; line-height:1.5;">
        <strong style="color:#7f1d1d;">📢 Full Tour Packages Only:</strong> We arrange complete multi-day packages (Hotels + AC Cab + Sightseeing). We do <strong>not</strong> book standalone temple passes (Sugam/Sparsh/Mangla), boat-only rides, or cab-only rentals.
      </div>'''
    if POLICY_ID not in c:
        c = replace_first(
            c,
            '<div class="form-ok" id="formOk">',
            c_note + '\n      <div class="form-ok" id="formOk">',
            "contact policy note",
        )
    open("contact.html", "w", encoding="utf-8").write(c)

    # 4. blog.html -> remove cards pointing to NOINDEX_FILES + add 2027 package card + clean teasers
    b = open("blog.html", encoding="utf-8").read()
    noindex_slugs = {f.replace(".html", "") for f in NOINDEX_FILES}

    def filter_card(m):
        card = m.group(0)
        hm = re.search(r'href="([^"]+)"', card)
        if hm:
            slug = hm.group(1).split("#")[0].replace(".html", "")
            if slug in noindex_slugs:
                return ""
        return card

    b = re.sub(r'\s*(?:<!--[^>]*-->\s*)?<article\b[^>]*>.*?</article>', filter_card, b, flags=re.S)
    new_blog_card = '''      <!-- KASHI AYODHYA 2027 MAGH MELA & SHIVRATRI PACKAGES -->
      <article class="card blog-card reveal" style="border: 2.5px solid #7f1d1d; background: #fffcf7;">
        <a href="blog-varanasi-ayodhya-maha-shivratri-magh-mela-2027-tour-package" class="bc-img"><img width="800" height="533" src="assets/destinations/kashi-temple.webp" alt="Varanasi Ayodhya 2027 Magh Mela and Maha Shivratri Tour Package" loading="lazy" decoding="async"></a>
        <div class="bc-body">
          <span class="bc-meta" style="color:#7f1d1d; font-weight:800;">🔱 JAN–MAR 2027 · Hotels + AC Cab Only</span>
          <h3><a href="blog-varanasi-ayodhya-maha-shivratri-magh-mela-2027-tour-package">Kashi &amp; Ayodhya 2027: Magh Mela &amp; Shivratri Family Packages</a></h3>
          <p>Complete 3D/2N, 4D/3N &amp; 5D/4N all-inclusive family tour packages with verified 3★/4★ hotels &amp; private AC cabs (no standalone passes/cabs).</p>
          <a class="link-arrow bc-foot" href="blog-varanasi-ayodhya-maha-shivratri-magh-mela-2027-tour-package" style="color:#7f1d1d; font-weight:700;">View 2027 Packages <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M5 12h14M13 6l6 6-6 6"/></svg></a>
        </div>
      </article>
'''
    if "blog-varanasi-ayodhya-maha-shivratri-magh-mela-2027-tour-package" not in b:
        b = replace_first(b, '<div class="blog-grid">', '<div class="blog-grid">\n' + new_blog_card, "blog.html add 2027 card")

    b = b.replace(
        "Ram Mandir Pratishtha Dwadashi 2027: Dates &amp; VIP Pass",
        "Ram Mandir Pratishtha Dwadashi 2027: Dates &amp; Tour Plan",
    )
    b = b.replace(
        "31st Dec private Ganga Aarti boat, 1st Jan Kashi Vishwanath VIP Sugam Darshan &amp; Ram Mandir morning passes with winter cab tips.",
        "Complete Dec–Jan multi-day hotel &amp; AC cab family itinerary across Varanasi and Ayodhya with winter sightseeing timings.",
    )
    b = b.replace(
        "6:00 PM winter Ganga Aarti timings, Christmas holiday VIP passes, fog-safe highway travel hours &amp; heated hotel rates.",
        "Complete December winter &amp; Christmas family packages with 3★/4★ heated hotels, private AC cabs &amp; winter sightseeing schedule.",
    )
    open("blog.html", "w", encoding="utf-8").write(b)
    print("Updated services.html, yatra-cost-calculator.html, contact.html & blog.html")


def sanitize_all_cab_and_pass_whatsapp_links():
    """
    Replace ANY remaining standalone cab / taxi / pass / boat WhatsApp links
    AND standardize ALL .whatsapp-float buttons across every HTML page.
    """
    anchor_pat = re.compile(
        r'(<a\b[^>]*href=")(https://wa\.me/917011960307\?text=[^"]*)("[^>]*>)(.*?)(</a>)',
        re.S,
    )
    bad_wa_kw = [
        "sugam",
        "sparsh",
        "mangla",
        "rudra",
        "vip pass",
        "vip darshan",
        "boat",
        "cruise",
        "live cab rate",
        "book a cab",
        "fixed rate cab",
        "airport cab",
        "airport to kashi",
        "taxi fare cab",
        "travel guide taxi",
        "taxi booking",
        "innova crysta rate",
        "same day cab",
        "station to ghat",
        "ddu station",
    ]
    changed_files = 0
    changed_links = 0

    for fname in sorted(glob.glob("*.html")):
        s = open(fname, encoding="utf-8").read()
        orig = s

        def repl(m):
            nonlocal changed_links
            prefix, url, mid, label, suffix = m.groups()
            dec = urllib.parse.unquote(url).lower()
            clean_lbl = re.sub(r"<[^>]+>", "", label).strip().lower()
            tag_open = prefix + mid

            # Standardize every floating whatsapp button
            if 'class="whatsapp-float"' in tag_open:
                if "(hotels + ac cab + sightseeing)" not in dec:
                    changed_links += 1
                    return prefix + FLOAT_PKG_WA + mid + label + suffix
                return m.group(0)

            # Skip links already explicitly asking for Complete All-Inclusive Tour Package
            if "(hotels + ac cab + sightseeing)" in dec or "(hotel + ac cab + sightseeing)" in dec:
                return m.group(0)

            hit = any(k in (dec + " " + clean_lbl) for k in bad_wa_kw) or url.endswith("?text=")
            if hit:
                changed_links += 1
                new_lbl = label
                if any(
                    k in clean_lbl
                    for k in [
                        "get live quote",
                        "book via whatsapp",
                        "book airport cab",
                        "get seasonal quote",
                        "direct whatsapp inquiry",
                    ]
                ):
                    new_lbl = "💬 Full Tour Package Quote"
                return prefix + FULL_PKG_WA + mid + new_lbl + suffix
            return m.group(0)

        s = anchor_pat.sub(repl, s)
        if s != orig:
            open(fname, "w", encoding="utf-8").write(s)
            changed_files += 1

    # Also update blog-kashi-darshan-places-to-visit-1-day-2-days-itinerary-guide-2026.html FAQ Q3
    itinerary = "blog-kashi-darshan-places-to-visit-1-day-2-days-itinerary-guide-2026.html"
    if os.path.exists(itinerary):
        it = open(itinerary, encoding="utf-8").read()
        it = it.replace(
            "1-day Kashi Darshan cab & guided tour pricing depends on vehicle type (Sedan, Ertiga SUV, Innova Crysta, Tempo Traveller), travel season, and VIP pass or private boat add-ons. Message us on WhatsApp (+91 70119 60307) with your travel date and group size for an instant, transparent live quote.",
            "Kashi Dharshan specializes in complete multi-day Tour Packages (Hotels + AC Cab + Guided Sightseeing). Contact us on WhatsApp (+91 70119 60307) with your dates and group size for all-inclusive 2D/1N, 3D/2N or 4D/3N tour quotes (we do not book standalone cab drops or temple passes).",
        )
        open(itinerary, "w", encoding="utf-8").write(it)

    print(f"Sanitized {changed_links} cab/pass/float WhatsApp links across {changed_files} HTML files")


def clean_tour_package_titles_and_descriptions():
    """
    Replace all remaining 'VIP pass' / 'Boat Booking' hooks in tour package titles & meta descriptions
    strictly keeping Title 35-61c and Description 120-160c.
    """
    updates = {
        "ayodhya-dharshan-tour-package.html": (
            None,
            "Book 3-Day Ayodhya tour package 2026–2027. Includes verified hotels, private AC cab, Ram Mandir, Hanuman Garhi, Kanak Bhawan &amp; Saryu Ghat. 4.9★ agency.",
        ),
        "ayodhya-prayagraj-varanasi-tour-package.html": (
            None,
            "Book 4-Day Kashi Prayagraj Ayodhya Tour Package 2026–2027. Covers Kashi Vishwanath, Triveni Sangam, Ram Mandir, 3★/4★ hotels &amp; AC cabs. 4.9★ agency.",
        ),
        "ayodhya-varanasi-tour-package.html": (
            None,
            "Book 4-Day Ayodhya Varanasi Tour Package 2026–2027. Includes verified hotels in both cities, private AC cab, Ram Mandir, Kashi Vishwanath &amp; Sarnath.",
        ),
        "bengaluru-to-ayodhya-tour-package.html": (
            None,
            "Book Bengaluru to Ayodhya family tour package. Includes 3★/4★ hotel stay, private AC cab, Ram Mandir &amp; Hanuman Garhi sightseeing. 4.9★ rated agency.",
        ),
        "chennai-to-ayodhya-tour-package.html": (
            "Chennai to Ayodhya Tour Package 2026 | Hotel &amp; Cab Yatra",
            "Book Chennai to Ayodhya tour package 2026–2027. Includes 3★/4★ hotel stays, private AC cab, Ram Mandir, Saryu Ghat &amp; family coordinator. 4.9★ agency.",
        ),
        "delhi-to-ayodhya-tour-package.html": (
            "Delhi to Ayodhya Tour Package 2026 | Hotel &amp; AC Cab Tour",
            "Book Delhi to Ayodhya tour package 2026–2027. Includes verified 3★/4★ hotel stay, private AC cab &amp; complete Ayodhya family sightseeing. 4.9★ agency.",
        ),
        "mathura-tour-package.html": (
            None,
            "Book Mathura Tour Package with verified hotel stay, private AC cab, Shri Krishna Janmabhoomi, Dwarkadhish Temple &amp; Vishram Ghat sightseeing. 4.9★ agency.",
        ),
        "patna-to-ayodhya-tour-package.html": (
            "Patna to Ayodhya Tour Package 2026 | Family Hotel &amp; Cab",
            "Book Patna to Ayodhya family tour package. Includes verified hotel stays, private AC cab, Ram Mandir, Hanuman Garhi &amp; Kanak Bhawan. 4.9★ local agency.",
        ),
        "vindhyachal-tour-package.html": (
            None,
            "Book Vindhyachal Tour Package with private AC cab, Maa Vindhyavasini, Ashtabhuja Devi, Kali Khoh Trikon Parikrama &amp; local coordination. 4.9★ rated agency.",
        ),
        "vrindavan-tour-package.html": (
            "Vrindavan Tour Package 2026 | Hotel, Cab &amp; Braj Yatra",
            "Book Vrindavan Tour Package with verified hotel stay, private AC cab, Bankey Bihari Temple, Prem Mandir, ISKCON &amp; Nidhivan sightseeing. 4.9★ agency.",
        ),
        "blog-ayodhya-ram-mandir-pratishtha-dwadashi-january-2027-guide.html": (
            "Ayodhya Pratishtha Dwadashi 2027: Dates &amp; Tour Packages",
            "Ayodhya Ram Mandir Pratishtha Dwadashi 2027 guide (19 Jan &amp; 22 Jan): complete family tour packages with verified hotels, AC cabs &amp; Magh Mela circuits.",
        ),
        "blog-varanasi-ayodhya-december-winter-tour-package-guide.html": (
            None,
            "Book Dec 2026 &amp; Christmas winter Varanasi Ayodhya family tour packages. Includes 3★/4★ heated hotels, private AC cabs &amp; complete city sightseeing.",
        ),
        "blog-varanasi-ayodhya-new-year-2027-tour-package-guide.html": (
            None,
            "Book New Year 2027 Varanasi &amp; Ayodhya all-inclusive family tour packages. 3★/4★ heated hotels, private AC cabs &amp; guided multi-city sightseeing.",
        ),
        "blog-varanasi-dev-deepawali-tour-package-2026-complete-itinerary-cost.html": (
            None,
            "Book 3-Day Dev Deepawali Tour Package in Varanasi. Includes 3★ hotel stays, private AC cab transfers &amp; complete Kashi sightseeing itinerary.",
        ),
        "blog-varanasi-local-sightseeing-tour-package.html": (
            None,
            "Complete Varanasi Kashi sightseeing guide covering Kashi Vishwanath Dham, 84 Ghats, Sankat Mochan &amp; Sarnath inside our multi-day family tour packages.",
        ),
    }

    updated = 0
    for fname, (new_title, new_desc) in updates.items():
        if not os.path.exists(fname):
            continue
        s = open(fname, encoding="utf-8").read()
        if new_title:
            s = re.sub(r"<title>.*?</title>", f"<title>{new_title}</title>", s, count=1, flags=re.S)
        if new_desc:
            s = re.sub(
                r'<meta\s+name="description"\s+content="[^"]*"\s*/?>',
                f'<meta name="description" content="{new_desc}">',
                s,
                count=1,
                flags=re.I,
            )
        open(fname, "w", encoding="utf-8").write(s)
        updated += 1
    print(f"Cleaned titles/meta descriptions on {updated} tour-package & guide files")


def update_sitemap_rss_llms():
    noindex_slugs = {f.replace(".html", "") for f in NOINDEX_FILES}

    # 1. sitemap.xml: strip all noindexed pass/boat/cab URLs & add 2027 Magh Mela / Shivratri package page
    sm = open("sitemap.xml", encoding="utf-8").read()
    sm = re.sub(r"<lastmod>\d{4}-\d{2}-\d{2}</lastmod>", "<lastmod>2026-12-14</lastmod>", sm)

    def keep_url(m):
        block = m.group(0)
        lm = re.search(r"<loc>https://www\.kashidharshan\.com/([^<]*)</loc>", block)
        if lm and lm.group(1) in noindex_slugs:
            return ""
        return block

    sm = re.sub(r"\s*<url>.*?</url>", keep_url, sm, flags=re.S)
    new_entry = """  <url>
    <loc>https://www.kashidharshan.com/blog-varanasi-ayodhya-maha-shivratri-magh-mela-2027-tour-package</loc>
    <lastmod>2026-12-14</lastmod>
    <changefreq>daily</changefreq>
    <priority>0.95</priority>
  </url>\n"""
    if "blog-varanasi-ayodhya-maha-shivratri-magh-mela-2027-tour-package" not in sm:
        sm = sm.replace("</urlset>", new_entry + "</urlset>", 1)
    open("sitemap.xml", "w", encoding="utf-8").write(sm)

    # 2. rss.xml
    rss = open("rss.xml", encoding="utf-8").read()
    rss = rss.replace(
        "Official RSS feed of Kashi Dharshan travels featuring Kashi Vishwanath VIP Darshan guides, Ganga Cruise booking rates, and Ram Mandir travel itineraries.",
        "Official RSS feed of Kashi Dharshan Travels featuring complete all-inclusive Kashi, Varanasi, Prayagraj &amp; Ayodhya family tour packages (Hotels + AC Cabs).",
    )
    rss = rss.replace(
        "Book New Year 2027 Kashi Vishwanath VIP Sugam Darshan, Ram Mandir morning passes, 31st Dec Ganga Aarti boat &amp; heated hotel stays.",
        "Book New Year 2027 Varanasi &amp; Ayodhya complete family tour packages with verified 3-star/4-star heated hotels &amp; private AC cabs.",
    )
    new_rss_item = """    <item>
      <title>Kashi &amp; Ayodhya Tour Package 2027: Magh Mela &amp; Maha Shivratri Family Packages</title>
      <link>https://www.kashidharshan.com/blog-varanasi-ayodhya-maha-shivratri-magh-mela-2027-tour-package</link>
      <guid>https://www.kashidharshan.com/blog-varanasi-ayodhya-maha-shivratri-magh-mela-2027-tour-package</guid>
      <description>All-inclusive 3D/2N, 4D/3N, 5D/4N &amp; 6D/5N family pilgrimage tour packages with hotels and private AC cabs for Dec 2026 – Mar 2027.</description>
      <pubDate>Mon, 14 Dec 2026 15:00:00 +0530</pubDate>
    </item>\n"""
    if "blog-varanasi-ayodhya-maha-shivratri-magh-mela-2027-tour-package" not in rss:
        rss = rss.replace("<item>", new_rss_item + "    <item>", 1)
    open("rss.xml", "w", encoding="utf-8").write(rss)

    # 3. llms.txt
    llms = open("llms.txt", encoding="utf-8").read()
    llms = llms.replace(
        "Kashi Dharshan Travels does NOT sell or book standalone VIP Sugam Darshan passes, Sparsh Darshan tickets, Rudrabhishek pujas, Mangla Aarti tickets, or boat-only tickets (standalone temple tickets are issued strictly via shrikashivishwanath.org).",
        "Kashi Dharshan Travels does NOT sell or book standalone VIP Sugam Darshan passes, Sparsh Darshan, Rudrabhishek pujas, Mangla Aarti tickets, boat-only tickets, or standalone airport/city taxi rentals.",
    )
    llms = llms.replace(
        "- [Varanasi Airport Taxi Fare](https://www.kashidharshan.com/varanasi-airport-to-kashi-vishwanath-taxi-fare): Fixed-price private AC airport transfers between Lal Bahadur Shastri Airport (VNS) and Godowlia/Ghats.\n",
        "",
    )
    llms = llms.replace(
        "- [Mangla Aarti Kashi Vishwanath Booking Guide](https://www.kashidharshan.com/mangla-aarti-kashi-vishwanath-booking-guide): Step-by-step instructions for booking the 03:00 AM dawn Brahma Muhurta Mangla Aarti.\n",
        "",
    )
    llms = llms.replace(
        "## Core Varanasi & Kashi Pilgrimage Packages\n\n",
        "## Core Varanasi & Kashi Pilgrimage Packages\n\n- [Kashi & Ayodhya 2027 Magh Mela & Shivratri Packages](https://www.kashidharshan.com/blog-varanasi-ayodhya-maha-shivratri-magh-mela-2027-tour-package): All-inclusive 3D/2N, 4D/3N, 5D/4N & 6D/5N family tour packages (Hotels + AC Cabs) for Dec 2026 – Mar 2027.\n",
    )
    open("llms.txt", "w", encoding="utf-8").write(llms)
    print("Updated sitemap.xml, rss.xml, and llms.txt")


if __name__ == "__main__":
    set_noindex_on_pass_cab_pages()
    update_and_inject_policy_banners()
    fix_index()
    fix_services_calculator_contact_blog()
    sanitize_all_cab_and_pass_whatsapp_links()
    clean_tour_package_titles_and_descriptions()
    update_sitemap_rss_llms()
    print("ALL DEC 14 SEO & LEAK-BLOCKING UPDATES COMPLETE.")
