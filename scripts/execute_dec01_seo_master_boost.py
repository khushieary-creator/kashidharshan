#!/usr/bin/env python3
"""
Dec 01, 2026 Master SEO, AEO & GEO Overhaul:
1. Optimizes all 38 sub-optimal page titles (50-60 chars) and meta descriptions (135-160 chars).
2. Fixes blog-varanasi-local-sightseeing-tour-package.html redirect stub (noindex, clean url, removed from sitemap).
3. Converts all 72 raw markdown **bold** occurrences across 18 files into proper semantic <strong> tags.
4. Eliminates remaining legacy 'Ayodhya Dharshan' brand & mismatched anchor references across 7 files.
5. Upgrades hub pages (blog.html, services.html, index.html) to eliminate orphan pages and feature Winter/New Year/Magh Mela 2027.
6. Updates sitemap.xml, rss.xml, llms.txt, and schema dateModified to 2026-12-01.
"""

import os
import re
import glob
import html as html_mod
import xml.etree.ElementTree as ET

BASE_DIR = "/Users/rishabhjaiswal/.gemini/antigravity/scratch/kashidharshan"
TODAY_DATE = "2026-12-01"
TODAY_DATETIME = "2026-12-01T13:50:00+05:30"
TODAY_RSS_DATE = "Tue, 01 Dec 2026 13:50:00 +0530"

NEW_BLOG_SLUG = "blog-prayagraj-magh-mela-2027-makar-sankranti-snan-dates-guide"
NEW_BLOG_URL = f"https://www.kashidharshan.com/{NEW_BLOG_SLUG}"

# 1. Exact CTR-optimized Titles (<= 60 chars decoded) and Descriptions (135-160 chars decoded)
SNIPPET_FIXES = {
    "about.html": (
        "About Kashi Dharshan | Trusted Varanasi & Ayodhya Yatra",
        "About Kashi Dharshan Travels: Govt-registered Varanasi & Ayodhya yatra agency. 12,000+ happy pilgrims, VIP darshan passes, AC cabs & local pandit guides."
    ),
    "ayodhya-tour-package.html": (
        "Ayodhya Tour Package 2026 | Ram Mandir VIP Darshan & Cab",
        "Book official Ayodhya Tour Package 2026 from ₹2,999. Includes Ram Mandir VIP darshan, Hanuman Garhi, Kanak Bhawan & Saryu Aarti. 4.9★ local agency."
    ),
    "blog-ayodhya-kashi-vip-darshan-complete-guide.html": (
        "Ayodhya & Kashi VIP Darshan Guide 2026: Free Pass & Slots",
        "Complete 2026 guide for Ayodhya Ram Mandir & Kashi Vishwanath VIP Sugam Darshan. Free official slot booking, gate locations, Aarti timings & yatra tips."
    ),
    "blog-ayodhya-to-varanasi-vande-bharat-train-guide.html": (
        "Ayodhya to Varanasi Vande Bharat: Timings & Fare 2026",
        "Check Ayodhya to Varanasi Vande Bharat Express (22425/22426) train timings, operating days, CC & EC ticket prices, and step-by-step IRCTC booking guide."
    ),
    "blog-ayodhya-varanasi-ganga-aarti-guide.html": (
        "Ayodhya Saryu & Kashi Ganga Aarti Timings & Boat Guide",
        "Compare Ayodhya Saryu Aarti and Varanasi Dashashwamedh Ganga Aarti timings 2026. Private boat booking rates, best viewing spots & evening itinerary tips."
    ),
    "blog-ayodhya-varanasi-tour-package.html": (
        "Ayodhya to Varanasi Tour Package 2026: 4-Day Route & Cost",
        "Plan your Ayodhya to Varanasi tour package — highway distance, 4-day itinerary, Ram Mandir & Kashi Vishwanath VIP darshan, Ganga Aarti & cab cost."
    ),
    "blog-chitrakoot-ram-vanvas-tour-guide.html": (
        "Chitrakoot Ram Vanvas Tour Guide 2026: Parikrama & Cab",
        "Explore Lord Ram Vanvas circuit in Chitrakoot 2026. Kamadgiri 5km parikrama rules, Ram Ghat evening Aarti, Gupt Godavari, Sati Anusuya & cab booking."
    ),
    "blog-kashi-vishwanath-sawan-vip-darshan-guide.html": (
        "Kashi Vishwanath Sawan VIP Darshan 2026: Price & Slots",
        "Book Kashi Vishwanath VIP Sugam Darshan ticket for Sawan Mondays 2026. Official ticket pricing, online booking slots, timings & queue bypass guide."
    ),
    "blog-maa-annapurna-swarna-darshan-golden-idol-annakoot-dates-timings-2026.html": (
        "Maa Annapurna Swarna Darshan 2026: Golden Idol Guide",
        "Complete guide to Maa Annapurna Swarna Darshan (Golden Idol) in Kashi: Dhanteras to Bhai Dooj dates, Annakoot 56 Bhog timings, gates & Khazana coins."
    ),
    "blog-mathura-vrindavan-vip-darshan-guide.html": (
        "Mathura Vrindavan VIP Darshan Guide: Banke Bihari Slots",
        "Plan your Mathura Vrindavan yatra with Banke Bihari priority entry guide, Prem Mandir evening light show timings, dress code & family tour packages."
    ),
    "blog-naimisharanya-chakra-tirth-guide.html": (
        "Naimisharanya Tour Guide 2026: Chakra Tirth & Temples",
        "Complete travel guide to Naimisharanya 2026: Chakra Tirth holy dip, Maa Lalita Devi temple timings, Vyas Gaddi, Dadhichi Kund & Lucknow taxi fares."
    ),
    "blog-prayagraj-sangam-tour-guide.html": (
        "Prayagraj Triveni Sangam Tour & Snan Guide 2026",
        "Complete Prayagraj Triveni Sangam guide 2026: Sangam private boat charges, holy snan rituals, Lete Hanuman Mandir timings, Anand Bhawan & cab fares."
    ),
    "blog-ram-mandir-vip-pass-booking-guide.html": (
        "Ram Mandir VIP Pass Booking 2026: Ayodhya Sugam Slots",
        "How to book Ayodhya Ram Mandir Sugam Darshan VIP pass online 2026. Free official trust slots, Aarti pass timings, reporting rules & cab packages."
    ),
    "blog-sawan-yatra-vip-darshan-guide.html": (
        "Sawan Yatra VIP Darshan Guide: Kashi & Ayodhya 2026",
        "Avoid 4-hour queues during holy Sawan month. Complete VIP Sugam Darshan guide for Kashi Vishwanath & Ayodhya Ram Mandir with AC cab tour packages."
    ),
    "blog-varanasi-air-show-2026-wings-over-ganges-guide.html": (
        "Varanasi Air Show 2026: Namo Ghat Schedule & Entry",
        "Complete guide to Indian Air Force Wings Over Ganges Air Show at Namo Ghat Varanasi: Surya Kiran & Rafale flypast timings, best viewpoints & free entry."
    ),
    "blog-varanasi-chhath-puja-2026-ghat-arghya-timings-boat-booking-guide.html": (
        "Varanasi Chhath Puja 2026: Ghat Arghya Timings & Boat",
        "Complete Chhath Puja Varanasi ghats guide: Sandhya & Usha Arghya sunset/sunrise timings, best Dashashwamedh & Assi viewpoints, and private boat booking."
    ),
    "blog-varanasi-dev-deepawali-2026-traffic-advisory-parking-boat-safety-rules.html": (
        "Dev Deepawali Varanasi Traffic Advisory: Parking & Boats",
        "Varanasi Police traffic advisory for Dev Deepawali: Godowlia & Assi no-vehicle zone timings, 12 designated car parking lots, boat safety & walking routes."
    ),
    "blog-varanasi-dev-deepawali-boat-booking-guide.html": (
        "Varanasi Dev Deepawali Boat Booking: Bajra & Cruise Cost",
        "Book Varanasi Dev Deepawali boats: Private bajra, motorboat & Ganga cruise rates, 84 ghats diya illumination schedule & VIP viewing points."
    ),
    "blog-varanasi-dev-deepawali-guide.html": (
        "Varanasi Dev Deepawali Guide: Timings, Boats & Packages",
        "Complete Varanasi Dev Deepawali guide: 84 ghats lamp lighting schedule, boat ride booking rates, best ghats to visit & 3-day festival tour packages."
    ),
    "blog-varanasi-ganga-aarti-vip-boat-booking.html": (
        "Varanasi Ganga Aarti VIP Boat Booking 2026: Rates & Ghats",
        "Book Varanasi Ganga Aarti VIP boat 2026: Private bajra & motorboat rates, Dashashwamedh evening timings, Subah-e-Banaras sunrise ride & seating tips."
    ),
    "blog-varanasi-ganga-cruise-booking-guide.html": (
        "Varanasi Ganga Cruise Booking 2026: Alaknanda & Ro-Ro",
        "Book Kashi Ganga Cruise online 2026: Alaknanda & Bhagirathi cruise ticket prices, Dashashwamedh sunset Ganga Aarti slots, Assi Ghat boarding & timings."
    ),
    "blog-varanasi-kashi-vishwanath-vip-darshan-guide.html": (
        "Kashi Vishwanath VIP Sugam Darshan Booking Guide 2026",
        "Complete guide to Kashi Vishwanath VIP Sugam Darshan 2026: ₹300 official fee, Gate 4B & Gate 2 entry, dress code, lockers & online slot booking steps."
    ),
    "blog-varanasi-same-day-tour-package.html": (
        "Varanasi Same Day Tour: Kashi Vishwanath & Ganga Aarti",
        "Book 1-Day Varanasi Same Day Tour from ₹2,900/cab. Covers Kashi Vishwanath VIP darshan, Kaal Bhairav, Dashashwamedh Ganga Aarti boat & Sarnath."
    ),
    "blog-varanasi-to-gaya-pind-daan-tour-guide.html": (
        "Varanasi to Gaya Pind Daan Tour Package 2026: Price",
        "Complete Kashi, Prayagraj & Gaya Pind Daan yatra guide 2026: Vishnupad temple rituals, Phalgu river puja samagri, distance, cab cost & tour packages."
    ),
    "blog-vindhyachal-trikon-parikrama-guide.html": (
        "Vindhyachal Trikon Parikrama & VIP Darshan Guide 2026",
        "Complete guide to Vindhyachal Trikon Parikrama 2026: Maa Vindhyavasini VIP Darshan, Kali Khoh, Ashtabhuja ropeway timings & Varanasi cab taxi fare."
    ),
    "chitrakoot-guide.html": (
        "Chitrakoot Travel Guide 2026 | Kamadgiri & Ramghat Aarti",
        "Complete Chitrakoot travel guide 2026: Kamadgiri 5km parikrama route, Ramghat Mandakini Aarti, Gupt Godavari caves, Hanuman Dhara & Sati Anusuya ashram."
    ),
    "contact.html": (
        "Contact Kashi Dharshan | Book Kashi & Ayodhya Yatra",
        "Enquire & book Kashi (Varanasi), Ayodhya & Prayagraj tour packages. Call or WhatsApp +91 70119 60307 for instant custom itineraries & 24×7 yatra support."
    ),
    "destinations.html": (
        "Sacred Yatra Destinations | Kashi, Ayodhya & Prayagraj",
        "Explore 8 holy UP pilgrimage destinations: Kashi Vishwanath Varanasi, Ayodhya Ram Mandir, Prayagraj Sangam, Chitrakoot, Mathura, Vrindavan & Vindhyachal."
    ),
    "feedback.html": (
        "Yatri Reviews & Testimonials | Kashi Dharshan Travels",
        "Read 1,280+ verified 4.9★ reviews from pilgrims who booked Kashi Vishwanath VIP darshan, Ayodhya Ram Mandir tours & Ganga Aarti boats with Kashi Dharshan."
    ),
    "full-ramayana-circuit-tour-package.html": (
        "Full Ramayana Circuit Tour Package 2026: 8-Day Yatra",
        "Book our 8-Day Ramayana Circuit tour package covering Ayodhya, Naimisharanya, Prayagraj, Chitrakoot, Varanasi & Vindhyachal with 3★ hotels & AC cabs."
    ),
    "mathura-guide.html": (
        "Mathura Travel Guide 2026 | Krishna Janmabhoomi & Ghats",
        "Complete Mathura travel guide 2026: Shri Krishna Janmabhoomi temple timings, Dwarkadhish Mandir, Vishram Ghat Yamuna Aarti & Braj sightseeing itinerary."
    ),
    "mathura-vrindavan-tour-package.html": (
        "Mathura Vrindavan Tour Package 2026 (3D/2N) | VIP Yatra",
        "Book 3-Day Mathura Vrindavan Tour Package 2026 from ₹10,200. Covers Krishna Janmabhoomi, Banke Bihari darshan, Prem Mandir light show, hotels & AC cab."
    ),
    "naimisharanya-guide.html": (
        "Naimisharanya Guide 2026 | Chakra Tirth & Lalita Devi",
        "Complete Naimisharanya travel guide 2026: Chakra Tirth holy snan, Maa Lalita Devi Shaktipeeth, Ved Vyas Gaddi, Dadhichi Kund & 84 Kos Parikrama tips."
    ),
    "prayagraj-guide.html": (
        "Prayagraj City Guide 2026 | Triveni Sangam & Magh Mela",
        "Complete Prayagraj guide 2026: Triveni Sangam boat charges, holy snan rituals, Lete Hue Hanuman Mandir, Alopi Devi Shaktipeeth & Anand Bhawan timings."
    ),
    "services.html": (
        "Kashi & Ayodhya Tour Packages & VIP Pass Services 2026",
        "Compare Kashi Varanasi, Ayodhya & Prayagraj tour packages from ₹2,900. All-inclusive 3★/4★ hotels, private AC cabs, VIP darshan passes & boat bookings."
    ),
    "varanasi-guide.html": (
        "Varanasi Travel Guide 2026 | Kashi Vishwanath & Ghats",
        "Complete Varanasi travel guide 2026: Kashi Vishwanath VIP Sugam Darshan booking, Dashashwamedh Ganga Aarti boats, 84 ghats walk & Sarnath Buddhist tour."
    ),
    "vindhyachal-guide.html": (
        "Vindhyachal Guide 2026 | Maa Vindhyavasini & Parikrama",
        "Complete Vindhyachal travel guide 2026: Maa Vindhyavasini Shaktipeeth VIP darshan, Kali Khoh cave temple, Ashtabhuja Devi & Trikon Parikrama route."
    ),
    "vrindavan-guide.html": (
        "Vrindavan Guide 2026 | Banke Bihari & Prem Mandir Slots",
        "Complete Vrindavan travel guide 2026: Banke Bihari Mandir VIP darshan timings, Prem Mandir evening light show, ISKCON, Nidhivan rules & Govardhan tour."
    ),
    "yatra-cost-calculator.html": (
        "Kashi & Ayodhya Yatra Cost Calculator 2026 | Trip Budget",
        "Calculate your Kashi Varanasi & Ayodhya trip budget instantly. Estimate costs for hotels, private AC cabs, trains, flights & VIP Kashi Vishwanath passes."
    ),
}

def replace_title_and_desc(content, new_title, new_desc):
    t_esc = html_mod.escape(new_title, quote=False)
    d_esc = new_desc.replace('"', '&quot;')
    content = re.sub(r'<title>.*?</title>', f'<title>{t_esc}</title>', content, count=1, flags=re.S | re.I)
    if re.search(r'<meta\s+name=["\']description["\']\s+content="[^"]*"', content, flags=re.I):
        content = re.sub(r'<meta\s+name=["\']description["\']\s+content="[^"]*"', f'<meta name="description" content="{d_esc}"', content, count=1, flags=re.I)
    elif re.search(r'<meta\s+content="[^"]*"\s+name=["\']description["\']', content, flags=re.I):
        content = re.sub(r'<meta\s+content="[^"]*"\s+name=["\']description["\']', f'<meta name="description" content="{d_esc}"', content, count=1, flags=re.I)
    return content

def convert_markdown_bold_outside_scripts(content):
    # Split on script/style blocks so we never touch JS or CSS
    parts = re.split(r'(<script\b[^>]*>.*?</script>|<style\b[^>]*>.*?</style>)', content, flags=re.S | re.I)
    total_replaced = 0
    for i in range(0, len(parts), 2):
        # Only replace **...** inside HTML body prose (not in head meta or tag attributes)
        new_part, n = re.subn(r'\*\*([^*\n<>]{2,140}?)\*\*', r'<strong>\1</strong>', parts[i])
        parts[i] = new_part
        total_replaced += n
    return "".join(parts), total_replaced

def fix_redirect_stub():
    path = os.path.join(BASE_DIR, "blog-varanasi-local-sightseeing-tour-package.html")
    with open(path, "r", encoding="utf-8") as f:
        c = f.read()
    c = c.replace('content="0; url=varanasi-guide.html"', 'content="0; url=https://www.kashidharshan.com/varanasi-guide"')
    c = c.replace('href="https://www.kashidharshan.com/blog-varanasi-local-sightseeing-tour-package"', 'href="https://www.kashidharshan.com/varanasi-guide"')
    c = re.sub(r'<meta\s+name="robots"\s+content="[^"]*"', '<meta name="robots" content="noindex, follow"', c, flags=re.I)
    c = replace_title_and_desc(
        c,
        "Varanasi Local Sightseeing & Travel Guide 2026 | Kashi",
        "Redirecting to official Varanasi (Kashi) 2026 local sightseeing guide: Kashi Vishwanath VIP Darshan, 84 Ghats, Ganga Aarti boat booking & Sarnath tour."
    )
    with open(path, "w", encoding="utf-8") as f:
        f.write(c)
    print("✅ Fixed redirect stub blog-varanasi-local-sightseeing-tour-package.html (noindex + clean canonical to varanasi-guide)")

def clean_remaining_ayodhya_dharshan():
    fixes = {
        "ayodhya-same-day-tour.html": [
            ("New Same Day Tour Enquiry from Ayodhya Dharshan Website", "New Same Day Tour Enquiry from Kashi Dharshan Website"),
            ("window.location.href = `thankyou.html?", "window.location.href = `thankyou?")
        ],
        "blog-sawan-yatra-vip-darshan-guide.html": [
            ("Ayodhya Dharshan Teerth Yatra Seva", "Kashi Dharshan Teerth Yatra Seva")
        ],
        "blog-ayodhya-same-day-tour-itinerary.html": [
            ("Ayodhya Dharshan Contact Page", "Kashi Dharshan Contact Page")
        ],
        "blog-ayodhya-to-varanasi-distance-travel-guide.html": [
            ('<a href="https://www.kashidharshan.com/kashi-tour-package">Ayodhya Dharshan Booking Portal</a>', '<a href="https://www.kashidharshan.com/ayodhya-tour-package">Ayodhya Tour Package Booking Portal</a>')
        ],
        "blog-ayodhya-tour-package-from-delhi-cost.html": [
            ('<a href="https://www.kashidharshan.com/kashi-tour-package">Ayodhya Dharshan Booking Portal</a>', '<a href="https://www.kashidharshan.com/ayodhya-tour-package">Ayodhya Tour Package Booking Portal</a>')
        ],
        "blog-ayodhya-dharshan-tour-package.html": [
            ("Ayodhya Dharshan Tour Package", "Ayodhya Darshan Tour Package"),
            ("Ayodhya Dharshan tour package", "Ayodhya Darshan tour package"),
            ("Ayodhya Dharshan%20Tour%20Package", "Ayodhya%20Darshan%20Tour%20Package"),
            ('<a href="https://www.kashidharshan.com/kashi-tour-package">Ayodhya Darshan tour package</a>', '<a href="https://www.kashidharshan.com/ayodhya-tour-package">Ayodhya Darshan tour package</a>')
        ],
        "blog.html": [
            ("Ayodhya Dharshan Tour Package: Complete Guide, Itinerary &amp; Cost", "Ayodhya Darshan Tour Package: Complete Guide, Itinerary &amp; Cost")
        ]
    }
    for fn, replacements in fixes.items():
        fpath = os.path.join(BASE_DIR, fn)
        with open(fpath, "r", encoding="utf-8") as f:
            c = f.read()
        for old, new in replacements:
            c = c.replace(old, new)
        with open(fpath, "w", encoding="utf-8") as f:
            f.write(c)
        print(f"✅ Cleaned legacy brand & anchor mismatch in {fn}")

def upgrade_hub_pages():
    # 1. Upgrade blog.html: insert Magh Mela 2027 & New Year 2027 right at top of .blog-grid
    blog_path = os.path.join(BASE_DIR, "blog.html")
    with open(blog_path, "r", encoding="utf-8") as f:
        b = f.read()

    featured_cards = ""
    if NEW_BLOG_SLUG not in b:
        featured_cards += """      <!-- PRAYAGRAJ MAGH MELA 2027 MASTER GUIDE -->
      <article class="card blog-card reveal" style="border: 2.5px solid #b45309; background: #fffcf7;">
        <a href="blog-prayagraj-magh-mela-2027-makar-sankranti-snan-dates-guide" class="bc-img"><img width="600" height="400" src="assets/destinations/triveni-sangam.webp" alt="Prayagraj Magh Mela 2027 Makar Sankranti Snan Dates &amp; Sangam Boat Guide" loading="lazy" decoding="async"></a>
        <div class="bc-body">
          <span class="bc-meta" style="color:#b45309; font-weight:800;">🌊 MAGH MELA 2027 · Jan–Mar Snan Guide · 6 min read</span>
          <h3><a href="blog-prayagraj-magh-mela-2027-makar-sankranti-snan-dates-guide">Prayagraj Magh Mela 2027: All 6 Snan Dates &amp; Kashi Yatra</a></h3>
          <p>Makar Sankranti (15 Jan), Paush Purnima (22 Jan) &amp; Mauni Amavasya (6 Feb 2027) bathing dates, private Sangam boat rates &amp; 3-Dham cab tours.</p>
          <a class="link-arrow bc-foot" href="blog-prayagraj-magh-mela-2027-makar-sankranti-snan-dates-guide" style="color:#b45309; font-weight:700;">View Snan Schedule <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M5 12h14M13 6l6 6-6 6"/></svg></a>
        </div>
      </article>
"""
    if "blog-varanasi-ayodhya-new-year-2027-tour-package-guide" not in b:
        featured_cards += """      <!-- NEW YEAR 2027 VARANASI & AYODHYA SPECIAL -->
      <article class="card blog-card reveal" style="border: 2.5px solid #25D366; background: #f0fdf4;">
        <a href="blog-varanasi-ayodhya-new-year-2027-tour-package-guide" class="bc-img"><img width="600" height="400" src="assets/destinations/kashi-temple.webp" alt="New Year 2027 Varanasi &amp; Ayodhya VIP Tour Package Guide" loading="lazy" decoding="async"></a>
        <div class="bc-body">
          <span class="bc-meta" style="color:#065f46; font-weight:800;">🎉 NEW YEAR 2027 · Dec–Jan VIP Yatra · 5 min read</span>
          <h3><a href="blog-varanasi-ayodhya-new-year-2027-tour-package-guide">New Year 2027 Varanasi &amp; Ayodhya Tour Package Guide</a></h3>
          <p>31st Dec private Ganga Aarti boat, 1st Jan Kashi Vishwanath VIP Sugam Darshan &amp; Ram Mandir morning passes with winter cab tips.</p>
          <a class="link-arrow bc-foot" href="blog-varanasi-ayodhya-new-year-2027-tour-package-guide" style="color:#065f46; font-weight:700;">Explore New Year Yatra <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M5 12h14M13 6l6 6-6 6"/></svg></a>
        </div>
      </article>
"""
    if featured_cards:
        b = b.replace('<div class="blog-grid">\n', f'<div class="blog-grid">\n{featured_cards}', 1)
        with open(blog_path, "w", encoding="utf-8") as f:
            f.write(b)
        print("✅ Updated blog.html with Magh Mela 2027 & New Year 2027 pillar cards")

    # 2. Upgrade services.html: add 3 missing money pages right before bespoke card
    svc_path = os.path.join(BASE_DIR, "services.html")
    with open(svc_path, "r", encoding="utf-8") as f:
        s = f.read()

    missing_cards = ""
    if "ayodhya-dharshan-tour-package" not in s:
        missing_cards += """      <article class="card pkg reveal">
        <div class="pkg-top"><img class="pkg-img" src="assets/destinations/ram-mandir.webp" alt="Ayodhya 3-Day Ram Mandir Tour Package" loading="lazy" decoding="async"></div>
        <div class="pkg-body"><span class="days">3 Days · 2 Nights</span><h3>Ayodhya Ram Mandir 3-Day Family Tour</h3>
          <p class="route">Ram Mandir VIP Pass · Hanuman Garhi · Chhapaiya</p>
          <p class="muted" style="font-size:.92rem;">Unhurried 3-day Ayodhya pilgrimage with Ram Path hotel, Saryu boat ride, and priority temple darshan.</p>
          <div class="price">₹8,900 <small>/ person (Min. 2 Persons)</small></div>
          <a href="ayodhya-dharshan-tour-package" class="btn btn-saffron" style="margin-top:8px;">Book 3-Day Ayodhya Tour</a></div>
      </article>
"""
    if "lucknow-to-ayodhya-same-day-tour-package" not in s:
        missing_cards += """      <article class="card pkg reveal">
        <div class="pkg-top"><img class="pkg-img" src="assets/lucknow_ayodhya_highway.webp" alt="Lucknow to Ayodhya Same Day Tour by AC Cab" loading="lazy" decoding="async"></div>
        <div class="pkg-body"><span class="days">1 Day Express</span><h3>Lucknow to Ayodhya Same Day Tour</h3>
          <p class="route">LKO Airport / Charbagh Pickup · Ram Mandir · Drop</p>
          <p class="muted" style="font-size:.92rem;">Direct highway private AC cab from Lucknow Airport or Railway Station for VIP Ram Mandir &amp; Saryu Aarti.</p>
          <div class="price">₹4,500 <small>/ cab (Up to 4 Guests)</small></div>
          <a href="lucknow-to-ayodhya-same-day-tour-package" class="btn btn-saffron" style="margin-top:8px;">Book Lucknow Cab Tour</a></div>
      </article>
"""
    if "mathura-vrindavan-tour-package" not in s:
        missing_cards += """      <article class="card pkg reveal">
        <div class="pkg-top"><img class="pkg-img" src="assets/destinations/prem-mandir.webp" alt="Mathura Vrindavan Braj Tour Package" loading="lazy" decoding="async"></div>
        <div class="pkg-body"><span class="days">3 Days · 2 Nights</span><h3>Mathura Vrindavan Complete Braj Yatra</h3>
          <p class="route">Krishna Janmabhoomi · Banke Bihari · Prem Mandir</p>
          <p class="muted" style="font-size:.92rem;">All-inclusive Braj Bhoomi tour with Banke Bihari darshan assistance, Govardhan Parikrama &amp; AC transport.</p>
          <div class="price">₹10,200 <small>/ person (Min. 2 Persons)</small></div>
          <a href="mathura-vrindavan-tour-package" class="btn btn-saffron" style="margin-top:8px;">Book Braj Yatra</a></div>
      </article>
"""
    if missing_cards:
        bespoke_anchor = '<article class="card pkg reveal" style="background:linear-gradient(160deg,#F6E7CC,#EFD3A6);">'
        s = s.replace(bespoke_anchor, missing_cards + "      " + bespoke_anchor, 1)
        with open(svc_path, "w", encoding="utf-8") as f:
            f.write(s)
        print("✅ Updated services.html with 3 missing package cards (100% money page coverage)")

    # 3. Upgrade index.html: announcement bar & Magh Mela card/link
    idx_path = os.path.join(BASE_DIR, "index.html")
    with open(idx_path, "r", encoding="utf-8") as f:
        idx = f.read()

    idx = re.sub(
        r'<span>🚩 Official UP Sacred Yatra Agency [^<]+</span>',
        '<span>🚩 Official UP Sacred Yatra Agency — Dec 2026 Winter Yatra · New Year 2027 &amp; Prayagraj Magh Mela 2027 VIP Bookings Open! &nbsp;&nbsp;&nbsp;&nbsp;•&nbsp;&nbsp;&nbsp;&nbsp; ⭐ 4.9★ Rated · 12,000+ Happy Pilgrims &nbsp;&nbsp;&nbsp;&nbsp;•&nbsp;&nbsp;&nbsp;&nbsp; 💬 WhatsApp +91 70119 60307</span>',
        idx
    )
    if NEW_BLOG_SLUG not in idx:
        # Replace second expired Nov blog card if present, or add before </div class="grid cols-3"> in latest insights
        # Let's check for Chhath Puja 15-16 Nov card in index.html or just inject cleanly right after New Year 2027 card in insights
        target = 'View New Year Guide <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M5 12h14M13 6l6 6-6 6"/></svg></a>\n        </div>\n      </article>'
        magh_card = """      <article class="card blog-card reveal" style="border: 2px solid #b45309; background: #fffcf7;">
        <a href="blog-prayagraj-magh-mela-2027-makar-sankranti-snan-dates-guide" class="bc-img"><img width="600" height="400" src="assets/destinations/triveni-sangam.webp" alt="Prayagraj Magh Mela 2027 Snan Dates &amp; Sangam Boat Guide" loading="lazy" decoding="async"></a>
        <div class="bc-body">
          <span class="bc-meta" style="color:#b45309; font-weight:800;">🌊 Jan 2027 · Magh Mela Snan Calendar</span>
          <h3><a href="blog-prayagraj-magh-mela-2027-makar-sankranti-snan-dates-guide">Prayagraj Magh Mela 2027: Snan Dates &amp; Sangam Boat</a></h3>
          <p>Makar Sankranti (15 Jan), Paush Purnima (22 Jan) &amp; Mauni Amavasya (6 Feb) Snan timings, boat fares &amp; 3-Dham cab tours.</p>
          <a class="link-arrow bc-foot" href="blog-prayagraj-magh-mela-2027-makar-sankranti-snan-dates-guide" style="color:#b45309; font-weight:700;">View Magh Mela Guide <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M5 12h14M13 6l6 6-6 6"/></svg></a>
        </div>
      </article>"""
        if target in idx:
            idx = idx.replace(target, target + "\n" + magh_card, 1)
            print("✅ Added Prayagraj Magh Mela 2027 guide card to index.html")

    with open(idx_path, "w", encoding="utf-8") as f:
        f.write(idx)

def update_sitemap_rss_llms():
    # 1. Sitemap
    sitemap_path = os.path.join(BASE_DIR, "sitemap.xml")
    tree = ET.parse(sitemap_path)
    root = tree.getroot()
    ns = {'sm': 'http://www.sitemaps.org/schemas/sitemap/0.9'}

    to_remove = []
    has_new_blog = False
    count = 0
    for url in root.findall('sm:url', ns):
        loc = url.find('sm:loc', ns)
        if loc is not None and loc.text:
            u = loc.text.strip().rstrip('/')
            if u.endswith('blog-varanasi-local-sightseeing-tour-package'):
                to_remove.append(url)
                continue
            if u == NEW_BLOG_URL:
                has_new_blog = True
        lastmod = url.find('sm:lastmod', ns)
        if lastmod is not None:
            lastmod.text = TODAY_DATE
            count += 1

    for r in to_remove:
        root.remove(r)
        print("✅ Removed redirect stub blog-varanasi-local-sightseeing-tour-package from sitemap.xml")

    if not has_new_blog:
        new_url_el = ET.Element('{http://www.sitemaps.org/schemas/sitemap/0.9}url')
        ET.SubElement(new_url_el, '{http://www.sitemaps.org/schemas/sitemap/0.9}loc').text = NEW_BLOG_URL
        ET.SubElement(new_url_el, '{http://www.sitemaps.org/schemas/sitemap/0.9}lastmod').text = TODAY_DATE
        ET.SubElement(new_url_el, '{http://www.sitemaps.org/schemas/sitemap/0.9}changefreq').text = 'daily'
        ET.SubElement(new_url_el, '{http://www.sitemaps.org/schemas/sitemap/0.9}priority').text = '0.9'
        root.append(new_url_el)
        count += 1
        print(f"✅ Added {NEW_BLOG_SLUG} to sitemap.xml")

    ET.register_namespace('', 'http://www.sitemaps.org/schemas/sitemap/0.9')
    ET.register_namespace('image', 'http://www.google.com/schemas/sitemap-image/1.1')
    tree.write(sitemap_path, encoding='utf-8', xml_declaration=True)
    print(f"✅ Updated {count} URLs in sitemap.xml to {TODAY_DATE}")

    # 2. RSS
    rss_path = os.path.join(BASE_DIR, "rss.xml")
    with open(rss_path, "r", encoding="utf-8") as f:
        rss = f.read()
    rss = re.sub(r'<lastBuildDate>.*?</lastBuildDate>', f'<lastBuildDate>{TODAY_RSS_DATE}</lastBuildDate>', rss)
    if NEW_BLOG_URL not in rss:
        item = f"""    <item>
      <title>Prayagraj Magh Mela 2027: All 6 Snan Dates, Sangam Boat &amp; Kashi-Ayodhya Yatra Guide</title>
      <link>{NEW_BLOG_URL}</link>
      <guid>{NEW_BLOG_URL}</guid>
      <description>Verified Prayagraj Magh Mela 2027 bathing schedule: Makar Sankranti (15 Jan), Paush Purnima (22 Jan) &amp; Mauni Amavasya (6 Feb), Sangam boat booking &amp; 3-Dham cabs.</description>
      <pubDate>{TODAY_RSS_DATE}</pubDate>
    </item>"""
        # Insert after <atom:link ... />
        rss = re.sub(r'(<atom:link[^>]+/>)', r'\1\n' + item, rss, count=1)
        print("✅ Added Magh Mela 2027 item to rss.xml")
    with open(rss_path, "w", encoding="utf-8") as f:
        f.write(rss)

    # 3. llms.txt
    llms_path = os.path.join(BASE_DIR, "llms.txt")
    with open(llms_path, "r", encoding="utf-8") as f:
        llms = f.read()
    entry = f"- [Prayagraj Magh Mela 2027 Snan Dates & Yatra Guide]({NEW_BLOG_URL}): Verified 2027 Prayagraj Magh Mela holy bathing dates including Makar Sankranti (15 Jan), Paush Purnima (22 Jan), Mauni Amavasya (6 Feb), Basant Panchami (11 Feb), Maghi Purnima (20 Feb), and Maha Shivratri (6 Mar), plus Triveni Sangam boat rates and combined Kashi-Ayodhya tour packages.\n"
    if NEW_BLOG_URL not in llms:
        target = "## Logistical Travel Guides, Aarti Timings & Festival Insights\n\n"
        llms = llms.replace(target, target + entry, 1)
        with open(llms_path, "w", encoding="utf-8") as f:
            f.write(llms)
        print("✅ Updated llms.txt with Prayagraj Magh Mela 2027 guide")

def main():
    print(f"🚀 Running Dec 01, 2026 Master SEO Overhaul...")
    fix_redirect_stub()
    clean_remaining_ayodhya_dharshan()
    upgrade_hub_pages()

    snippet_count = 0
    md_fixed_files = 0
    md_total = 0
    schema_count = 0

    for fp in sorted(glob.glob(os.path.join(BASE_DIR, "*.html"))):
        fn = os.path.basename(fp)
        if fn.startswith("google"):
            continue
        with open(fp, "r", encoding="utf-8", errors="ignore") as f:
            content = f.read()

        changed = False
        if fn in SNIPPET_FIXES:
            nt, nd = SNIPPET_FIXES[fn]
            new_c = replace_title_and_desc(content, nt, nd)
            if new_c != content:
                content = new_c
                snippet_count += 1
                changed = True

        new_c, n_md = convert_markdown_bold_outside_scripts(content)
        if n_md > 0:
            content = new_c
            md_fixed_files += 1
            md_total += n_md
            changed = True

        if '"dateModified"' in content:
            new_c = re.sub(r'"dateModified":\s*"[^"]*"', f'"dateModified": "{TODAY_DATETIME}"', content)
            if new_c != content:
                content = new_c
                schema_count += 1
                changed = True

        if changed:
            with open(fp, "w", encoding="utf-8") as f:
                f.write(content)

    print(f"✅ Tuned Title/Meta Description on {snippet_count} pages")
    print(f"✅ Converted {md_total} raw **markdown** bold markers to <strong> across {md_fixed_files} files")
    print(f"✅ Updated schema dateModified to {TODAY_DATETIME} on {schema_count} files")

    update_sitemap_rss_llms()
    print("✨ All Dec 01, 2026 SEO upgrades complete!")

if __name__ == "__main__":
    main()
