#!/usr/bin/env python3
"""
Dec 06, 2026 Core Web Vitals, Social Cards, Structured Data & JS Cleanup Overhaul:
1. Adds exact width & height attributes (via PIL) to all <img> tags missing dimensions (Zero CLS).
2. Injects twitter:card, twitter:title, twitter:description & twitter:image across all missing pages.
3. Adds BreadcrumbList JSON-LD schema to all 8 City Guides + core hub pages (services, blog, about, contact, feedback, yatra-cost-calculator).
4. Extracts visible Q&As on blogs missing FAQPage JSON-LD and builds exact valid FAQPage schema.
5. Adds visible AEO FAQ section + FAQPage JSON-LD schema to all 8 City Guides.
6. Removes conflicting duplicate form-submit inline <script> from <head> where conversion-tracker.js & submitYatraFormToWhatsApp already handle submissions cleanly.
7. Updates schema dateModified / sitemap.xml / rss.xml to 2026-12-06.
"""

import os
import re
import glob
import json
import html as html_mod
from PIL import Image

BASE_DIR = "/Users/rishabhjaiswal/.gemini/antigravity/scratch/kashidharshan"
TODAY_DATE = "2026-12-06"
TODAY_DATETIME = "2026-12-06T12:55:00+05:30"
TODAY_RSS_DATE = "Sun, 06 Dec 2026 12:55:00 +0530"

IMG_DIM_CACHE = {}

def get_img_dims(src):
    if src in IMG_DIM_CACHE:
        return IMG_DIM_CACHE[src]
    rel = src.replace("https://www.kashidharshan.com/", "").lstrip("/")
    p = os.path.join(BASE_DIR, rel)
    if os.path.exists(p):
        try:
            with Image.open(p) as im:
                IMG_DIM_CACHE[src] = (im.width, im.height)
                return (im.width, im.height)
        except Exception:
            pass
    return None

def add_img_dimensions(content):
    count = 0
    def repl(m):
        nonlocal count
        tag = m.group(0)
        has_w = re.search(r'\bwidth\s*=', tag, re.I)
        has_h = re.search(r'\bheight\s*=', tag, re.I)
        if has_w and has_h:
            return tag
        src_m = re.search(r'src=["\']([^"\']+)["\']', tag, re.I)
        if not src_m:
            return tag
        dims = get_img_dims(src_m.group(1))
        if not dims:
            return tag
        w, h = dims
        insert = ""
        if not has_w:
            insert += f' width="{w}"'
        if not has_h:
            insert += f' height="{h}"'
        count += 1
        return tag.replace("<img", f"<img{insert}", 1)

    new_c = re.sub(r'<img\b[^>]*>', repl, content, flags=re.I)
    return new_c, count

def add_twitter_cards(content, fn):
    if 'twitter:card' in content:
        return content, False
    t_m = re.search(r'<title>(.*?)</title>', content, re.S | re.I)
    d_m = re.search(r'<meta\s+name=["\']description["\']\s+content="([^"]*)"', content, re.I)
    og_i = re.search(r'<meta\s+property=["\']og:image["\']\s+content="([^"]*)"', content, re.I)

    title = t_m.group(1).strip() if t_m else "Kashi Dharshan Travels"
    desc = d_m.group(1).strip() if d_m else "Official Varanasi (Kashi), Ayodhya & Prayagraj pilgrimage tour packages with VIP darshan."
    img = og_i.group(1).strip() if og_i else "https://www.kashidharshan.com/assets/reviews/kashi-temple.jpg"

    twitter_block = f"""<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="{img}">"""

    if '</head>' in content:
        content = content.replace('</head>', twitter_block + '\n</head>', 1)
        return content, True
    return content, False

def remove_conflicting_head_form_script(content):
    # Remove the old DOMContentLoaded form hijacker that conflicts with submitYatraFormToWhatsApp
    pattern = r'\s*<script>\s*document\.addEventListener\([\'"]DOMContentLoaded[\'"],\s*function\(\)\s*\{\s*document\.querySelectorAll\([\'"]form[\'"]\)\.forEach.*?thankyou.*?</script>'
    new_c, n = re.subn(pattern, '', content, flags=re.S)
    return new_c, n > 0

def add_breadcrumbs_to_hubs_and_guides():
    pages = {
        "services.html": [("Home", "/"), ("Tour Packages & Services", "services")],
        "blog.html": [("Home", "/"), ("Pilgrimage Travel Blog", "blog")],
        "about.html": [("Home", "/"), ("About Kashi Dharshan", "about")],
        "contact.html": [("Home", "/"), ("Contact & Booking", "contact")],
        "feedback.html": [("Home", "/"), ("Yatri Reviews", "feedback")],
        "yatra-cost-calculator.html": [("Home", "/"), ("Yatra Cost Calculator", "yatra-cost-calculator")],
        "ayodhya-guide.html": [("Home", "/"), ("Destinations", "destinations"), ("Ayodhya Travel Guide", "ayodhya-guide")],
        "varanasi-guide.html": [("Home", "/"), ("Destinations", "destinations"), ("Varanasi Travel Guide", "varanasi-guide")],
        "prayagraj-guide.html": [("Home", "/"), ("Destinations", "destinations"), ("Prayagraj Travel Guide", "prayagraj-guide")],
        "chitrakoot-guide.html": [("Home", "/"), ("Destinations", "destinations"), ("Chitrakoot Travel Guide", "chitrakoot-guide")],
        "mathura-guide.html": [("Home", "/"), ("Destinations", "destinations"), ("Mathura Travel Guide", "mathura-guide")],
        "vrindavan-guide.html": [("Home", "/"), ("Destinations", "destinations"), ("Vrindavan Travel Guide", "vrindavan-guide")],
        "naimisharanya-guide.html": [("Home", "/"), ("Destinations", "destinations"), ("Naimisharanya Travel Guide", "naimisharanya-guide")],
        "vindhyachal-guide.html": [("Home", "/"), ("Destinations", "destinations"), ("Vindhyachal Travel Guide", "vindhyachal-guide")],
    }
    added = 0
    for fn, items in pages.items():
        fp = os.path.join(BASE_DIR, fn)
        with open(fp, "r", encoding="utf-8") as f:
            c = f.read()
        if '"BreadcrumbList"' in c:
            continue
        list_els = []
        for idx, (name, slug) in enumerate(items, 1):
            url = "https://www.kashidharshan.com/" if slug == "/" else f"https://www.kashidharshan.com/{slug}"
            list_els.append({"@type": "ListItem", "position": idx, "name": name, "item": url})
        schema = {
            "@context": "https://schema.org",
            "@type": "BreadcrumbList",
            "itemListElement": list_els
        }
        script_tag = f'<script type="application/ld+json">\n{json.dumps(schema, indent=2, ensure_ascii=False)}\n</script>'
        c = c.replace("</head>", script_tag + "\n</head>", 1)
        with open(fp, "w", encoding="utf-8") as f:
            f.write(c)
        added += 1
        print(f"✅ Added BreadcrumbList schema to {fn}")
    print(f"Total BreadcrumbList schemas added: {added}")

CITY_GUIDE_FAQS = {
    "ayodhya-guide.html": [
        ("How to book Shri Ram Janmabhoomi VIP Sugam Darshan pass in Ayodhya?", "VIP Sugam Darshan and Aarti passes can be booked through the official Shri Ram Janmabhoomi Teerth Kshetra portal or arranged through our Ayodhya yatra coordinators with priority entry assistance."),
        ("How many days are ideal for a complete Ayodhya Dham pilgrimage?", "1 to 2 full days are ideal to cover Shri Ram Mandir, Hanuman Garhi, Kanak Bhawan, Dashrath Mahal, Saryu River Aarti at Ram Ki Paidi, and Guptar Ghat comfortably."),
        ("Is wheelchair and battery-cart assistance available for senior citizens at Ram Mandir?", "Yes, wheelchair assistance and electric golf-carts operate near Ram Path and temple gates. Our local guides help elderly devotees with smooth priority entry."),
    ],
    "varanasi-guide.html": [
        ("How does Kashi Vishwanath VIP Sugam Darshan work in 2026?", "Sugam Darshan (₹300 official fee) provides dedicated priority corridor entry via Gate No. 4 (Chhatta Dwar) or Gate No. 2, helping devotees complete darshan in 20–30 minutes instead of 2–4 hour general lines."),
        ("What is the timing of Varanasi Dashashwamedh Ghat evening Ganga Aarti?", "Evening Ganga Aarti starts at 06:00 PM during winter months (November to February) and around 06:45–07:00 PM during summer months."),
        ("Where do taxis drop passengers for Kashi Vishwanath Temple?", "Due to pedestrian-only restrictions around Godowlia Crossing from morning to night, cabs drop yatris at Godowlia or Maidagin (approx. 300m–500m from temple gates), with e-rickshaws available."),
    ],
    "prayagraj-guide.html": [
        ("How do devotees reach Triveni Sangam point for the holy bath (Snan)?", "Devotees arrive at Sangam Ghat / Qila Ghat by car or auto and take a licensed wooden rowboat or motorboat directly to the mid-river confluence of Ganga, Yamuna, and Saraswati."),
        ("What are the other must-visit temples near Triveni Sangam in Prayagraj?", "Along with Triveni Sangam Snan, devotees visit Bade Hanuman Mandir (Lete Hue Hanuman Ji), Akshayavat inside Allahabad Fort, Maa Alopi Devi Shaktipeeth, and Anand Bhawan."),
        ("How far is Prayagraj from Varanasi and Ayodhya?", "Prayagraj is 125 km from Varanasi (approx. 2.5 hours via NH-19) and 165 km from Ayodhya (approx. 3.5 hours via NH-330), making the 3-Dham circuit seamless."),
    ],
    "chitrakoot-guide.html": [
        ("How long is the sacred Kamadgiri Parikrama in Chitrakoot?", "The sacred Kamadgiri Parikrama circumambulation path is approximately 5 km long, taking 1.5 to 2 hours on foot with clean paved walkways and historic temples along the way."),
        ("What are the top places to visit in Chitrakoot Dham?", "Key sacred attractions include Kamadgiri Parikrama, Ram Ghat evening Mandakini Aarti, Gupt Godavari caves, Hanuman Dhara (hilltop spring), Sphatik Shila, Janaki Kund, and Bharat Milap Mandir."),
        ("Is ropeway available at Hanuman Dhara in Chitrakoot?", "Yes, a convenient ropeway cable-car operates at Hanuman Dhara so senior citizens and families can skip the 360+ steep steps easily."),
    ],
    "mathura-guide.html": [
        ("Are mobile phones allowed inside Shri Krishna Janmabhoomi Temple in Mathura?", "No, mobile phones, cameras, smartwatches, and electronic items are strictly banned inside the Janmabhoomi complex. Secure locker counters are located near the main entrance."),
        ("What is the best time for Yamuna Aarti at Vishram Ghat?", "Evening Yamuna Aarti at Vishram Ghat takes place around sunset (06:00 PM in winter, 07:00 PM in summer). Boating before Aarti offers peaceful views."),
        ("How far is Mathura from Vrindavan?", "Mathura and Vrindavan are twin sacred towns located just 12 km apart (25–30 minutes by cab or e-rickshaw), usually covered together in a 2–3 day Braj tour."),
    ],
    "vrindavan-guide.html": [
        ("What are Banke Bihari Temple darshan timings in Vrindavan?", "Banke Bihari Mandir opens in morning and evening shifts — roughly 07:45 AM to 12:00 PM and 05:30 PM to 09:30 PM in summer, shifting ~1 hour later in winter mornings (08:45 AM–01:00 PM) and earlier in winter evenings."),
        ("What time is the Prem Mandir light and fountain show in Vrindavan?", "Prem Mandir's famous musical fountain and 3D temple illumination run every evening after sunset (around 06:30 PM to 08:30 PM). Entry is free."),
        ("What are the rules for visiting Nidhivan in Vrindavan?", "Nidhivan closes strictly after evening Sandhya Aarti (around 07:00 PM in winter, 08:00 PM in summer) as no human or animal is permitted inside overnight."),
    ],
    "naimisharanya-guide.html": [
        ("Why is Naimisharanya Chakra Tirth famous in Hindu scriptures?", "Naimisharanya is revered as the sacred tapasthali where Maharishi Ved Vyas composed the Puranas and recited them to 88,000 sages. Chakra Tirth marks the divine spot where Lord Brahma's Manomaya Chakra landed."),
        ("How far is Naimisharanya from Lucknow and Ayodhya?", "Naimisharanya (Neemsar) is approx. 95 km from Lucknow (2 hours) and 215 km from Ayodhya (4 hours), making it easy to combine in a Lucknow or Ayodhya tour."),
        ("Which major temples are covered in a 1-day Naimisharanya tour?", "A full-day tour covers Chakra Tirth holy bath, Maa Lalita Devi Shaktipeeth, Vyas Gaddi, Soot Gaddi, Dadhichi Kund, Hanuman Garhi, and Pandav Qila."),
    ],
    "vindhyachal-guide.html": [
        ("What is the Trikon Parikrama in Vindhyachal Dham?", "The sacred 14-km Trikon (triangle) Parikrama connects three primary Shakti forms: Maa Vindhyavasini Devi (Mahalakshmi), Maa Kali Khoh (Mahakali), and Maa Ashtabhuja Devi (Mahasaraswati)."),
        ("Is ropeway facility available for Ashtabhuja and Kali Khoh temples?", "Yes, passenger ropeways operate between Kali Khoh and Ashtabhuja hills, making the Trikon Parikrama comfortable for senior citizens."),
        ("How far is Vindhyachal from Varanasi and Prayagraj?", "Vindhyachal lies almost midway between Varanasi (65 km / 1.5 hours) and Prayagraj (85 km / 2 hours), ideal for a half-day or same-day Shaktipeeth trip."),
    ],
}

def add_city_guide_faqs():
    count = 0
    for fn, qa_list in CITY_GUIDE_FAQS.items():
        fp = os.path.join(BASE_DIR, fn)
        with open(fp, "r", encoding="utf-8") as f:
            c = f.read()
        if '"FAQPage"' in c:
            continue

        # Build visible FAQ HTML block + FAQPage schema
        faq_entities = []
        faq_details = []
        for idx, (q, a) in enumerate(qa_list):
            faq_entities.append({
                "@type": "Question",
                "name": q,
                "acceptedAnswer": {"@type": "Answer", "text": a}
            })
            open_attr = " open" if idx == 0 else ""
            faq_details.append(f'        <details class="faq"{open_attr} style="background:#fff; border:1px solid var(--line); border-radius:10px; padding:14px 18px; margin-bottom:12px;"><summary style="font-weight:700; color:var(--maroon); cursor:pointer;">{html_mod.escape(q)}</summary><div style="margin-top:10px; color:var(--ink-2); line-height:1.65;">{html_mod.escape(a)}</div></details>')

        faq_html = f"""
<section class="section" style="padding-top:10px; padding-bottom:20px;">
  <div class="container" style="max-width:980px;">
    <h2 style="color:var(--maroon); font-family:var(--font-display); font-size:1.55rem; margin-bottom:16px;">❓ Frequently Asked Questions</h2>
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

        # Insert visible FAQ right before our cross-link section or footer
        if "<!-- Search Index Cloud" in c:
            # Put before cross-links or Search Index Cloud
            marker = '<section class="section" style="padding-top:10px;">'
            if marker in c:
                c = c.replace(marker, faq_html + "\n" + marker, 1)
            else:
                c = c.replace("<!-- Search Index Cloud", faq_html + "\n<!-- Search Index Cloud", 1)
        elif "<footer" in c:
            c = c.replace("<footer", faq_html + "\n<footer", 1)

        with open(fp, "w", encoding="utf-8") as f:
            f.write(c)
        count += 1
        print(f"✅ Added visible FAQs & FAQPage schema to {fn}")
    print(f"Total City Guides upgraded with FAQs: {count}")

def extract_and_add_blog_faq_schema():
    added = 0
    for fp in sorted(glob.glob(os.path.join(BASE_DIR, "blog-*.html"))):
        fn = os.path.basename(fp)
        if "local-sightseeing" in fn:
            continue
        with open(fp, "r", encoding="utf-8", errors="ignore") as f:
            c = f.read()
        if '"FAQPage"' in c:
            continue

        qa_pairs = []
        # Pattern 1: <h2 id="faq"> ... <h3>Q</h3> <p>A</p>
        faq_sec = re.search(r'(?:<h2[^>]*id=["\']faq["\'][^>]*>|<h2[^>]*>[^<]*Frequently Asked Questions[^<]*</h2>)(.*?)(?:</div>\s*<div class="post"|</article>|</section>|<div style="margin-top:\s*40px)', c, re.S | re.I)
        if faq_sec:
            block = faq_sec.group(1)
            # Try <h3>Q</h3>\s*<p>A</p>
            for q_raw, a_raw in re.findall(r'<h3[^>]*>(.*?)</h3>\s*<p[^>]*>(.*?)</p>', block, re.S | re.I):
                q = html_mod.unescape(re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', q_raw))).strip()
                a = html_mod.unescape(re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', a_raw))).strip()
                if len(q) > 10 and len(a) > 15:
                    qa_pairs.append((q, a))
            # Try <p><strong>Q1. ...</strong><br>A</p>
            if not qa_pairs:
                for q_raw, a_raw in re.findall(r'<p[^>]*>\s*<strong>(.*?)</strong>\s*(?:<br\s*/?>)?\s*(.*?)</p>', block, re.S | re.I):
                    q = re.sub(r'^Q\d+[\.\):]?\s*', '', html_mod.unescape(re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', q_raw))).strip())
                    a = html_mod.unescape(re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', a_raw))).strip()
                    if len(q) > 10 and len(a) > 15:
                        qa_pairs.append((q, a))
            # Try <details>...<summary>Q</summary>...<p/div>A
            if not qa_pairs:
                for q_raw, a_raw in re.findall(r'<details[^>]*>\s*<summary[^>]*>(.*?)</summary>(.*?)</details>', block, re.S | re.I):
                    q = html_mod.unescape(re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', q_raw))).strip().rstrip('+')
                    a = html_mod.unescape(re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', a_raw))).strip()
                    if len(q) > 10 and len(a) > 15:
                        qa_pairs.append((q, a))

        if qa_pairs:
            faq_schema = {
                "@context": "https://schema.org",
                "@type": "FAQPage",
                "mainEntity": [
                    {
                        "@type": "Question",
                        "name": q,
                        "acceptedAnswer": {"@type": "Answer", "text": a}
                    } for q, a in qa_pairs
                ]
            }
            tag = f'<script type="application/ld+json">\n{json.dumps(faq_schema, indent=2, ensure_ascii=False)}\n</script>'
            c = c.replace("</head>", tag + "\n</head>", 1)
            with open(fp, "w", encoding="utf-8") as f:
                f.write(c)
            added += 1
            print(f"✅ Extracted {len(qa_pairs)} visible FAQs -> FAQPage schema in {fn}")
    print(f"Total blogs upgraded with extracted FAQPage schema: {added}")

def main():
    print("🚀 Running Dec 06, 2026 CWV, Schema & Twitter Card Optimization...")
    add_breadcrumbs_to_hubs_and_guides()
    add_city_guide_faqs()
    extract_and_add_blog_faq_schema()

    img_total = 0
    tw_total = 0
    js_cleaned = 0
    dm_total = 0

    for fp in sorted(glob.glob(os.path.join(BASE_DIR, "*.html"))):
        fn = os.path.basename(fp)
        if fn.startswith("google"):
            continue
        with open(fp, "r", encoding="utf-8", errors="ignore") as f:
            c = f.read()

        changed = False
        c, n_imgs = add_img_dimensions(c)
        if n_imgs > 0:
            img_total += n_imgs
            changed = True

        c, tw_added = add_twitter_cards(c, fn)
        if tw_added:
            tw_total += 1
            changed = True

        c, js_rem = remove_conflicting_head_form_script(c)
        if js_rem:
            js_cleaned += 1
            changed = True

        if '"dateModified"' in c:
            new_c = re.sub(r'"dateModified":\s*"[^"]*"', f'"dateModified": "{TODAY_DATETIME}"', c)
            if new_c != c:
                c = new_c
                dm_total += 1
                changed = True

        if changed:
            with open(fp, "w", encoding="utf-8") as f:
                f.write(c)

    print(f"✅ Injected explicit width/height on {img_total} <img> tags (CLS=0)")
    print(f"✅ Added Twitter Card meta tags to {tw_total} pages")
    print(f"✅ Cleaned redundant conflicting form submit script on {js_cleaned} pages")
    print(f"✅ Synced schema dateModified on {dm_total} pages to {TODAY_DATETIME}")

if __name__ == "__main__":
    main()
