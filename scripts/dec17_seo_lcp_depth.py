#!/usr/bin/env python3
"""
Dec 17, 2026 SEO, CWV/LCP, OG/Twitter Sync & Content Depth Upgrade:
1. Clean ALL residual visible & OG/Twitter VIP Pass / Boat / Complete Complete mentions
   on index.html, services.html, kashi-tour-package.html, varanasi-tour-package.html,
   ayodhya-tour-package.html, kashi-vishwanath-tour-package.html, mathura-vrindavan-tour-package.html,
   plus all active OG/Twitter meta tags.
2. Set noindex, follow on utility forms (thankyou.html, feedback.html) and sync sitemap.xml.
3. Optimize Core Web Vitals / LCP across all active HTML files:
   - Remove misplaced fetchpriority="high" from navbar/footer brand logos
   - Make footer brand logos loading="lazy"
   - Add <link rel="preload" as="image"> + fetchpriority="high" (removing loading="lazy")
     on each active page's primary hero/featured image.
4. Enrich thin high-intent package pages (varanasi-ayodhya-senior-citizen-family-tour-package.html,
   blog-varanasi-ayodhya-maha-shivratri-magh-mela-2027-tour-package.html, patna-to-ayodhya-tour-package.html)
   to 800-1,000+ high-utility words + cross-link from flagship Kashi/Varanasi/Ayodhya hubs.
"""

import glob
import os
import re

BASE_DIR = "/Users/rishabhjaiswal/.gemini/antigravity/scratch/kashidharshan"
os.chdir(BASE_DIR)

UTILITY_NOINDEX = ["thankyou.html", "feedback.html"]


def active_html_files():
    return [
        f
        for f in sorted(glob.glob("*.html"))
        if not f.startswith("google")
        and f not in UTILITY_NOINDEX
        and "noindex" not in open(f, encoding="utf-8").read().lower()
    ]


def clean_residual_money_page_copy():
    # 1. index.html
    s = open("index.html", encoding="utf-8").read()
    index_reps = [
        (
            '<h3 style="color:var(--maroon); margin-bottom:6px; font-size:1.05rem;">🪔 Priority VIP Passes</h3>\n            <p style="font-size:0.88rem; color:var(--ink-2); margin:0;">Pre-booked Complete Kashi Family Sightseeing &amp; Mangala Aarti passes for elderly family members.</p>',
            '<h3 style="color:var(--maroon); margin-bottom:6px; font-size:1.05rem;">🛕 Guided Temple Tours</h3>\n            <p style="font-size:0.88rem; color:var(--ink-2); margin:0;">End-to-end itinerary planning, English-speaking tour guides &amp; corridor E-cart coordination for NRI families.</p>',
        ),
        (
            '<div><h3>Guided Kashi Vishwanath Darshan</h3><p>Sugam Darshan VIP passes, knowledgeable local pandits, and seamless entry through the Corridor.</p></div>',
            '<div><h3>All-Inclusive Kashi Tours</h3><p>Complete 2-day &amp; 3-day itineraries with verified hotels, dedicated AC cars &amp; local tour coordinators.</p></div>',
        ),
        (
            '<div><h3>Private Boat &amp; AC Cabs</h3><p>Sunrise &amp; evening Aarti boat rides, VNS Airport pickups, and private AC cabs across Kashi &amp; nearby circuits.</p></div>',
            '<div><h3>Hotels + AC Cabs Included</h3><p>Door-to-door station/airport pickups and local city sightseeing included inside every multi-day tour package.</p></div>',
        ),
        (
            'Top 10 sacred places to visit, 1-day &amp; 2-day temple itinerary, VIP Sugam Darshan &amp; local cab tips.',
            'Top 10 sacred places to visit, 1-day &amp; 2-day temple itinerary &amp; full family tour planning guide.',
        ),
        (
            'Seek blessings at Shri Ram Janmabhoomi Mandir (VIP Pass entry), Hanuman Garhi',
            'Seek blessings at Shri Ram Janmabhoomi Mandir (guided family schedule), Hanuman Garhi',
        ),
        (
            '2. Complete Complete Kashi Family Sightseeing & Mangla Aarti VIP Pass Booking Guide',
            '2. Official Temple Portal Guide (Darshan Timings &amp; Mangla Aarti Rules)',
        ),
        (
            'Official <strong>Sugam Darshan (VIP Passes)</strong> or Aarti passes can be booked online for free on the Shri Kashi Vishwanath Dham official trust portal (shrikashivishwanath.org). However, slots often show sold-out due to peak rush. With Kashi Dharshan tour packages, our coordinators guarantee assisted entry and corridor guidance for your entire family!',
            'Standalone <strong>Sugam Darshan</strong> and Aarti tickets are issued exclusively on the official temple trust portal (<code>shrikashivishwanath.org</code>). <strong>Kashi Dharshan Travels books complete multi-day Tour Packages ONLY</strong> (Hotels + Private AC Cab + Guided Sightseeing).',
        ),
    ]
    for old_s, new_s in index_reps:
        if old_s in s:
            s = s.replace(old_s, new_s)
        else:
            # Try relaxed whitespace match for final FAQ block if slightly varied
            if "Sugam Darshan (VIP Passes)" in old_s and "Sugam Darshan (VIP Passes)" in s:
                s = re.sub(
                    r'Official <strong>Sugam Darshan \(VIP Passes\)</strong>[^<]*<[^/]+/strong>[^.]*\.[^<]*',
                    'Standalone <strong>Sugam Darshan</strong> passes are issued strictly on <code>shrikashivishwanath.org</code>. Kashi Dharshan books complete Tour Packages ONLY (Hotels + AC Cab + Sightseeing).',
                    s,
                    count=1,
                )
    open("index.html", "w", encoding="utf-8").write(s)

    # 2. services.html
    svc = open("services.html", encoding="utf-8").read()
    svc = svc.replace(
        "VIP Sugam Darshan at Shri Kashi Vishwanath Dham, Subah-e-Banaras sunrise boat ride, Dashashwamedh Ganga Aarti",
        "Complete sightseeing of Shri Kashi Vishwanath Dham, Kaal Bhairav, Dashashwamedh Ghat",
    )
    svc = svc.replace(
        "Ram Mandir VIP Pass · Hanuman Garhi · Chhapaiya",
        "Ram Mandir · Hanuman Garhi · Kanak Bhawan · Hotel + Cab",
    )
    open("services.html", "w", encoding="utf-8").write(svc)

    # 3. kashi-tour-package.html
    ktp = open("kashi-tour-package.html", encoding="utf-8").read()
    ktp_reps = [
        (
            '"Authorized local agency providing all-inclusive Kashi Tour Packages with VIP Sugam Darshan passes, verified 3-star hotel stays, private AC cab, Ganga Aarti boat ride & local tour coordinators."',
            '"Authorized local tour operator providing complete all-inclusive Kashi Tour Packages with verified 3-star hotel stays, daily breakfast, private AC cab & guided Varanasi sightseeing (packages only)."',
        ),
        (
            "<strong>⚡ VIP Pass Included</strong><br><small style=\"color:#666;\">Sugam Darshan Gate 4</small>",
            "<strong>🛕 Full Yatra Plan</strong><br><small style=\"color:#666;\">All Kashi &amp; Sarnath Temples</small>",
        ),
        (
            "and Kashi Vishwanath VIP Darshan.",
            "and guided Kashi temple sightseeing.",
        ),
        (
            "including VIP Sugam Darshan, private Ganga Aarti boat, Subah-e-Banaras sunrise tour, Sarnath, and AC vehicle.",
            "including verified 3★ hotel, daily breakfast, private AC cab, Sarnath &amp; complete temple sightseeing.",
        ),
        (
            "Complete spiritual experience with hotel, VIP passes &amp; boats.",
            "All-inclusive multi-day family tour with 3★/4★ hotels &amp; private AC cab.",
        ),
        (
            "<li><strong>VIP Sugam Darshan Pass Included:</strong> Priority entry at Kashi Vishwanath Gate 4</li>",
            "<li><strong>Dedicated Local Tour Coordinator:</strong> Complete Gate 4 locker &amp; E-cart corridor guidance</li>",
        ),
        (
            '"name": "Is Kashi Vishwanath VIP Sugam Darshan included in the package?"',
            '"name": "Does Kashi Dharshan sell standalone VIP passes or only complete Tour Packages?"',
        ),
    ]
    for o, n in ktp_reps:
        ktp = ktp.replace(o, n)
    ktp = ktp.replace("Popular Kashi Tour Package Options &amp; Rates (2026)", "Popular Kashi Tour Package Options &amp; Rates (2026–2027)")
    # Add cross-links to Senior Citizen & 2027 Magh Mela / Shivratri packages inside kashi-tour-package
    if "varanasi-ayodhya-senior-citizen-family-tour-package" not in ktp:
        ktp = ktp.replace(
            '<h2 style="color:var(--maroon); font-family:var(--font-display); font-size:1.85rem; margin-top:36px;">Popular Kashi Tour Package Options',
            '<div style="background:#fffbeb; border:1.5px solid #d97706; border-radius:10px; padding:14px 18px; margin:20px 0;"><strong>👪 Travelling With Senior Citizens or Planning 2027?</strong> Check our dedicated <a href="varanasi-ayodhya-senior-citizen-family-tour-package" style="color:#7f1d1d; font-weight:700; text-decoration:underline;">Senior Citizen Lift-Hotel &amp; Innova Family Package</a> and <a href="blog-varanasi-ayodhya-maha-shivratri-magh-mela-2027-tour-package" style="color:#7f1d1d; font-weight:700; text-decoration:underline;">2027 Magh Mela &amp; Maha Shivratri Package Guide</a>.</div>\n\n      <h2 style="color:var(--maroon); font-family:var(--font-display); font-size:1.85rem; margin-top:28px;">Popular Kashi Tour Package Options',
            1,
        )
    open("kashi-tour-package.html", "w", encoding="utf-8").write(ktp)

    # 4. ayodhya-tour-package.html
    atp = open("ayodhya-tour-package.html", encoding="utf-8").read()
    atp_reps = [
        (
            "Book the official all-inclusive <strong>Ayodhya Tour Package 2026</strong> from ₹2,999. Experience priority Shri Ram Janmabhoomi VIP Sugam Darshan passes, visit Hanuman Garhi, Kanak Bhawan, Dashrath Mahal &amp; Saryu Ghat evening Aarti with verified hotels &amp; private AC cab.",
            "Book the all-inclusive <strong>Ayodhya Tour Package 2026–2027</strong> with verified 3★/4★ hotels, private AC cabs, and guided visits to Shri Ram Mandir, Hanuman Garhi, Kanak Bhawan, Dashrath Mahal &amp; Saryu Ghat evening Aarti (Complete Tour Packages Only).",
        ),
        (
            "How to book Ram Mandir VIP Sugam Darshan pass in Ayodhya?",
            "How does Kashi Dharshan organize the Ayodhya Ram Mandir family tour?",
        ),
        (
            "Get complete details on Shri Ram Janmabhoomi Mandir VIP passes, Hanuman Garhi, Kanak Bhawan, Saryu Aarti, and 1-day itinerary in our dedicated Ayodhya guide.",
            "Read complete details on Ram Mandir darshan timings, Hanuman Garhi, Kanak Bhawan, Saryu Aarti, elevator hotels, and multi-day family tour itineraries in our Ayodhya guide.",
        ),
    ]
    for o, n in atp_reps:
        atp = atp.replace(o, n)
    open("ayodhya-tour-package.html", "w", encoding="utf-8").write(atp)

    # 5. kashi-vishwanath-tour-package.html, varanasi-tour-package.html, mathura-vrindavan-tour-package.html
    for pkgf in ["kashi-vishwanath-tour-package.html", "varanasi-tour-package.html"]:
        p = open(pkgf, encoding="utf-8").read()
        p = p.replace(
            "Book official Kashi Vishwanath Tour Package 2026. Includes Sugam Darshan VIP pass, Mangla Aarti assistance, Annapurna Mandir &amp; AC cab. 4.9★ rated local agency.",
            "Book all-inclusive Kashi Vishwanath Tour Package 2027. Verified 3★/4★ hotels, private AC cab, Sarnath &amp; full family coordination.",
        )
        p = p.replace(
            "See how we arrange VIP Sugam Darshan, private boat seating at Dashashwamedh Ghat, and smooth transfers for your family.",
            "See how we coordinate comfortable 3★/4★ hotel stays, private AC Innova/Sedan transfers, and relaxed temple sightseeing for families.",
        )
        p = p.replace(
            "dedicated local pandit guide, VIP Sugam Darshan assistance, and private evening Ganga Aarti boat ride",
            "verified 3★/4★ hotel stay, daily breakfast, and dedicated local Varanasi tour coordinator",
        )
        open(pkgf, "w", encoding="utf-8").write(p)

    mvtp = open("mathura-vrindavan-tour-package.html", encoding="utf-8").read()
    mvtp = mvtp.replace(
        "Bankey Bihari VIP pass, Prem Mandir",
        "Bankey Bihari Temple darshan timings, Prem Mandir",
    )
    open("mathura-vrindavan-tour-package.html", "w", encoding="utf-8").write(mvtp)

    # 6. Clean all active OG / Twitter descriptions still mentioning "VIP pass" or "Sugam Darshan passes"
    og_clean_count = 0
    for f in active_html_files():
        txt = open(f, encoding="utf-8").read()
        orig = txt
        txt = txt.replace("Ram Mandir VIP pass booking", "Ram Mandir &amp; Ayodhya hotel+cab family tours")
        txt = txt.replace("Ram Janmabhoomi VIP pass", "verified 3★/4★ hotel stay")
        txt = txt.replace("Ram Mandir VIP pass", "verified hotel stay")
        txt = txt.replace("Sugam Darshan VIP pass", "private AC cab &amp; hotel stay")
        txt = txt.replace("Kashi Vishwanath VIP pass", "Kashi Vishwanath family tour")
        txt = txt.replace("Maa Vindhyavasini VIP pass", "Maa Vindhyavasini temple tour")
        txt = txt.replace("Bankey Bihari Temple VIP pass", "Bankey Bihari Temple darshan")
        txt = txt.replace("Garbha Griha VIP pass", "Shri Krishna Janmabhoomi tour")
        txt = txt.replace("VIP Sugam Darshan passes", "verified 3★/4★ hotels &amp; AC cabs")
        txt = txt.replace("private Ganga Aarti boat rides", "full guided Varanasi sightseeing")
        if txt != orig:
            open(f, "w", encoding="utf-8").write(txt)
            og_clean_count += 1

    print(f"Cleaned residual visible/OG/Twitter VIP pass leaks (global OG pass: {og_clean_count} files)")


def noindex_utility_pages_and_sync_sitemap():
    for uf in UTILITY_NOINDEX:
        if not os.path.exists(uf):
            continue
        s = open(uf, encoding="utf-8").read()
        if "noindex" not in s.lower():
            if '<meta name="robots"' in s.lower():
                s = re.sub(r'<meta\s+name="robots"\s+content="[^"]*"\s*/?>', '<meta name="robots" content="noindex, follow">', s, count=1, flags=re.I)
            else:
                s = s.replace("<head>", '<head>\n<meta name="robots" content="noindex, follow">', 1)
            open(uf, "w", encoding="utf-8").write(s)

    sm = open("sitemap.xml", encoding="utf-8").read()
    sm = re.sub(r"<lastmod>\d{4}-\d{2}-\d{2}</lastmod>", "<lastmod>2026-12-17</lastmod>", sm)
    for uf in UTILITY_NOINDEX:
        slug = uf[:-5]
        sm = re.sub(rf"\s*<url>\s*<loc>https://www\.kashidharshan\.com/{re.escape(slug)}</loc>.*?</url>", "", sm, flags=re.S)
    open("sitemap.xml", "w", encoding="utf-8").write(sm)
    print("Set noindex, follow on thankyou.html & feedback.html and updated sitemap.xml lastmod=2026-12-17")


def optimize_lcp_across_active_pages():
    logo_fixed = 0
    lcp_preloaded = 0

    for f in active_html_files():
        s = open(f, encoding="utf-8").read()
        orig = s

        # 1. Remove fetchpriority="high" from ALL brand-mark logos
        def fix_logo(m):
            tag = m.group(0)
            if "logo.webp" not in tag and "brand-mark" not in tag:
                return tag
            tag = re.sub(r'\s*fetchpriority="high"', "", tag, flags=re.I)
            return tag

        s = re.sub(r"<img\b[^>]*>", fix_logo, s, flags=re.I)
        # Also make footer logo loading="lazy"
        foot_idx = s.find("<footer")
        if foot_idx != -1:
            foot = s[foot_idx:]
            foot = re.sub(
                r'(<img\b[^>]*logo\.webp[^>]*)(>)',
                lambda mm: mm.group(1) + (' loading="lazy"' if 'loading=' not in mm.group(1).lower() else '') + mm.group(2),
                foot,
                flags=re.I,
            )
            s = s[:foot_idx] + foot

        # 2. Find first non-logo local content <img> src as LCP candidate
        imgs = list(re.finditer(r"<img\b([^>]*)>", s, re.I))
        lcp_match = None
        for im in imgs:
            attrs = im.group(1)
            if "logo" in attrs.lower():
                continue
            src_m = re.search(r'src="([^"]+)"', attrs, re.I)
            if src_m and not src_m.group(1).startswith("http"):
                lcp_match = (im, src_m.group(1))
                break

        if lcp_match:
            im_obj, lcp_src = lcp_match
            full_img = im_obj.group(0)
            new_img = re.sub(r'\s*loading="lazy"', "", full_img, flags=re.I)
            if 'fetchpriority="high"' not in new_img.lower():
                new_img = new_img[:-1] + ' fetchpriority="high">'
            if new_img != full_img:
                s = s[: im_obj.start()] + new_img + s[im_obj.end() :]

            if f'href="{lcp_src}"' not in s[: s.find("</head>")]:
                preload_tag = f'<link rel="preload" as="image" href="{lcp_src}" fetchpriority="high">\n</head>'
                s = s.replace("</head>", preload_tag, 1)
                lcp_preloaded += 1

        if s != orig:
            open(f, "w", encoding="utf-8").write(s)
            logo_fixed += 1

    print(f"Optimized LCP & logo priorities across {logo_fixed} active files ({lcp_preloaded} hero image preloads added)")


def enrich_thin_commercial_pages():
    # 1. Expand varanasi-ayodhya-senior-citizen-family-tour-package.html to 950+ words
    sc_path = "varanasi-ayodhya-senior-citizen-family-tour-package.html"
    sc = open(sc_path, encoding="utf-8").read()
    sc_extra = '''
    <h2 style="color: var(--maroon); font-family: var(--font-display); font-size: 1.65rem; margin-top: 28px;">3. Day-by-Day Gentle Senior-Citizen Schedule (5D/4N Recommended Plan)</h2>
    <p style="color: #374151; line-height: 1.7;">Unlike rushed group buses that force 04:00 AM checkouts and long midday walks, our private family packages follow a comfortable medical-safe rhythm with built-in afternoon hotel rest hours:</p>
    <div style="overflow-x: auto; margin: 16px 0 26px;">
      <table style="width: 100%; border-collapse: collapse; font-size: 0.95rem; text-align: left;">
        <thead>
          <tr style="background: #7f1d1d; color: #fff;">
            <th style="padding: 11px; border: 1px solid #e5e7eb;">Day</th>
            <th style="padding: 11px; border: 1px solid #e5e7eb;">Relaxed Morning (08:30–12:30)</th>
            <th style="padding: 11px; border: 1px solid #e5e7eb;">Afternoon Rest</th>
            <th style="padding: 11px; border: 1px solid #e5e7eb;">Comfortable Evening</th>
          </tr>
        </thead>
        <tbody>
          <tr style="background: #fffcf7;">
            <td style="padding: 11px; border: 1px solid #e5e7eb;"><strong>Day 1</strong></td>
            <td style="padding: 11px; border: 1px solid #e5e7eb;">Airport / Station pickup in AC Innova &amp; hotel check-in with elevator access.</td>
            <td style="padding: 11px; border: 1px solid #e5e7eb;">Fresh-up &amp; 2-hour room rest</td>
            <td style="padding: 11px; border: 1px solid #e5e7eb;">Ghat walk / Dashashwamedh evening atmosphere without rushed crowd standing.</td>
          </tr>
          <tr>
            <td style="padding: 11px; border: 1px solid #e5e7eb;"><strong>Day 2</strong></td>
            <td style="padding: 11px; border: 1px solid #e5e7eb;">Kashi Vishwanath Dham Corridor (E-Cart support from Gate 4), Maa Annapurna &amp; Kaal Bhairav.</td>
            <td style="padding: 11px; border: 1px solid #e5e7eb;">Hot lunch &amp; afternoon nap</td>
            <td style="padding: 11px; border: 1px solid #e5e7eb;">Easy-access Sankat Mochan Hanuman Mandir, Durga Kund &amp; BHU Birla Mandir.</td>
          </tr>
          <tr style="background: #fffcf7;">
            <td style="padding: 11px; border: 1px solid #e5e7eb;"><strong>Day 3</strong></td>
            <td style="padding: 11px; border: 1px solid #e5e7eb;">Relaxed Sarnath Stupa park visit (wheelchair-paved gardens), then smooth drive to Prayagraj Sangam.</td>
            <td style="padding: 11px; border: 1px solid #e5e7eb;">Highway tea &amp; comfort stops</td>
            <td style="padding: 11px; border: 1px solid #e5e7eb;">Evening highway arrival in Ayodhya Dham, check-in near Ram Path &amp; warm dinner.</td>
          </tr>
          <tr>
            <td style="padding: 11px; border: 1px solid #e5e7eb;"><strong>Day 4</strong></td>
            <td style="padding: 11px; border: 1px solid #e5e7eb;">Shri Ram Janmabhoomi darshan (wheelchair/golf-cart corridor route), Kanak Bhawan &amp; Dashrath Mahal.</td>
            <td style="padding: 11px; border: 1px solid #e5e7eb;">Mandatory 2.5-hour rest</td>
            <td style="padding: 11px; border: 1px solid #e5e7eb;">Sunset Saryu River Aarti seating at Ram Ki Paidi &amp; Nageshwarnath Mandir.</td>
          </tr>
          <tr style="background: #fffcf7;">
            <td style="padding: 11px; border: 1px solid #e5e7eb;"><strong>Day 5</strong></td>
            <td style="padding: 11px; border: 1px solid #e5e7eb;">Leisurely breakfast, Guptar Ghat &amp; Hanuman Garhi darshan (assisted paced stairs).</td>
            <td style="padding: 11px; border: 1px solid #e5e7eb;">On-time station/airport drop</td>
            <td style="padding: 11px; border: 1px solid #e5e7eb;">Drop at Ayodhya Airport (AYJ), Ayodhya Dham Station, or Varanasi VNS Airport.</td>
          </tr>
        </tbody>
      </table>
    </div>

    <h2 style="color: var(--maroon); font-family: var(--font-display); font-size: 1.65rem;">4. Recommended Hotel Zones &amp; Private AC Fleet for Parents</h2>
    <ul style="line-height: 1.85; color: #374151;">
      <li><strong>Best Varanasi Stay Zones for Elders:</strong> Cantt, Mall Road, and Sigra 3★/4★ hotels feature full-width lifts, wide lobbies, cab porch drop-offs (zero lane walking), and quiet dining halls — ideal compared to steep narrow steps of inner old-city guest houses.</li>
      <li><strong>Best Ayodhya Stay Zones:</strong> Verified hotels along Ram Path and near Nayaghat offer elevator access, vegetarian sattvic thalis, and fast access to battery cart drop points.</li>
      <li><strong>Vehicle Legroom Recommendation:</strong> For 2–4 elders, we recommend the <strong>Toyota Innova Crysta</strong> or <strong>Maruti Ertiga (AC)</strong> rather than compact sedans so knees stay relaxed during the ~4-hour Purvanchal / NH-330 highway drives.</li>
      <li><strong>What Is Included vs Excluded:</strong> Package quotes cover verified hotel rooms, daily breakfast, dedicated private AC car with driver/fuel/parking/tolls, and 24×7 coordinator guidance. Train/flight tickets, temple trust official locker/cart donations, and personal meals/pooja samagri remain extra.</li>
    </ul>

    <h2 style="color: var(--maroon); font-family: var(--font-display); font-size: 1.65rem;">5. Frequently Asked Questions (Senior Citizen Packages)</h2>
    <ul style="line-height: 1.8; color: #374151;">
      <li><strong>Can the itinerary be customized if parents walk slowly?</strong> Yes — every private family tour package adjusts temple start times, rest breaks, and optional Hanuman Garhi climb vs ground-level temples.</li>
      <li><strong>Do you sell standalone VIP darshan tickets or local airport taxis?</strong> No — Kashi Dharshan exclusively arranges complete multi-day Hotel + AC Cab Tour Packages.</li>
    </ul>
'''
    if "Day-by-Day Gentle Senior-Citizen Schedule" not in sc:
        sc = sc.replace(
            '<div style="background: var(--maroon); color: #fff; border-radius: 14px; padding: 30px;',
            sc_extra + '\n    <div style="background: var(--maroon); color: #fff; border-radius: 14px; padding: 30px;',
            1,
        )
        open(sc_path, "w", encoding="utf-8").write(sc)

    # 2. Expand blog-varanasi-ayodhya-maha-shivratri-magh-mela-2027-tour-package.html to 950+ words
    ms_path = "blog-varanasi-ayodhya-maha-shivratri-magh-mela-2027-tour-package.html"
    ms = open(ms_path, encoding="utf-8").read()
    ms_extra = '''
    <h2 style="color: var(--maroon); font-family: var(--font-display); font-size: 1.65rem; margin-top: 28px;">3. Verified 2027 Magh Mela &amp; Maha Shivratri Holy Calendar</h2>
    <p style="color: #374151; line-height: 1.7;">If your family wants to combine Holy Triveni Sangam Snan in Prayagraj with Shri Kashi Vishwanath Dham and Ayodhya Shri Ram Mandir in early 2027, these key dates witness the highest hotel demand across Uttar Pradesh:</p>
    <div style="overflow-x: auto; margin: 16px 0 24px;">
      <table style="width: 100%; border-collapse: collapse; font-size: 0.95rem; text-align: left;">
        <thead>
          <tr style="background: #7f1d1d; color: #fff;">
            <th style="padding: 11px; border: 1px solid #e5e7eb;">Sacred Occasion (2027)</th>
            <th style="padding: 11px; border: 1px solid #e5e7eb;">2027 Calendar Date</th>
            <th style="padding: 11px; border: 1px solid #e5e7eb;">Recommended Full Tour Package</th>
          </tr>
        </thead>
        <tbody>
          <tr style="background: #fffcf7;">
            <td style="padding: 11px; border: 1px solid #e5e7eb;"><strong>Makar Sankranti Snan (Magh Mela)</strong></td>
            <td style="padding: 11px; border: 1px solid #e5e7eb;">Friday, 15 January 2027</td>
            <td style="padding: 11px; border: 1px solid #e5e7eb;"><a href="ayodhya-prayagraj-varanasi-tour-package" style="color: #7f1d1d; font-weight: 700;">5D/4N 3-Dham Sacred Triangle →</a></td>
          </tr>
          <tr>
            <td style="padding: 11px; border: 1px solid #e5e7eb;"><strong>Ram Mandir Pratishtha Dwadashi</strong></td>
            <td style="padding: 11px; border: 1px solid #e5e7eb;">Tue 19 Jan &amp; Fri 22 Jan 2027</td>
            <td style="padding: 11px; border: 1px solid #e5e7eb;"><a href="ayodhya-varanasi-tour-package" style="color: #7f1d1d; font-weight: 700;">4D/3N Kashi + Ayodhya Package →</a></td>
          </tr>
          <tr style="background: #fffcf7;">
            <td style="padding: 11px; border: 1px solid #e5e7eb;"><strong>Mauni Amavasya Snan</strong></td>
            <td style="padding: 11px; border: 1px solid #e5e7eb;">Saturday, 6 February 2027</td>
            <td style="padding: 11px; border: 1px solid #e5e7eb;"><a href="prayagraj-tour-package" style="color: #7f1d1d; font-weight: 700;">Prayagraj &amp; Kashi Family Package →</a></td>
          </tr>
          <tr>
            <td style="padding: 11px; border: 1px solid #e5e7eb;"><strong>Basant Panchami &amp; Maghi Purnima</strong></td>
            <td style="padding: 11px; border: 1px solid #e5e7eb;">11 Feb &amp; 20 February 2027</td>
            <td style="padding: 11px; border: 1px solid #e5e7eb;"><a href="varanasi-ayodhya-senior-citizen-family-tour-package" style="color: #7f1d1d; font-weight: 700;">Senior Citizen Comfort Package →</a></td>
          </tr>
          <tr style="background: #fffcf7;">
            <td style="padding: 11px; border: 1px solid #e5e7eb;"><strong>Maha Shivratri 2027 in Kashi</strong></td>
            <td style="padding: 11px; border: 1px solid #e5e7eb;">Saturday, 6 March 2027</td>
            <td style="padding: 11px; border: 1px solid #e5e7eb;"><a href="kashi-tour-package" style="color: #7f1d1d; font-weight: 700;">3D/2N Complete Kashi Package →</a></td>
          </tr>
        </tbody>
      </table>
    </div>

    <h2 style="color: var(--maroon); font-family: var(--font-display); font-size: 1.65rem;">4. Why Pre-Book a Full Hotel + AC Cab Package for Q1 2027?</h2>
    <ul style="line-height: 1.85; color: #374151;">
      <li><strong>No Peak-Date Hotel Cancellations:</strong> Verified 3★/4★ hotels near Cantt, Sigra, and Ram Path sell out 30+ days ahead of Mauni Amavasya and Maha Shivratri; bundled bookings lock in room inventory upfront.</li>
      <li><strong>Highway Crowd Diversion Knowledge:</strong> During Snan days and Shivratri week, Varanasi Police &amp; Ayodhya Traffic Police apply four-wheeler barricading zones around Godowlia and Naya Ghat. Our local drivers route cleanly via Ring Road and authorized parking points.</li>
      <li><strong>Single Local Coordinator Support:</strong> One verified local Varanasi + Ayodhya operations team (+91 70119 60307, Office at Godowlia Crossing) manages stays, daily sightseeing timings, and senior citizen luggage coordination from arrival to departure.</li>
    </ul>
'''
    if "Verified 2027 Magh Mela &amp; Maha Shivratri Holy Calendar" not in ms:
        ms = ms.replace(
            '<div style="background: #f0fdf4; border: 2px solid #16a34a;',
            ms_extra + '\n    <div style="background: #f0fdf4; border: 2px solid #16a34a;',
            1,
        )
        open(ms_path, "w", encoding="utf-8").write(ms)

    # 3. Expand patna-to-ayodhya-tour-package.html cleanly inside </main>
    pa_path = "patna-to-ayodhya-tour-package.html"
    pa = open(pa_path, encoding="utf-8").read()
    pa_extra = '''
<section class="section" style="padding-top:16px;">
  <div class="container" style="max-width:960px;">
    <h2 style="color:var(--maroon); font-family:var(--font-display); font-size:1.75rem; margin-bottom:12px;">Patna to Ayodhya Route, Train &amp; All-Inclusive Hotel + Cab Guide (2027)</h2>
    <p style="color:#374151; line-height:1.75;">Families traveling from Patna, Muzaffarpur, Gaya, and across Bihar can comfortably plan a complete <strong>2-Day/1-Night Ayodhya Package</strong> or a <strong>4-Day/3-Night Patna – Kashi – Ayodhya Family Package</strong> with verified hotels and private AC vehicles.</p>
    <div style="display:grid; grid-template-columns:repeat(auto-fit, minmax(260px, 1fr)); gap:16px; margin:20px 0;">
      <div style="background:#fffcf7; border:1.5px solid #fed7aa; border-radius:10px; padding:16px;">
        <h3 style="color:var(--maroon); margin:0 0 8px 0; font-size:1.15rem;">🚆 Rail + Local Full Package</h3>
        <p style="margin:0; font-size:0.93rem; color:#374151; line-height:1.6;">Arrive at Ayodhya Dham Junction via Vande Bharat / Express trains from Patna (~6–7 hrs). Our coordinator greets your family at the station with verified AC hotel stay and full sightseeing car.</p>
      </div>
      <div style="background:#fffcf7; border:1.5px solid #fed7aa; border-radius:10px; padding:16px;">
        <h3 style="color:var(--maroon); margin:0 0 8px 0; font-size:1.15rem;">🚗 Private Highway Road Package</h3>
        <p style="margin:0; font-size:0.93rem; color:#374151; line-height:1.6;">Seamless AC Ertiga, Innova Crysta, or Tempo Traveller road itinerary via Buxar / Purvanchal Expressway (~370 km / 7–8 hrs) covering both Ayodhya and Varanasi temples.</p>
      </div>
      <div style="background:#fffcf7; border:1.5px solid #fed7aa; border-radius:10px; padding:16px;">
        <h3 style="color:var(--maroon); margin:0 0 8px 0; font-size:1.15rem;">🛕 Combined Bihar–UP Circuit</h3>
        <p style="margin:0; font-size:0.93rem; color:#374151; line-height:1.6;">Combine Ram Janmabhoomi Mandir, Hanuman Garhi, and Saryu Aarti with <a href="kashi-tour-package" style="color:#7f1d1d; font-weight:700;">Kashi Vishwanath (3D/2N)</a> and <a href="varanasi-ayodhya-senior-citizen-family-tour-package" style="color:#7f1d1d; font-weight:700;">Senior-Friendly Stays</a>.</p>
      </div>
    </div>
  </div>
</section>
'''
    if "Patna to Ayodhya Route, Train" not in pa:
        pa = pa.replace("<!-- Search Index Cloud", pa_extra + "\n<!-- Search Index Cloud", 1)
        if "Patna to Ayodhya Route, Train" not in pa:
            pa = pa.replace("</main>", pa_extra + "\n</main>", 1)
        open(pa_path, "w", encoding="utf-8").write(pa)

    print("Enriched senior-citizen package, 2027 Magh Mela/Shivratri guide, and Patna->Ayodhya package page")


if __name__ == "__main__":
    clean_residual_money_page_copy()
    noindex_utility_pages_and_sync_sitemap()
    optimize_lcp_across_active_pages()
    enrich_thin_commercial_pages()
    print("DEC 17 MASTER SEO / LCP / CONTENT DEPTH UPGRADE COMPLETE.")
