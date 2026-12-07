#!/usr/bin/env python3
"""
Dec 07, 2026 Full FAQ Coverage, Font CLS Fix, Hub Linking & Jan 2027 Ayodhya Anniversary Push:
1. Adds visible FAQ sections + exact FAQPage JSON-LD to the remaining 7 blogs (achieving 100% FAQPage schema coverage across all 54 active blogs!).
2. Upgrades destinations.html with internal links to all 8 city guides and missing multi-city circuit packages.
3. Boosts internal linking across remaining 1-link guides & circuit packages (chitrakoot, naimisharanya, vindhyachal, ayodhya-prayagraj, kashi-tour-package, ayodhya-same-day-tour).
4. Switches Google Fonts display=swap -> display=optional on 20 pages & adds og:type on stub.
5. Features new Jan 2027 Ram Mandir Pratishtha Dwadashi Guide on blog.html, index.html, sitemap.xml, rss.xml, llms.txt & dateModified (2026-12-07).
"""

import os
import re
import glob
import json
import html as html_mod
import xml.etree.ElementTree as ET

BASE_DIR = "/Users/rishabhjaiswal/.gemini/antigravity/scratch/kashidharshan"
TODAY_DATE = "2026-12-07"
TODAY_DATETIME = "2026-12-07T19:00:00+05:30"
TODAY_RSS_DATE = "Mon, 07 Dec 2026 19:00:00 +0530"

NEW_BLOG_SLUG = "blog-ayodhya-ram-mandir-pratishtha-dwadashi-january-2027-guide"
NEW_BLOG_URL = f"https://www.kashidharshan.com/{NEW_BLOG_SLUG}"

REMAINING_BLOG_FAQS = {
    "blog-ayodhya-to-varanasi-taxi-fare-cab-booking.html": [
        ("How far is Varanasi from Ayodhya by road and how long does a cab take?", "Ayodhya to Varanasi is approximately 205 to 220 km via the Purvanchal Expressway / Jaunpur route, taking around 4 to 4.5 hours in a comfortable private AC Sedan or SUV."),
        ("Which vehicle options are available for Ayodhya to Varanasi taxi transfers?", "We offer AC Sedans (Dzire/Etios for up to 4 guests), Compact SUVs (Maruti Ertiga for 6 guests), Luxury Innova Crysta (7 guests), and 12/17-seater Tempo Travellers for pilgrim groups."),
        ("Can we include stops or hotel pickup from Ram Path in Ayodhya to Godowlia in Varanasi?", "Yes, all transfers include doorstep pickup from your Ayodhya hotel or station and direct drop as close to Kashi Vishwanath / Godowlia as local traffic zones allow.")
    ],
    "blog-chitrakoot-ram-vanvas-tour-guide.html": [
        ("How many days are needed to cover Chitrakoot Dham comfortably?", "1 full day (from early morning to evening Mandakini Aarti) or 2 Days / 1 Night is ideal to cover Kamadgiri Parikrama, Ram Ghat, Gupt Godavari, Hanuman Dhara, Sphatik Shila, and Janaki Kund."),
        ("How long is the Kamadgiri Parikrama walking circuit in Chitrakoot?", "The sacred Kamadgiri Parikrama is about 5 km long on a clean paved path and takes 1.5 to 2 hours on foot."),
        ("Can Chitrakoot be combined with Prayagraj, Ayodhya, and Varanasi?", "Yes! Chitrakoot lies 130 km (3 hours) from Prayagraj and forms part of our 6-Day Ayodhya–Prayagraj–Chitrakoot–Varanasi and 8-Day Ramayana Circuit tour packages.")
    ],
    "blog-naimisharanya-chakra-tirth-guide.html": [
        ("What is the distance from Lucknow to Naimisharanya and travel time?", "Naimisharanya (Neemsar) is located around 95 km from Lucknow, taking roughly 2 to 2.5 hours by private AC cab."),
        ("Which temples should be visited during a Naimisharanya pilgrimage?", "Devotees visit the sacred Chakra Tirth Kunda, Maa Lalita Devi Shaktipeeth, Vyas Gaddi, Soot Gaddi, Dadhichi Kund, Hanuman Garhi, and Pandav Qila."),
        ("Are senior citizens comfortable doing a 1-day Naimisharanya tour from Lucknow or Ayodhya?", "Yes, temple sites in Naimisharanya are close to each other with flat walking access and direct car parking nearby.")
    ],
    "blog-prayagraj-sangam-tour-guide.html": [
        ("How do pilgrims take a boat ride to Triveni Sangam in Prayagraj?", "Boats depart from Sangam Ghat (near Allahabad Fort / Qila Ghat) directly to the mid-river confluence where the green Yamuna meets the muddy-gold Ganga. Both private wooden rowboats and motorboats are available."),
        ("What are the best timings to visit Triveni Sangam and Lete Hue Hanuman Mandir?", "Early morning (06:00 AM – 09:30 AM) offers serene sunrise views and fewer crowds at Sangam and Lete Hanuman Mandir, followed by Akshayavat and Anand Bhawan."),
        ("Can we visit Prayagraj as a same-day trip from Varanasi or Ayodhya?", "Yes, Prayagraj is just 2.5 hours (125 km) from Varanasi and 3.5 hours (165 km) from Ayodhya, making same-day roundtrips or multi-city transfers effortless.")
    ],
    "blog-varanasi-dev-deepawali-boat-booking-guide.html": [
        ("When is Dev Deepawali celebrated in Varanasi?", "Dev Deepawali falls every year on Kartik Purnima (15 days after Diwali), when over 12 lakh earthen diyas illuminate all 84 ghats of Varanasi."),
        ("Why should Dev Deepawali boat rides be pre-booked weeks in advance?", "Strict police crowd zones, boat capacity regulations, and high demand mean on-spot boats are rarely available on Kartik Purnima. Pre-booking guarantees reserved seating with safety jackets."),
        ("Which boat type is best for families watching Dev Deepawali Ganga Aarti?", "Covered wooden Bajras and licensed motorboats with life jackets and elevated deck views offer the safest, unobstructed experience for families and elderly devotees.")
    ],
    "blog-varanasi-kashi-vishwanath-vip-darshan-guide.html": [
        ("What is the official Kashi Vishwanath VIP Sugam Darshan fee in 2026?", "The official Shri Kashi Vishwanath Temple Trust fee for Sugam Darshan is ₹300 per person on normal days and ₹500–₹750 on high-rush festivals and Mondays."),
        ("Which gate should Sugam Darshan pass holders report to?", "Sugam Darshan ticket holders enter primarily via Gate No. 4 (Chhatta Dwar / Godowlia side) or Gate No. 2 (Saraswati Gate) after a quick security & Aadhaar ID verification."),
        ("Are mobile phones and smartwatches allowed inside Kashi Vishwanath Mandir?", "No. Mobile phones, cameras, smartwatches, and leather belts must be deposited at official corridor help-desk lockers near the entry gates before entering the temple.")
    ],
    "blog-vindhyachal-trikon-parikrama-guide.html": [
        ("What are the 3 temples in Vindhyachal Trikon Parikrama?", "The 14-km sacred Trikon Parikrama links Maa Vindhyavasini Devi (Mahalakshmi), Maa Kali Khoh (Mahakali), and Maa Ashtabhuja Devi (Mahasaraswati)."),
        ("How far is Vindhyachal Dham from Varanasi and how long does Darshan take?", "Vindhyachal (Mirzapur) is 65 km from Varanasi (around 1.5 hours by cab). A complete darshan plus Trikon Parikrama takes 4 to 5 hours comfortably."),
        ("Is ropeway service available for Ashtabhuja and Kali Khoh hill temples?", "Yes, passenger ropeway cable cars operate cleanly between Kali Khoh and Ashtabhuja hills, making it ideal for senior citizens.")
    ]
}

def add_faqs_to_remaining_7_blogs():
    count = 0
    for fn, qa_list in REMAINING_BLOG_FAQS.items():
        fp = os.path.join(BASE_DIR, fn)
        with open(fp, "r", encoding="utf-8") as f:
            c = f.read()
        if '"FAQPage"' in c:
            continue

        faq_entities = []
        faq_details = []
        for idx, (q, a) in enumerate(qa_list):
            faq_entities.append({
                "@type": "Question",
                "name": q,
                "acceptedAnswer": {"@type": "Answer", "text": a}
            })
            open_attr = " open" if idx == 0 else ""
            faq_details.append(f'        <details class="faq"{open_attr} style="background:#fff; border:1px solid #e5d5bc; border-radius:10px; padding:14px 18px; margin-bottom:12px;"><summary style="font-weight:700; color:var(--maroon); cursor:pointer;">{html_mod.escape(q)}</summary><div style="margin-top:10px; color:var(--ink-2); line-height:1.65;">{html_mod.escape(a)}</div></details>')

        faq_html = f"""
<section class="section" style="padding-top:16px; padding-bottom:20px;">
  <div class="container" style="max-width:920px;">
    <h2 id="faq" style="color:var(--maroon); font-family:var(--font-display); font-size:1.55rem; margin-bottom:16px;">❓ Frequently Asked Questions</h2>
{chr(10).join(faq_details)}
  </div>
</section>
"""
        faq_schema = {
            "@context": "https://schema.org",
            "@type": "FAQPage",
            "mainEntity": faq_entities
        }
        schema_tag = f'<script type="application/ld+json">\n{json.dumps(faq_schema, indent=2, ensure_ascii=False)}\n</script>'
        c = c.replace("</head>", schema_tag + "\n</head>", 1)

        # Insert visible FAQ block before Search Index Cloud, post-cta, or footer
        if "<!-- Search Index Cloud" in c:
            c = c.replace("<!-- Search Index Cloud", faq_html + "\n<!-- Search Index Cloud", 1)
        elif '<div class="post">' in c:
            c = c.replace('<div class="post">', faq_html + '\n<div class="post">', 1)
        elif "<footer" in c:
            c = c.replace("<footer", faq_html + "\n<footer", 1)

        with open(fp, "w", encoding="utf-8") as f:
            f.write(c)
        count += 1
        print(f"✅ Added visible FAQs & FAQPage schema to {fn}")
    print(f"Total remaining blogs upgraded: {count}")

def upgrade_destinations_and_internal_links():
    # 1. destinations.html: add Complete Travel Guides & Sacred Circuit Directory
    dest_fp = os.path.join(BASE_DIR, "destinations.html")
    with open(dest_fp, "r", encoding="utf-8") as f:
        d = f.read()

    if "prayagraj-guide" not in d:
        guide_directory = """
<section class="section" style="background:#fffcf7; border-top:1px solid var(--line-soft); border-bottom:1px solid var(--line-soft); padding:40px 16px;">
  <div class="container" style="max-width:1050px; margin:0 auto;">
    <h2 style="color:var(--maroon); font-family:var(--font-display); margin-bottom:12px;">📖 Complete City Travel Guides &amp; Multi-City Circuits</h2>
    <p style="color:var(--ink-2); margin-bottom:18px;">Explore detailed temple timings, darshan passes, distance charts, and combined UP pilgrimage packages:</p>
    <div style="display:grid; grid-template-columns:repeat(auto-fit, minmax(220px, 1fr)); gap:12px; font-size:0.95rem;">
      <a href="varanasi-guide" style="padding:12px; background:#fff; border:1px solid #e5d5bc; border-radius:10px; color:var(--maroon); font-weight:700; text-decoration:none;">🔱 Varanasi Travel Guide</a>
      <a href="ayodhya-guide" style="padding:12px; background:#fff; border:1px solid #e5d5bc; border-radius:10px; color:var(--maroon); font-weight:700; text-decoration:none;">🚩 Ayodhya Dham Travel Guide</a>
      <a href="prayagraj-guide" style="padding:12px; background:#fff; border:1px solid #e5d5bc; border-radius:10px; color:var(--maroon); font-weight:700; text-decoration:none;">🌊 Prayagraj Sangam Guide</a>
      <a href="chitrakoot-guide" style="padding:12px; background:#fff; border:1px solid #e5d5bc; border-radius:10px; color:var(--maroon); font-weight:700; text-decoration:none;">⛰️ Chitrakoot Dham Guide</a>
      <a href="mathura-guide" style="padding:12px; background:#fff; border:1px solid #e5d5bc; border-radius:10px; color:var(--maroon); font-weight:700; text-decoration:none;">🦚 Mathura City Guide</a>
      <a href="vrindavan-guide" style="padding:12px; background:#fff; border:1px solid #e5d5bc; border-radius:10px; color:var(--maroon); font-weight:700; text-decoration:none;">🪷 Vrindavan Darshan Guide</a>
      <a href="naimisharanya-guide" style="padding:12px; background:#fff; border:1px solid #e5d5bc; border-radius:10px; color:var(--maroon); font-weight:700; text-decoration:none;">☸️ Naimisharanya Tirth Guide</a>
      <a href="vindhyachal-guide" style="padding:12px; background:#fff; border:1px solid #e5d5bc; border-radius:10px; color:var(--maroon); font-weight:700; text-decoration:none;">🌺 Vindhyachal Shaktipeeth Guide</a>
      <a href="ayodhya-prayagraj-tour-package" style="padding:12px; background:#fff8f0; border:1px solid #fed7aa; border-radius:10px; color:#92400e; font-weight:700; text-decoration:none;">🛕 Ayodhya &amp; Prayagraj Tour</a>
      <a href="ayodhya-prayagraj-varanasi-tour-package" style="padding:12px; background:#fff8f0; border:1px solid #fed7aa; border-radius:10px; color:#92400e; font-weight:700; text-decoration:none;">✨ 3-Dham Kashi-Prayag-Ayodhya</a>
      <a href="full-ramayana-circuit-tour-package" style="padding:12px; background:#fff8f0; border:1px solid #fed7aa; border-radius:10px; color:#92400e; font-weight:700; text-decoration:none;">🚩 8-Day Full Ramayana Circuit</a>
      <a href="mathura-vrindavan-tour-package" style="padding:12px; background:#fff8f0; border:1px solid #fed7aa; border-radius:10px; color:#92400e; font-weight:700; text-decoration:none;">🌸 Mathura Vrindavan 3-Day Tour</a>
    </div>
  </div>
</section>
"""
        if "<footer" in d:
            d = d.replace("<footer", guide_directory + "\n<footer", 1)
            with open(dest_fp, "w", encoding="utf-8") as f:
                f.write(d)
            print("✅ Upgraded destinations.html with all 8 City Guides & 4 Circuit links")

    # 2. Add contextual cross-links to chitrakoot-guide, naimisharanya-guide, vindhyachal-guide, kashi-tour-package, ayodhya-prayagraj-tour-package
    extra_links = {
        "chitrakoot-guide.html": """
<section class="section" style="padding-top:10px;"><div class="container" style="max-width:980px;"><div style="background:#fffcf7; border:1.5px solid #e5d5bc; border-radius:14px; padding:22px 24px;">
<h3 style="color:var(--maroon); margin-top:0; margin-bottom:10px;">⛰️ Chitrakoot Tour Packages &amp; Ram Vanvas Guides</h3>
<div style="display:flex; flex-wrap:wrap; gap:10px 18px; font-size:0.92rem;">
<a href="chitrakoot-tour-package" style="color:var(--maroon); font-weight:700;">Chitrakoot Tour Package 2026</a>
<a href="blog-chitrakoot-ram-vanvas-tour-guide" style="color:var(--maroon); font-weight:700;">Chitrakoot Ram Vanvas Circuit Guide</a>
<a href="ayodhya-prayagraj-chitrakoot-varanasi-tour-package" style="color:var(--maroon); font-weight:700;">4-City Ayodhya Prayagraj Chitrakoot Varanasi Tour</a>
<a href="full-ramayana-circuit-tour-package" style="color:var(--saffron-deep); font-weight:700;">Full 8-Day Ramayana Circuit</a>
</div></div></div></section>
""",
        "naimisharanya-guide.html": """
<section class="section" style="padding-top:10px;"><div class="container" style="max-width:980px;"><div style="background:#fffcf7; border:1.5px solid #e5d5bc; border-radius:14px; padding:22px 24px;">
<h3 style="color:var(--maroon); margin-top:0; margin-bottom:10px;">☸️ Naimisharanya Packages &amp; Chakra Tirth Guides</h3>
<div style="display:flex; flex-wrap:wrap; gap:10px 18px; font-size:0.92rem;">
<a href="naimisharanya-tour-package" style="color:var(--maroon); font-weight:700;">Naimisharanya Tour Package 2026</a>
<a href="blog-naimisharanya-chakra-tirth-guide" style="color:var(--maroon); font-weight:700;">Chakra Tirth &amp; 88,000 Rishi Tapasthali Guide</a>
<a href="ayodhya-tour-package" style="color:var(--maroon); font-weight:700;">Combine with Ayodhya Tour</a>
<a href="full-ramayana-circuit-tour-package" style="color:var(--saffron-deep); font-weight:700;">8-Day Ramayana Circuit Tour</a>
</div></div></div></section>
""",
        "vindhyachal-guide.html": """
<section class="section" style="padding-top:10px;"><div class="container" style="max-width:980px;"><div style="background:#fffcf7; border:1.5px solid #e5d5bc; border-radius:14px; padding:22px 24px;">
<h3 style="color:var(--maroon); margin-top:0; margin-bottom:10px;">🌺 Vindhyachal Packages &amp; Trikon Parikrama Guide</h3>
<div style="display:flex; flex-wrap:wrap; gap:10px 18px; font-size:0.92rem;">
<a href="vindhyachal-tour-package" style="color:var(--maroon); font-weight:700;">Vindhyachal Tour Package 2026</a>
<a href="blog-vindhyachal-trikon-parikrama-guide" style="color:var(--maroon); font-weight:700;">Trikon Parikrama &amp; Ropeway Guide</a>
<a href="varanasi-tour-package" style="color:var(--maroon); font-weight:700;">Combine with Varanasi Kashi Darshan</a>
<a href="prayagraj-tour-package" style="color:var(--saffron-deep); font-weight:700;">Combine with Prayagraj Sangam</a>
</div></div></div></section>
""",
        "kashi-tour-package.html": """
<section class="section" style="padding-top:10px; padding-bottom:24px;"><div class="container" style="max-width:1050px;"><div style="background:#fffcf7; border:1.5px solid #e5d5bc; border-radius:14px; padding:22px 24px;">
<h3 style="color:var(--maroon); margin-top:0; margin-bottom:10px;">🔱 Essential Kashi Darshan Guides &amp; Connected Tours</h3>
<div style="display:flex; flex-wrap:wrap; gap:10px 18px; font-size:0.92rem;">
<a href="varanasi-same-day-tour-package" style="color:var(--maroon); font-weight:700;">1-Day Same Day Kashi Tour</a>
<a href="kashi-vishwanath-sugam-darshan-vip-pass" style="color:var(--maroon); font-weight:700;">VIP Sugam Darshan Pass</a>
<a href="blog-kashi-vishwanath-vip-pass-booking-online" style="color:var(--maroon); font-weight:700;">Online VIP Pass Steps</a>
<a href="blog-kashi-vishwanath-vip-pass-online-booking-price-guide" style="color:var(--maroon); font-weight:700;">VIP Pass Price Guide</a>
<a href="blog-varanasi-ganga-aarti-vip-boat-booking" style="color:var(--maroon); font-weight:700;">Ganga Aarti VIP Boat Guide</a>
<a href="blog-varanasi-to-gaya-pind-daan-tour-guide" style="color:var(--maroon); font-weight:700;">Varanasi to Gaya Pind Daan Guide</a>
<a href="blog-ayodhya-ram-mandir-pratishtha-dwadashi-january-2027-guide" style="color:var(--saffron-deep); font-weight:700;">Ayodhya Jan 2027 Yatra Guide</a>
</div></div></div></section>
""",
        "ayodhya-same-day-tour.html": """
<section class="section" style="padding-top:0; padding-bottom:24px;"><div class="container" style="max-width:980px;"><div style="background:#fffcf7; border:1.5px solid #e5d5bc; border-radius:14px; padding:22px 24px;">
<h3 style="color:var(--maroon); margin-top:0; margin-bottom:10px;">🚩 Related Ayodhya &amp; Transfer Guides</h3>
<div style="display:flex; flex-wrap:wrap; gap:10px 18px; font-size:0.92rem;">
<a href="blog-ayodhya-same-day-tour-itinerary" style="color:var(--maroon); font-weight:700;">Same Day Ayodhya Itinerary Breakdown</a>
<a href="blog-ayodhya-ram-mandir-pratishtha-dwadashi-january-2027-guide" style="color:var(--maroon); font-weight:700;">Jan 2027 Pratishtha Dwadashi Guide</a>
<a href="blog-ayodhya-to-varanasi-taxi-fare-cab-booking" style="color:var(--maroon); font-weight:700;">Ayodhya to Varanasi Cab Fare</a>
<a href="blog-ayodhya-to-prayagraj-distance-travel-guide" style="color:var(--maroon); font-weight:700;">Ayodhya to Prayagraj Travel Guide</a>
<a href="ayodhya-prayagraj-tour-package" style="color:var(--saffron-deep); font-weight:700;">Ayodhya + Prayagraj 3-Day Tour</a>
</div></div></div></section>
"""
    }
    for fn, blk in extra_links.items():
        fp = os.path.join(BASE_DIR, fn)
        with open(fp, "r", encoding="utf-8") as f:
            c = f.read()
        if "Essential Kashi Darshan Guides" in c or "Related Ayodhya &amp; Transfer" in c or "Chitrakoot Tour Packages" in c or "Naimisharanya Packages" in c or "Vindhyachal Packages" in c:
            continue
        if "<!-- Search Index Cloud" in c:
            c = c.replace("<!-- Search Index Cloud", blk + "\n<!-- Search Index Cloud", 1)
        elif "<footer" in c:
            c = c.replace("<footer", blk + "\n<footer", 1)
        with open(fp, "w", encoding="utf-8") as f:
            f.write(c)
        print(f"✅ Added cross-links in {fn}")

def fix_fonts_and_stub():
    cnt = 0
    for fp in sorted(glob.glob(os.path.join(BASE_DIR, "*.html"))):
        fn = os.path.basename(fp)
        if fn.startswith("google"):
            continue
        with open(fp, "r", encoding="utf-8", errors="ignore") as f:
            c = f.read()
        orig = c
        c = c.replace("fonts.googleapis.com/css2?family=Marcellus&family=Cormorant+Garamond:wght@400;600;700&family=Mukta:wght@400;600;700&display=swap",
                      "fonts.googleapis.com/css2?family=Marcellus&family=Cormorant+Garamond:wght@400;600;700&family=Mukta:wght@400;600;700&display=optional")
        c = re.sub(r'(https://fonts\.googleapis\.com/css2\?[^"\']+)&display=swap', r'\1&display=optional', c)
        if fn == "blog-varanasi-local-sightseeing-tour-package.html" and 'og:type' not in c:
            c = c.replace('<meta property="og:title"', '<meta property="og:type" content="website">\n<meta property="og:title"', 1)
        if c != orig:
            with open(fp, "w", encoding="utf-8") as f:
                f.write(c)
            cnt += 1
    print(f"✅ Switched Google Fonts to display=optional & fixed stub og:type across {cnt} files")

def integrate_new_jan2027_guide():
    # 1. blog.html
    bp = os.path.join(BASE_DIR, "blog.html")
    with open(bp, "r", encoding="utf-8") as f:
        b = f.read()
    if NEW_BLOG_SLUG not in b:
        card = """      <!-- AYODHYA RAM MANDIR PRATISHTHA DWADASHI JAN 2027 -->
      <article class="card blog-card reveal" style="border: 2.5px solid #b45309; background: #fffcf7;">
        <a href="blog-ayodhya-ram-mandir-pratishtha-dwadashi-january-2027-guide" class="bc-img"><img width="800" height="468" src="assets/destinations/ram-mandir.webp" alt="Ayodhya Ram Mandir Pratishtha Dwadashi 2027 Dates &amp; VIP Pass" loading="lazy" decoding="async"></a>
        <div class="bc-body">
          <span class="bc-meta" style="color:#b45309; font-weight:800;">🚩 JAN 2027 SPECIAL · 19 &amp; 22 Jan · 5 min read</span>
          <h3><a href="blog-ayodhya-ram-mandir-pratishtha-dwadashi-january-2027-guide">Ram Mandir Pratishtha Dwadashi 2027: Dates &amp; VIP Pass</a></h3>
          <p>Official 19 Jan Panchang tithi &amp; 22 Jan 3rd Anniversary guide, Sugam VIP slots, heated hotels &amp; Magh Mela 3-Dham cab tours.</p>
          <a class="link-arrow bc-foot" href="blog-ayodhya-ram-mandir-pratishtha-dwadashi-january-2027-guide" style="color:#b45309; font-weight:700;">Read Anniversary Guide <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M5 12h14M13 6l6 6-6 6"/></svg></a>
        </div>
      </article>
"""
        b = b.replace('<div class="blog-grid">\n', '<div class="blog-grid">\n' + card, 1)
        with open(bp, "w", encoding="utf-8") as f:
            f.write(b)
        print(f"✅ Added {NEW_BLOG_SLUG} to blog.html")

    # 2. index.html: replace outdated Ayodhya Deepotsav 2026 card with Jan 2027 Ram Mandir Pratishtha Dwadashi card
    idx_fp = os.path.join(BASE_DIR, "index.html")
    with open(idx_fp, "r", encoding="utf-8") as f:
        idx = f.read()
    old_deepotsav = r'<!-- 3\. AYODHYA DEEPOTSAV & KASHI DEV DEEPAWALI -->\s*<article class="card blog-card reveal"[^>]*>.*?</article>'
    new_idx_card = """<!-- 3. AYODHYA RAM MANDIR JAN 2027 PRATISHTHA DWADASHI -->
      <article class="card blog-card reveal" style="border: 2px solid #b45309; background: #fffcf7;">
        <a href="blog-ayodhya-ram-mandir-pratishtha-dwadashi-january-2027-guide" class="bc-img"><img width="800" height="468" src="assets/destinations/ram-mandir.webp" alt="Ayodhya Ram Mandir Pratishtha Dwadashi January 2027" loading="lazy" decoding="async"></a>
        <div class="bc-body">
          <span class="bc-meta" style="color:#b45309; font-weight:800;">🚩 Jan 2027 · 3rd Anniversary</span>
          <h3><a href="blog-ayodhya-ram-mandir-pratishtha-dwadashi-january-2027-guide">Ayodhya Ram Mandir Pratishtha Dwadashi 2027 Guide</a></h3>
          <p>19 Jan Panchang tithi &amp; 22 Jan anniversary schedule, VIP Sugam passes &amp; combined Magh Mela + Kashi cab tours.</p>
          <a class="link-arrow bc-foot" href="blog-ayodhya-ram-mandir-pratishtha-dwadashi-january-2027-guide" style="color:#b45309; font-weight:700;">Read Anniversary Guide <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M5 12h14M13 6l6 6-6 6"/></svg></a>
        </div>
      </article>"""
    if NEW_BLOG_SLUG not in idx:
        idx = re.sub(old_deepotsav, new_idx_card, idx, count=1, flags=re.S)
        with open(idx_fp, "w", encoding="utf-8") as f:
            f.write(idx)
        print("✅ Updated index.html Latest Insights with Jan 2027 Ayodhya Anniversary Guide")

    # 3. sitemap.xml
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
            if u not in seen:
                seen.add(u)
                urls.append((u, cf.text.strip() if cf is not None and cf.text else "weekly", prio.text.strip() if prio is not None and prio.text else "0.8"))
    if NEW_BLOG_URL not in seen:
        urls.append((NEW_BLOG_URL, "daily", "0.9"))
    lines = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for u, cf, prio in sorted(urls, key=lambda x: (0 if x[0] == "https://www.kashidharshan.com/" else 1, x[0])):
        lines.extend(["  <url>", f"    <loc>{u}</loc>", f"    <lastmod>{TODAY_DATE}</lastmod>", f"    <changefreq>{cf}</changefreq>", f"    <priority>{prio}</priority>", "  </url>"])
    lines.append("</urlset>\n")
    with open(sm_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    print(f"✅ Updated sitemap.xml with {len(urls)} URLs at lastmod {TODAY_DATE}")

    # 4. rss.xml
    rss_path = os.path.join(BASE_DIR, "rss.xml")
    with open(rss_path, "r", encoding="utf-8") as f:
        rss = f.read()
    rss = re.sub(r'<lastBuildDate>.*?</lastBuildDate>', f'<lastBuildDate>{TODAY_RSS_DATE}</lastBuildDate>', rss)
    if NEW_BLOG_URL not in rss:
        item = f"""    <item>
      <title>Ayodhya Ram Mandir Pratishtha Dwadashi 2027: Dates, VIP Darshan &amp; Tour Guide</title>
      <link>{NEW_BLOG_URL}</link>
      <guid>{NEW_BLOG_URL}</guid>
      <description>Official Jan 2027 Ayodhya Ram Mandir Pratishtha Dwadashi (19 Jan) &amp; 3rd Anniversary (22 Jan) VIP pass slots, heated hotels &amp; cab packages.</description>
      <pubDate>{TODAY_RSS_DATE}</pubDate>
    </item>"""
        rss = re.sub(r'(<atom:link[^>]+/>)', r'\1\n' + item, rss, count=1)
    with open(rss_path, "w", encoding="utf-8") as f:
        f.write(rss)
    print(f"✅ Updated rss.xml to {TODAY_RSS_DATE}")

    # 5. llms.txt
    llms_path = os.path.join(BASE_DIR, "llms.txt")
    with open(llms_path, "r", encoding="utf-8") as f:
        llms = f.read()
    entry = f"- [Ayodhya Ram Mandir Pratishtha Dwadashi 2027 Guide]({NEW_BLOG_URL}): Complete January 2027 Ayodhya pilgrimage guide for Pratishtha Dwadashi (Tuesday, 19 Jan 2027) and 3rd Anniversary (22 Jan 2027), covering Ram Mandir Sugam VIP darshan, Saryu Aarti, and combined Prayagraj Magh Mela + Kashi cab tours.\n"
    if NEW_BLOG_URL not in llms:
        llms = llms.replace("## Logistical Travel Guides, Aarti Timings & Festival Insights\n\n", "## Logistical Travel Guides, Aarti Timings & Festival Insights\n\n" + entry, 1)
        with open(llms_path, "w", encoding="utf-8") as f:
            f.write(llms)
        print("✅ Updated llms.txt with Jan 2027 Ayodhya Anniversary Guide")

    # 6. dateModified across all HTML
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
    print(f"✅ Synced schema dateModified to {TODAY_DATETIME} on {dm_cnt} HTML pages")

if __name__ == "__main__":
    print("🚀 Running Dec 07, 2026 Final Blog FAQ, CLS Font & Authority Polish...")
    add_faqs_to_remaining_7_blogs()
    upgrade_destinations_and_internal_links()
    fix_fonts_and_stub()
    integrate_new_jan2027_guide()
    print("✨ All Dec 07, 2026 upgrades complete!")
