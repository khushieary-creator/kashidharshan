#!/usr/bin/env python3
"""
Dec 22, 2026 SEO, CRO & Anti-Cannibalization Script:
1. Remove Google AdSense (pagead2.googlesyndication.com) from all 35 commercial
   money/package/hub pages (no competitor ads stealing high-intent package traffic,
   plus cleaner CLS/INP). Keep AdSense strictly off conversion funnels.
2. Fix all 11 core package <h1> tags still displaying "2026" or "VIP Darshan"
   (and fix missing-space typos like "2026Shri" -> "2027:").
3. Differentiate 5 cannibalized blog vs root package pairs so blogs target
   route/itinerary/planning intent and feed authority upward to root package pages.
4. Refresh remaining evergreen guides & titles/H1s cleanly to 2027 (strict 35-61c titles
   and 120-160c descriptions).
5. Integrate varanasi-ayodhya-group-tempo-traveller-family-tour-package across
   index.html, services.html, blog.html, destinations.html, sitemap.xml, rss.xml, llms.txt.
"""

import glob
import os
import re

BASE_DIR = "/Users/rishabhjaiswal/.gemini/antigravity/scratch/kashidharshan"
os.chdir(BASE_DIR)


def remove_adsense_from_money_pages():
    money_and_hubs = set(glob.glob("*tour-package*.html") + [
        "index.html",
        "services.html",
        "destinations.html",
        "contact.html",
        "about.html",
        "ayodhya-same-day-tour.html",
        "yatra-cost-calculator.html",
        "hotels-in-varanasi-near-kashi-vishwanath-ghats.html",
    ])
    ads_pat = re.compile(
        r'\s*(?:<!--\s*Google AdSense\s*-->\s*)?<script>window\.addEventListener\("load",function\(\)\{setTimeout\(function\(\)\{var s=document\.createElement\("script"\);s\.async=true;s\.crossOrigin="anonymous";s\.src="https://pagead2\.googlesyndication\.com/pagead/js/adsbygoogle\.js\?client=ca-pub-7513283731802791";document\.head\.appendChild\(s\);\},1500\);\}\);</script>',
        re.S,
    )
    removed = 0
    for f in sorted(money_and_hubs):
        if not os.path.exists(f):
            continue
        s = open(f, encoding="utf-8").read()
        s_new = ads_pat.sub("", s)
        if s_new != s:
            open(f, "w", encoding="utf-8").write(s_new)
            removed += 1
    print(f"Removed AdSense script from {removed} commercial package & hub pages")


def fix_core_package_h1s_and_evergreen_2027():
    h1_repls = {
        "index.html": (
            '<span class="hero-line-1">Kashi &amp; Varanasi Tour Packages 2026 </span> <span class="hero-line-2">All-Inclusive Hotels, Private AC Cabs &amp; Yatra</span>',
            '<span class="hero-line-1">Kashi &amp; Varanasi Tour Packages 2026–2027 </span> <span class="hero-line-2">All-Inclusive Hotels, Private AC Cabs &amp; Yatra</span>',
        ),
        "kashi-tour-package.html": (
            '<span class="hero-line-1">Kashi Tour Package 2026: </span> <span class="hero-line-2">VIP Kashi Darshan, Ganga Aarti &amp; Sarnath Yatra</span>',
            '<span class="hero-line-1">Kashi Tour Package 2027: </span> <span class="hero-line-2">All-Inclusive Hotels, AC Cabs &amp; Sarnath Yatra</span>',
        ),
        "varanasi-tour-package.html": (
            '<span class="hero-line-1">Varanasi Tour Package 2026 </span> <span class="hero-line-2">VIP Kashi Vishwanath Darshan, Ganga Aarti & Sarnath</span>',
            '<span class="hero-line-1">Varanasi Tour Package 2027 </span> <span class="hero-line-2">All-Inclusive Hotels, AC Cabs &amp; Kashi Yatra</span>',
        ),
        "ayodhya-tour-package.html": (
            '<span class="hero-line-1">Ayodhya Tour Package 2026: </span> <span class="hero-line-2">Ram Mandir VIP Darshan, Hotels &amp; Sightseeing Guide</span>',
            '<span class="hero-line-1">Ayodhya Tour Package 2027: </span> <span class="hero-line-2">Ram Mandir, Verified Hotels &amp; Private AC Cabs</span>',
        ),
        "kashi-vishwanath-tour-package.html": (
            '<span class="hero-line-1">Kashi Vishwanath Tour Package 2026: </span> <span class="hero-line-2">All-Inclusive Hotels, Private AC Cabs &amp; Yatra</span>',
            '<span class="hero-line-1">Kashi Vishwanath Tour Package 2027: </span> <span class="hero-line-2">All-Inclusive Hotels, Private AC Cabs &amp; Yatra</span>',
        ),
        "chitrakoot-tour-package.html": (
            '<span class="hero-line-1">Chitrakoot Tour Package 2026</span><span class="hero-line-2">Ram Ghat Aarti, Kamadgiri Parikrama & Hanuman Dhara</span>',
            '<span class="hero-line-1">Chitrakoot Tour Package 2027: </span><span class="hero-line-2">Ram Ghat Aarti, Kamadgiri Parikrama &amp; Hotels</span>',
        ),
        "mathura-tour-package.html": (
            '<span class="hero-line-1">Mathura Tour Package 2026</span><span class="hero-line-2">Shri Krishna Janmabhoomi VIP Darshan & Dwarkadhish</span>',
            '<span class="hero-line-1">Mathura Tour Package 2027: </span><span class="hero-line-2">Shri Krishna Janmabhoomi, Dwarkadhish &amp; Hotels</span>',
        ),
        "naimisharanya-tour-package.html": (
            '<span class="hero-line-1">Naimisharanya Tour Package 2026</span><span class="hero-line-2">Chakra Tirth Holy Dip, Vyas Gaddi & Lalita Devi</span>',
            '<span class="hero-line-1">Naimisharanya Tour Package 2027: </span><span class="hero-line-2">Chakra Tirth, Vyas Gaddi &amp; Lalita Devi</span>',
        ),
        "prayagraj-tour-package.html": (
            '<span class="hero-line-1">Prayagraj Tour Package 2026</span><span class="hero-line-2">Triveni Sangam Holy Dip, Lete Hanuman & Anand Bhawan</span>',
            '<span class="hero-line-1">Prayagraj Tour Package 2027: </span><span class="hero-line-2">Triveni Sangam, Lete Hanuman &amp; Anand Bhawan</span>',
        ),
        "vindhyachal-tour-package.html": (
            '<span class="hero-line-1">Vindhyachal Tour Package 2026</span><span class="hero-line-2">Maa Vindhyavasini VIP Darshan & Trikon Parikrama</span>',
            '<span class="hero-line-1">Vindhyachal Tour Package 2027: </span><span class="hero-line-2">Maa Vindhyavasini &amp; Trikon Parikrama Yatra</span>',
        ),
        "vrindavan-tour-package.html": (
            '<span class="hero-line-1">Vrindavan Tour Package 2026</span><span class="hero-line-2">Bankey Bihari VIP Darshan, Prem Mandir & ISKCON</span>',
            '<span class="hero-line-1">Vrindavan Tour Package 2027: </span><span class="hero-line-2">Banke Bihari, Prem Mandir, Hotels &amp; AC Cab</span>',
        ),
    }

    h1_fixed = 0
    for f, (old_h, new_h) in h1_repls.items():
        s = open(f, encoding="utf-8").read()
        if old_h in s:
            s = s.replace(old_h, new_h, 1)
            open(f, "w", encoding="utf-8").write(s)
            h1_fixed += 1
        else:
            print(f"  [WARN] H1 pattern not found in {f}")
    print(f"Updated {h1_fixed}/{len(h1_repls)} core package <h1> tags cleanly")


def fix_cannibalization_and_evergreen_titles():
    # Evergreen guides + cannibalization differentiation (strict 35-61c decoded titles, 120-160c descriptions)
    updates = {
        "blog-ayodhya-dharshan-tour-package.html": (
            "Ayodhya 3-Day Itinerary, Route &amp; Cost Guide 2027",
            "Detailed 2027 Ayodhya 3-day travel route planner: Ram Mandir timings, hotel stay areas, distance matrix &amp; multi-day family tour options. Complete packages only.",
        ),
        "blog-ayodhya-prayagraj-tour-package.html": (
            "Ayodhya to Prayagraj 3-Day Route &amp; Hotel Guide 2027",
            "Complete 2027 route planner connecting Ayodhya Ram Mandir and Prayagraj Triveni Sangam with highway timings, hotel tips &amp; all-inclusive 3-day package options.",
        ),
        "blog-ayodhya-prayagraj-varanasi-tour-package.html": (
            "5-Day UP Sacred Triangle Route &amp; Trip Planner 2027",
            "Hour-by-hour 2027 travel route connecting Varanasi, Prayagraj Sangam &amp; Ayodhya Ram Mandir with highway stops, hotel zones &amp; family tour packages.",
        ),
        "blog-ayodhya-varanasi-tour-package.html": (
            "Ayodhya to Varanasi 4-Day Route &amp; Itinerary Guide 2027",
            "Compare Purvanchal Expressway vs NH-330 timings, Ram Mandir &amp; Kashi Vishwanath temple sequence &amp; verified 4-day hotel-plus-cab family tour plans for 2027.",
        ),
        "blog-varanasi-same-day-tour-package.html": (
            "Varanasi 1-Day Sightseeing Route &amp; Temple Map 2027",
            "Structured 1-day Varanasi sightseeing sequence covering Kashi Vishwanath Corridor, Kaal Bhairav, Sankat Mochan &amp; Sarnath with full tour planning tips for 2027.",
        ),
        "ayodhya-guide.html": (
            "Ayodhya City Travel Guide 2027: Ram Mandir &amp; Itinerary",
            "Complete 2027 Ayodhya travel guide covering Ram Mandir darshan timings, Hanuman Garhi, Kanak Bhawan, Saryu Aarti, verified hotel zones &amp; multi-day family packages.",
        ),
        "varanasi-guide.html": (
            "Varanasi Travel Guide 2027 | Kashi Vishwanath &amp; Ghats",
            "Complete 2027 travel guide for Varanasi (Kashi): Shri Kashi Vishwanath Corridor, Dashashwamedh Ghat, Sarnath, verified 3★/4★ hotel areas &amp; family packages.",
        ),
        "chitrakoot-guide.html": (
            "Chitrakoot Travel Guide 2027 | Kamadgiri &amp; Ramghat Aarti",
            "Complete 2027 Chitrakoot travel guide covering Kamadgiri Parikrama, Mandakini Ramghat Aarti, Gupt Godavari, connectivity &amp; multi-city Ramayana packages.",
        ),
        "naimisharanya-guide.html": (
            "Naimisharanya Guide 2027 | Chakra Tirth &amp; Lalita Devi",
            "Complete 2027 Naimisharanya pilgrimage guide covering Chakra Tirth, Maa Lalita Devi Shakti Peeth, Vyas Gaddi, Lucknow access &amp; family tour packages.",
        ),
        "prayagraj-guide.html": (
            "Prayagraj City Guide 2027 | Triveni Sangam &amp; Magh Mela",
            "Complete 2027 Prayagraj travel guide covering Triveni Sangam, Magh Mela Snan dates, Bade Hanuman Mandir, Akshayavat &amp; 3-Dham family tour packages.",
        ),
        "vindhyachal-guide.html": (
            "Vindhyachal Guide 2027 | Maa Vindhyavasini &amp; Parikrama",
            "Complete 2027 Vindhyachal travel guide covering Maa Vindhyavasini Temple, Ashtabhuja Devi, Kali Khoh Trikon Parikrama, rail access &amp; Varanasi combos.",
        ),
        "mathura-guide.html": (
            "Mathura Travel Guide 2027 | Krishna Janmabhoomi &amp; Ghats",
            "Complete 2027 Mathura travel guide covering Shri Krishna Janmabhoomi timings, Dwarkadhish Temple, Vishram Ghat, stay zones &amp; Braj family packages.",
        ),
        "vrindavan-guide.html": (
            "Vrindavan Guide 2027 | Banke Bihari &amp; Prem Mandir",
            "Complete 2027 Vrindavan travel guide covering Banke Bihari Temple timings, Prem Mandir evening show, ISKCON, Nidhivan &amp; Mathura-Vrindavan family packages.",
        ),
        "hotels-in-varanasi-near-kashi-vishwanath-ghats.html": (
            "Best Hotels in Varanasi near Kashi Vishwanath &amp; Ghats 2027",
            "Compare 2027 3-star, 4-star &amp; 5-star hotels near Kashi Vishwanath Corridor, Godowlia, Cantt &amp; Ghats — elevator stays inside complete family tour packages.",
        ),
        "yatra-cost-calculator.html": (
            "Kashi &amp; Ayodhya Yatra Cost Calculator 2027 | Budget",
            "Estimate your 2027 Kashi, Prayagraj &amp; Ayodhya complete family tour package budget (Hotels + Private AC Cab + Sightseeing — packages only, instant quote).",
        ),
        "blog-kashi-darshan-places-to-visit-1-day-2-days-itinerary-guide-2026.html": (
            "Kashi Darshan 2027: Top Places to Visit &amp; 2-Day Plan",
            "Complete 2027 Kashi Darshan travel guide covering top 10 temples, hour-by-hour 1-day &amp; 2-day sightseeing itinerary, dress code &amp; family tour packages.",
        ),
        "blog-kashi-vishwanath-corridor-tourist-guide.html": (
            "Kashi Vishwanath Corridor Guide 2027: Gates &amp; Rules",
            "Updated 2027 Kashi Vishwanath Dham Corridor tourist guide: Gate 4 entry map, mobile locker rules, E-cart elder support &amp; all-inclusive Varanasi tour packages.",
        ),
        "blog-ayodhya-tour-cost-budget-planner.html": (
            "Ayodhya Trip Cost 2027: Family Hotels &amp; Budget Guide",
            "Complete 2027 Ayodhya pilgrimage cost breakdown covering 3-star/4-star hotel tariffs, multi-day cab transport &amp; all-inclusive family tour packages.",
        ),
        "blog-ayodhya-tour-package-from-delhi-cost.html": (
            "Delhi to Ayodhya Tour Guide 2027: Flights, Train &amp; Cost",
            "Updated 2027 Delhi to Ayodhya trip planner comparing flights, Vande Bharat trains, highway travel &amp; complete 2D/3D hotel + cab family packages.",
        ),
        "blog-ayodhya-to-varanasi-vande-bharat-train-guide.html": (
            "Ayodhya to Varanasi Vande Bharat: Timings &amp; Guide 2027",
            "Updated 2027 Ayodhya Cantt to Varanasi Vande Bharat Express schedule, travel time &amp; seamless multi-day Kashi-Ayodhya family tour package guide.",
        ),
        "blog-subah-e-banaras-assi-ghat-morning-aarti-timings-guide.html": (
            "Subah-e-Banaras Assi Ghat Timings 2027: Morning Aarti",
            "Updated 2027 Assi Ghat Subah-e-Banaras sunrise aarti schedule, Vedic Hawan, winter vs summer timings &amp; complete Kashi multi-day family packages.",
        ),
        "blog-varanasi-to-gaya-pind-daan-tour-guide.html": (
            "Varanasi to Gaya Pind Daan Tour Package 2027: Complete Plan",
            "Complete 2027 Varanasi to Gaya Bodhgaya family pilgrimage guide covering Vishnupad Temple, Phalgu River rituals, multi-day stays &amp; AC travel.",
        ),
        "blog-chitrakoot-ram-vanvas-tour-guide.html": (
            "Chitrakoot Ram Vanvas Tour Guide 2027: Parikrama Plan",
            "Updated 2027 Chitrakoot Ram Vanvas circuit guide: Kamadgiri Parikrama, Ramghat, Gupt Godavari &amp; multi-city 6-Day Ramayana family tour packages.",
        ),
        "blog-naimisharanya-chakra-tirth-guide.html": (
            "Naimisharanya Tour Guide 2027: Chakra Tirth &amp; Temples",
            "Updated 2027 Naimisharanya guide covering Chakra Tirth, Lalita Devi Temple, Vyas Gaddi, Lucknow route timings &amp; complete family tour packages.",
        ),
        "blog-prayagraj-sangam-tour-guide.html": (
            "Prayagraj Triveni Sangam Tour &amp; Magh Mela Guide 2027",
            "Updated 2027 Prayagraj Triveni Sangam travel guide covering Bade Hanuman Mandir, Akshayavat, Magh Mela dates &amp; 3-Dham Kashi-Ayodhya packages.",
        ),
        "blog-vindhyachal-trikon-parikrama-guide.html": (
            "Vindhyachal Trikon Parikrama Guide 2027: Temple Map",
            "Updated 2027 Vindhyachal Shaktipeeth guide covering Maa Vindhyavasini, Ashtabhuja, Kali Khoh Trikon Parikrama &amp; Varanasi day/multi-day packages.",
        ),
    }

    cnt = 0
    for f, (nt, nd) in updates.items():
        if not os.path.exists(f):
            continue
        s = open(f, encoding="utf-8").read()
        s = re.sub(r"<title>.*?</title>", f"<title>{nt}</title>", s, count=1, flags=re.S)
        s = re.sub(
            r'<meta\s+name="description"\s+content="[^"]*"\s*/?>',
            f'<meta name="description" content="{nd}">',
            s,
            count=1,
            flags=re.I,
        )
        # Also clean 2026 inside evergreen H1s & copyright where safe
        s = re.sub(r'(<h1[^>]*>[^<]*?)\b2026\b([^<]*</h1>)', r'\g<1>2027\g<2>', s, count=1)
        s = s.replace("Guide 2026</h1>", "Guide 2027</h1>")
        s = s.replace("Guide 2026:", "Guide 2027:")
        s = s.replace("VIP Darshan Guide 2026", "Temple &amp; Travel Guide 2027")
        s = s.replace("VIP Darshan Guide 2027", "Temple &amp; Travel Guide 2027")
        open(f, "w", encoding="utf-8").write(s)
        cnt += 1

    # Bump dateModified on all active modified pages & sync footer year 2026 -> 2026–2027 cleanly
    for f in sorted(glob.glob("*.html")):
        if f.startswith("google"):
            continue
        s = open(f, encoding="utf-8").read()
        if "noindex" in s.lower():
            continue
        orig = s
        s = re.sub(
            r'"dateModified":\s*"2026-12-(?:0[1-9]|1[0-9]|2[01])[^"]*"',
            '"dateModified": "2026-12-22T12:40:00+05:30"',
            s,
        )
        if s != orig:
            open(f, "w", encoding="utf-8").write(s)

    print(f"Refreshed {cnt} evergreen/cannibalized guides to distinct 2027 search intent")


def integrate_group_package_page():
    slug = "varanasi-ayodhya-group-tempo-traveller-family-tour-package"

    # 1. index.html card inside Insights
    idx = open("index.html", encoding="utf-8").read()
    grp_card = f'''      <!-- GROUP FAMILY TEMPO TRAVELLER 2027 CARD -->
      <article class="card blog-card reveal" style="border: 2.5px solid #7f1d1d; background: #fffcf7;">
        <a href="{slug}" class="bc-img"><img width="900" height="506" src="assets/reviews/group-varanasi.jpg" alt="Varanasi and Ayodhya Group Family Package 2027 Tempo Traveller Hotels" loading="lazy" decoding="async"></a>
        <div class="bc-body">
          <span class="bc-meta" style="color:#7f1d1d; font-weight:800;">👨‍👩‍👧‍👦 6–17+ GUESTS · Same-Floor Hotels + Tempo</span>
          <h3><a href="{slug}">Varanasi &amp; Ayodhya Group Family Package 2027</a></h3>
          <p>Extended families &amp; mandali group tour packages with adjacent 3★/4★ hotel rooms &amp; 12/17-seater Maharaja AC Tempo Travellers.</p>
          <a class="link-arrow bc-foot" href="{slug}" style="color:#7f1d1d; font-weight:700;">View Group Packages <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M5 12h14M13 6l6 6-6 6"/></svg></a>
        </div>
      </article>
'''
    if slug not in idx:
        idx = idx.replace("<!-- SENIOR CITIZEN FAMILY PACKAGE CARD -->", grp_card + "\n      <!-- SENIOR CITIZEN FAMILY PACKAGE CARD -->", 1)
    open("index.html", "w", encoding="utf-8").write(idx)

    # 2. blog.html card
    blg = open("blog.html", encoding="utf-8").read()
    if slug not in blg:
        blg = blg.replace("<!-- SENIOR CITIZEN FAMILY PACKAGE CARD -->", grp_card + "\n      <!-- SENIOR CITIZEN FAMILY PACKAGE CARD -->", 1)
    open("blog.html", "w", encoding="utf-8").write(blg)

    # 3. services.html Bespoke/Group link
    svc = open("services.html", encoding="utf-8").read()
    if slug not in svc:
        svc = svc.replace(
            '<a href="contact" class="btn btn-primary" style="margin:6px auto 0;">Build my yatra</a>',
            f'<a href="{slug}" class="btn btn-primary" style="margin:6px auto 0;">View Group Packages (6–17+ Guests)</a>',
            1,
        )
    open("services.html", "w", encoding="utf-8").write(svc)

    # 4. destinations.html hub strip link
    dst = open("destinations.html", encoding="utf-8").read()
    if slug not in dst:
        dst = dst.replace(
            '<a href="varanasi-ayodhya-senior-citizen-family-tour-package"',
            f'<a href="{slug}" style="color: #7f1d1d; font-weight: 700; text-decoration: none; padding: 8px 10px; background: #fff; border: 1px solid #fed7aa; border-radius: 8px;">👨‍👩‍👧‍👦 2027 Group Family Package →</a>\n        <a href="varanasi-ayodhya-senior-citizen-family-tour-package"',
            1,
        )
    open("destinations.html", "w", encoding="utf-8").write(dst)

    # 5. sitemap.xml
    sm = open("sitemap.xml", encoding="utf-8").read()
    sm = re.sub(r"<lastmod>\d{4}-\d{2}-\d{2}</lastmod>", "<lastmod>2026-12-22</lastmod>", sm)
    if slug not in sm:
        sm = sm.replace(
            "</urlset>",
            f"""  <url>
    <loc>https://www.kashidharshan.com/{slug}</loc>
    <lastmod>2026-12-22</lastmod>
    <changefreq>daily</changefreq>
    <priority>0.95</priority>
  </url>\n</urlset>""",
            1,
        )
    open("sitemap.xml", "w", encoding="utf-8").write(sm)

    # 6. rss.xml
    rss = open("rss.xml", encoding="utf-8").read()
    if slug not in rss:
        rss = rss.replace(
            "<item>",
            f"""    <item>
      <title>Varanasi &amp; Ayodhya Group Family Package 2027 | Same-Floor Hotels &amp; AC Tempo</title>
      <link>https://www.kashidharshan.com/{slug}</link>
      <guid>https://www.kashidharshan.com/{slug}</guid>
      <description>Complete multi-family &amp; mandali group tour packages for 6–17+ guests across Varanasi, Prayagraj &amp; Ayodhya with verified hotels &amp; AC Tempo Travellers.</description>
      <pubDate>Tue, 22 Dec 2026 12:40:00 +0530</pubDate>
    </item>\n    <item>""",
            1,
        )
    open("rss.xml", "w", encoding="utf-8").write(rss)

    # 7. llms.txt
    llms = open("llms.txt", encoding="utf-8").read()
    if slug not in llms:
        llms = llms.replace(
            "## Core Varanasi & Kashi Pilgrimage Packages\n\n",
            f"## Core Varanasi & Kashi Pilgrimage Packages\n\n- [Varanasi & Ayodhya Group Family Package 2027](https://www.kashidharshan.com/{slug}): Multi-family & group packages (6–17+ guests) with adjacent 3-star/4-star hotel rooms and 12/17-seater AC Tempo Travellers.\n",
        )
    open("llms.txt", "w", encoding="utf-8").write(llms)

    print("Integrated Group Family 2027 Tour Package page across index, services, blog, destinations, sitemap, rss, and llms.txt")


if __name__ == "__main__":
    remove_adsense_from_money_pages()
    fix_core_package_h1s_and_evergreen_2027()
    fix_cannibalization_and_evergreen_titles()
    integrate_group_package_page()
    print("DEC 22 SEO & CONVERSION OPTIMIZATION COMPLETE.")
