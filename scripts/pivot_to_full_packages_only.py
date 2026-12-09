#!/usr/bin/env python3
"""
Pivot Kashi Dharshan Travels website copy, CTAs, WhatsApp links, forms, schemas,
and footer quick links from standalone VIP passes / boats / pujas to
Full All-Inclusive Tour Packages ONLY (Hotels + AC Cabs + Guided Sightseeing).
"""

import glob
import os
import re
import urllib.parse

BASE_DIR = "/Users/rishabhjaiswal/.gemini/antigravity/scratch/kashidharshan"
os.chdir(BASE_DIR)

POLICY_ID = "kashi-full-package-policy"

POLICY_BANNER_HTML = f"""
<div id="{POLICY_ID}" style="background: #fffbeb; border: 2px solid #d97706; border-left: 6px solid #7f1d1d; border-radius: 12px; padding: 18px 20px; margin: 22px 0; box-shadow: 0 4px 12px rgba(127,29,29,0.08);">
  <p style="margin: 0 0 8px 0; font-weight: 800; color: #7f1d1d; font-size: 1.05rem;">📢 Booking Policy Notice — Complete Tour Packages Only</p>
  <p style="margin: 0 0 12px 0; color: #374151; font-size: 0.95rem; line-height: 1.55;">
    <strong>Kashi Dharshan Travels</strong> books <strong>complete all-inclusive Tour Packages ONLY</strong> (3★/4★ Hotels + Private AC Cab + Multi-Day Sightseeing). We <strong>do NOT</strong> sell or arrange standalone VIP Sugam Darshan passes, Sparsh Darshan, Rudrabhishek, Mangla Aarti tickets, or boat-only tickets. For standalone darshan/aarti tickets, apply only on the official temple portal <code>shrikashivishwanath.org</code>.
  </p>
  <div style="display: flex; flex-wrap: wrap; gap: 10px;">
    <a href="kashi-tour-package" style="background: #7f1d1d; color: #fff; padding: 8px 14px; border-radius: 8px; text-decoration: none; font-weight: 700; font-size: 0.9rem;">🛕 View Full Kashi Packages (2D/3D/4D)</a>
    <a href="https://wa.me/917011960307?text=Har%20Har%20Mahadev!%20I%20want%20to%20book%20a%20Complete%20All-Inclusive%20Kashi%20Tour%20Package%20(Hotel%20%2B%20AC%20Cab%20%2B%20Sightseeing)." target="_blank" rel="noopener" style="background: #16a34a; color: #fff; padding: 8px 14px; border-radius: 8px; text-decoration: none; font-weight: 700; font-size: 0.9rem;">💬 WhatsApp for Full Tour Package Quote</a>
  </div>
</div>
""".strip()

PASS_GUIDE_FILES = [
    "blog-ayodhya-varanasi-ganga-aarti-guide.html",
    "blog-ayodhya-kashi-vip-darshan-complete-guide.html",
    "blog-kashi-vishwanath-all-aarti-timings-ticket-price-booking-guide-2026.html",
    "blog-kashi-vishwanath-mangla-aarti-online-booking-guide-2026.html",
    "blog-kashi-vishwanath-sawan-vip-darshan-guide.html",
    "blog-kashi-vishwanath-sparsh-darshan-booking-rules-2026.html",
    "blog-kashi-vishwanath-vip-darshan-booking-guide.html",
    "blog-kashi-vishwanath-vip-pass-booking-online.html",
    "blog-kashi-vishwanath-vip-pass-online-booking-price-guide.html",
    "blog-mathura-vrindavan-vip-darshan-guide.html",
    "blog-ram-mandir-vip-pass-booking-guide.html",
    "blog-sawan-yatra-vip-darshan-guide.html",
    "blog-subah-e-banaras-assi-ghat-morning-aarti-timings-guide.html",
    "blog-varanasi-chhath-puja-2026-ghat-arghya-timings-boat-booking-guide.html",
    "blog-varanasi-dev-deepawali-2026-schedule-timings-laser-show-boat-guide.html",
    "blog-varanasi-dev-deepawali-2026-traffic-advisory-parking-boat-safety-rules.html",
    "blog-varanasi-dev-deepawali-2026-vip-boat-booking-guide.html",
    "blog-varanasi-dev-deepawali-boat-booking-guide.html",
    "blog-varanasi-dev-deepawali-tour-package-2026-complete-itinerary-cost.html",
    "blog-varanasi-ganga-aarti-vip-boat-booking.html",
    "blog-varanasi-ganga-aarti-winter-timings-2026-2027-schedule-guide.html",
    "blog-varanasi-ganga-cruise-booking-guide.html",
    "blog-varanasi-kashi-vishwanath-vip-darshan-guide.html",
    "blog-vindhyachal-trikon-parikrama-guide.html",
    "blog-vip-darshan-ayodhya-ram-mandir.html",
    "kashi-vishwanath-sugam-darshan-vip-pass.html",
    "mangla-aarti-kashi-vishwanath-booking-guide.html",
    "varanasi-ganga-aarti-boat-booking-cost.html",
]

FULL_PKG_WA = "https://wa.me/917011960307?text=Har%20Har%20Mahadev!%20I%20want%20to%20book%20a%20Complete%20All-Inclusive%20Kashi%20/%20Ayodhya%20Tour%20Package%20(Hotel%20%2B%20AC%20Cab%20%2B%20Sightseeing)."
AYODHYA_PKG_WA = "https://wa.me/917011960307?text=Jai%20Shree%20Ram!%20I%20want%20to%20book%20a%20Complete%20Ayodhya%20%26%20Kashi%20Tour%20Package%20(Hotel%20%2B%20AC%20Cab%20%2B%20Sightseeing)."
MATHURA_PKG_WA = "https://wa.me/917011960307?text=Radhe%20Radhe!%20I%20want%20to%20book%20a%20Complete%20Mathura%20Vrindavan%20Tour%20Package%20(Hotel%20%2B%20AC%20Cab%20%2B%20Sightseeing)."


def replace_first(text, old, new, label=""):
    if old not in text:
        print(f"  [WARN] pattern not found ({label})")
        return text
    return text.replace(old, new, 1)


def update_index():
    path = "index.html"
    s = open(path, encoding="utf-8").read()

    # 1. Head meta & titles
    s = replace_first(
        s,
        "<title>Kashi Darshan Tour Package 2026 | Kashi Vishwanath VIP Yatra</title>",
        "<title>Kashi &amp; Varanasi Tour Packages 2026 | Hotel, Cab &amp; Yatra</title>",
        "index title",
    )
    s = replace_first(
        s,
        '<meta name="description" content="Book official Kashi Darshan 2026 tour packages. Priority Kashi Vishwanath VIP pass, Ganga Aarti boat &amp; AC transfers. 4.9★ rated local Varanasi agency.">',
        '<meta name="description" content="Book all-inclusive Kashi, Varanasi &amp; Ayodhya tour packages 2026. 3★/4★ hotels, private AC cabs &amp; full family sightseeing. 4.9★ rated local agency.">',
        "index desc",
    )
    s = replace_first(
        s,
        '<meta property="og:title" content="Kashi Darshan 2026 | Official Kashi Vishwanath &amp; Varanasi Yatra Tour Packages">',
        '<meta property="og:title" content="Kashi &amp; Varanasi Tour Packages 2026 | All-Inclusive Hotels &amp; AC Cabs">',
        "index og:title",
    )
    s = replace_first(
        s,
        '<meta property="og:description" content="Official Kashi Darshan tour packages with VIP Sugam Darshan passes, private Ganga Aarti boat rides &amp; sacred circuit yatras. 4.9★ rated local pilgrimage agency.">',
        '<meta property="og:description" content="Complete all-inclusive Kashi, Varanasi, Ayodhya &amp; Prayagraj tour packages with verified 3★/4★ hotels, private AC cabs &amp; local tour guides.">',
        "index og:desc",
    )
    s = replace_first(
        s,
        '<meta name="twitter:title" content="Kashi Darshan 2026 | Official Kashi Vishwanath &amp; Varanasi Tour Packages">',
        '<meta name="twitter:title" content="Kashi &amp; Varanasi Tour Packages 2026 | All-Inclusive Hotels &amp; Cabs">',
        "index tw:title",
    )
    s = replace_first(
        s,
        '<meta name="twitter:description" content="Official Kashi Darshan tour packages with VIP Sugam Darshan passes, private Ganga Aarti boat rides &amp; sacred circuit yatras.">',
        '<meta name="twitter:description" content="Complete all-inclusive Kashi, Varanasi, Ayodhya &amp; Prayagraj tour packages with verified hotels &amp; private AC cabs.">',
        "index tw:desc",
    )

    # 2. FAQPage JSON-LD updates
    s = replace_first(
        s,
        '"text": "Our complete Kashi Darshan tour package includes priority VIP Sugam Darshan passes for Shri Kashi Vishwanath Temple, private boat ride for Dashashwamedh Ghat evening Ganga Aarti, morning Subah-e-Banaras sunrise cruise, Kaal Bhairav, Sankat Mochan, Annapurna Temple, Durga Kund, BHU Vishwanath Mandir, and Sarnath Buddhist circuit with private AC cab transfers and dedicated local pandit guide."',
        '"text": "Our complete all-inclusive Kashi Darshan tour packages cover 3-star/4-star hotel accommodation near the ghats, dedicated private AC sedan/SUV/tempo traveller transfers, and guided sightseeing across Shri Kashi Vishwanath Dham, Kaal Bhairav, Sankat Mochan, Annapurna Temple, Durga Kund, BHU Vishwanath Mandir, and Sarnath. Note: We book complete multi-day and day tour packages only (not standalone darshan passes or boat tickets)."',
        "index faq 1",
    )
    s = replace_first(
        s,
        '''      "name": "How to book Kashi Vishwanath VIP Sugam Darshan Pass online?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Kashi Vishwanath Sugam Darshan VIP Pass (₹300 per person) provides fast-track priority entry through Gate No. 4 (Chhatta Dwar) bypassing general 3-4 hour lines, allowing darshan within 20-30 minutes. You can reserve your VIP pass directly via our WhatsApp line +91 70119 60307 or our package booking portal."
      }''',
        '''      "name": "Does Kashi Dharshan book standalone Sugam Darshan passes, Rudrabhishek, or boat tickets?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "No. Kashi Dharshan Travels specializes exclusively in complete all-inclusive Tour Packages (Hotels + Private AC Cabs + Multi-Day Sightseeing). We do NOT sell or book standalone VIP Sugam Darshan passes, Sparsh Darshan, Rudrabhishek pujas, Mangla Aarti tickets, or boat-only rides. Standalone temple tickets are issued strictly via shrikashivishwanath.org."
      }''',
        "index faq 2",
    )
    s = replace_first(
        s,
        '"text": "Official Mangla Aarti pass is ₹500 per person. Mangla Aarti takes place early morning from 3:00 AM to 4:00 AM. Advance reservation is mandatory as only limited seats are allotted inside the Garbhadriha."',
        '"text": "Official Mangla Aarti tickets (₹500 per person) are booked directly by devotees on the temple trust portal shrikashivishwanath.org (3:00 AM – 4:00 AM daily). Kashi Dharshan arranges only complete tour packages (Hotels + AC Cabs + Sightseeing) rather than standalone Aarti passes."',
        "index faq 3",
    )
    s = replace_first(
        s,
        '"text": "We provide Private Hand-Rowed Wooden Boats (2-4 Pax), Private Motorboats (10-15 Pax), Traditional Decorative Bajras, and Luxury Double-Decker AC Cruises with dinner buffets and live Shehnai performances."',
        '"text": "Ganga Aarti viewing and morning Subah-e-Banaras boat experiences are coordinated as part of our full multi-day Kashi Tour Packages (alongside hotels and private AC cab sightseeing). We do not sell standalone boat-only tickets."',
        "index faq 8",
    )
    s = replace_first(
        s,
        '"text": "Our 3D/2N package includes AC hotel stay, airport/station private cab transfers, Kashi Vishwanath VIP Sugam Darshan pass, evening Ganga Aarti private boat ride, Subah-e-Banaras sunrise cruise, and Sarnath Buddhist tour with local guide."',
        '"text": "Our all-inclusive 3D/2N Varanasi Tour Package includes verified 3★/4★ hotel stay, daily breakfast, airport/station pickup & drop, dedicated private AC cab sightseeing (Kashi Vishwanath Dham, Kaal Bhairav, Sankat Mochan, BHU, Sarnath), evening Ganga Aarti visit, and 24x7 local tour coordinator support."',
        "index faq 9",
    )

    # 3. Hero Section
    s = replace_first(
        s,
        '<p class="eyebrow">॥ Har Har Mahadev · Official Kashi Darshan Yatra · Shri Kashi Vishwanath Dham ॥</p>',
        '<p class="eyebrow">॥ Har Har Mahadev · Complete Kashi, Ayodhya &amp; Prayagraj Tour Packages ॥</p>',
        "index eyebrow",
    )
    s = replace_first(
        s,
        '<h1 class="display hero-title-2line"><span class="hero-line-1">Kashi Darshan &amp; Varanasi Tour Package 2026 </span> <span class="hero-line-2">Official VIP Darshan, Ganga Aarti &amp; Sarnath Guide</span></h1>',
        '<h1 class="display hero-title-2line"><span class="hero-line-1">Kashi &amp; Varanasi Tour Packages 2026 </span> <span class="hero-line-2">All-Inclusive Hotels, Private AC Cabs &amp; Yatra</span></h1>',
        "index h1",
    )
    s = replace_first(
        s,
        '<p class="lead">Experience the sacred bliss of official <strong>Kashi Darshan</strong>. VIP Sugam Darshan at Shri Kashi Vishwanath Dham, grand evening Ganga Aarti at Dashashwamedh Ghat, Subah-e-Banaras sunrise boat ride, Kaal Bhairav, Annapurna Mandir &amp; Sarnath — with private AC cabs and local pandit guides.</p>',
        '<p class="lead">Book complete all-inclusive <strong>Kashi, Varanasi, Ayodhya &amp; Prayagraj Tour Packages</strong> with verified 3★/4★ hotels near the ghats, private AC Sedan/SUV cabs, Sarnath &amp; Sangam sightseeing, and 24×7 local tour coordinators. <em>(Full Tour Packages Only — we do not book standalone VIP passes, Rudrabhishek, or boat-only tickets.)</em></p>',
        "index hero lead",
    )

    # 4. Hero Lead Form Select options
    old_select = '''        <select name="package" style="width: 100%; padding: 11px 12px; border: 1.5px solid #d1d5db; border-radius: 8px; font-size: 0.95rem; background: #fff; box-sizing: border-box;">
          <option value="New Year 2027 Kashi &amp; Ayodhya Special Yatra">🎉 New Year 2027 Kashi &amp; Ayodhya Special (4D/3N)</option>
          <option value="Kashi Darshan &amp; Varanasi Tour Package (3D/2N)">Kashi Darshan &amp; Varanasi (3D/2N)</option>
          <option value="1-Day Kashi Darshan Tour Package">1-Day Kashi Same Day Yatra</option>
          <option value="Ayodhya Ram Mandir VIP Darshan Tour">Ayodhya Ram Mandir VIP Yatra</option>
          <option value="Kashi &amp; Ayodhya Combined Tour (4D/3N)">Kashi + Ayodhya Tour (4D/3N)</option>
          <option value="Kashi, Prayagraj &amp; Ayodhya Mahayatra (5D/4N)">Kashi + Prayagraj + Ayodhya (5D/4N)</option>
          <option value="Kashi Vishwanath VIP Sugam Darshan Pass">Kashi Vishwanath VIP Sugam Pass</option>
          <option value="Varanasi Ganga Aarti Private Boat Booking">Ganga Aarti Private Boat Booking</option>
        </select>'''
    new_select = '''        <select name="package" style="width: 100%; padding: 11px 12px; border: 1.5px solid #d1d5db; border-radius: 8px; font-size: 0.95rem; background: #fff; box-sizing: border-box;">
          <option value="Kashi Darshan &amp; Varanasi Tour Package (3D/2N)">🛕 Kashi &amp; Varanasi Tour Package (3D/2N · Hotel + Cab)</option>
          <option value="Kashi &amp; Ayodhya Combined Tour Package (4D/3N)">🚩 Kashi + Ayodhya Full Package (4D/3N · Hotels + Cab)</option>
          <option value="Kashi, Prayagraj &amp; Ayodhya 3-Dham Tour Package (5D/4N)">🔱 3-Dham Circuit Package (5D/4N · All-Inclusive)</option>
          <option value="New Year 2027 Kashi &amp; Ayodhya Tour Package (4D/3N)">🎉 New Year 2027 Kashi &amp; Ayodhya Package (4D/3N)</option>
          <option value="Ayodhya Ram Mandir Full Tour Package (2D/1N)">🏯 Ayodhya Full Package (2D/1N · Hotel + Cab)</option>
          <option value="1-Day Varanasi Sightseeing Cab Package">🚖 1-Day Complete Varanasi AC Cab Sightseeing</option>
          <option value="Full Ramayana Circuit Family Package (6D/5N)">🕉️ Full Ramayana Circuit Package (6D/5N)</option>
        </select>
        <p style="margin: 4px 0 0 0; font-size: 0.78rem; color: #7f1d1d; font-weight: 600;">ℹ️ Complete Tour Packages only (Hotels + AC Cab + Sightseeing). No standalone temple pass or boat-only bookings.</p>'''
    s = replace_first(s, old_select, new_select, "index hero select")

    # 5. Trim pure pass/boat/cruise cards from Homepage "Latest Pilgrimage Insights" grid so homepage drives package reads
    cards_to_remove = [
        # Dev Deepawali VIP Boat Booking card
        r'\s*<!-- 1\. DEV DEEPAWALI 2026 -->\s*<article class="card blog-card reveal"[^>]*>.*?</article>',
        # Mangla Aarti 2026 card
        r'\s*<!-- 2\. MANGLA AARTI 2026 -->\s*<article class="card blog-card reveal"[^>]*>.*?</article>',
        # Sparsh Darshan 2026 card
        r'\s*<!-- 4\. SPARSH DARSHAN 2026 -->\s*<article class="card blog-card reveal"[^>]*>.*?</article>',
        # Ram Mandir VIP Pass card
        r'\s*<!-- 5\. RAM MANDIR VIP PASS -->\s*<article class="card blog-card reveal"[^>]*>.*?</article>',
        # Ganga Cruise Booking card
        r'\s*<!-- 6\. GANGA CRUISE BOOKING -->\s*<article class="card blog-card reveal"[^>]*>.*?</article>',
        # Kashi Vishwanath All 5 Aartis card
        r'\s*<!-- KASHI VISHWANATH ALL 5 AARTIS GUIDE 2026 -->\s*<article class="card blog-card reveal"[^>]*>.*?</article>',
    ]
    for pat in cards_to_remove:
        s_new = re.sub(pat, "", s, count=1, flags=re.S)
        if s_new == s:
            print(f"  [WARN] homepage insight card not matched: {pat[:45]}")
        s = s_new

    # Also update remaining homepage insight card teasers mentioning "VIP pass / boat booking"
    s = s.replace(
        "Complete 31st Dec Ganga Aarti boat booking, 1st Jan Kashi Vishwanath VIP Sugam Darshan &amp; Ram Mandir morning passes guide.",
        "Complete 31st Dec–2nd Jan hotel stays, private AC cab itinerary, winter Ganga Aarti timings &amp; Ayodhya darshan schedule.",
    )
    s = s.replace(
        "Experience 10 Lakh+ diyas across 84 ghats. Complete 3-day package including 3-star hotel stay, reserved boat viewing &amp; Kashi Vishwanath VIP pass.",
        "Experience 10 Lakh+ diyas across 84 ghats with verified 3-star hotel stays, private AC cab transfers &amp; multi-day Kashi itinerary.",
    )

    # 6. Replace QUICK METRICS GRID + QUICK JUMP PILLS in varanasi-yatra-master-guide
    old_metrics_and_pills = '''        <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 12px; margin-bottom: 20px;">
          <a href="kashi-vishwanath-sugam-darshan-vip-pass" style="background: #ffffff; border: 1.5px solid #fed7aa; border-radius: 10px; padding: 12px 14px; text-decoration: none; display: block; transition: transform 0.2s, box-shadow 0.2s;">
            <span style="display:block; font-size:0.75rem; color:#9ca3af; text-transform:uppercase; font-weight:600;">VIP Sugam Darshan</span>
            <strong style="color: #4a0404; font-size: 1.05rem; display: block;">₹300 / Person →</strong>
            <small style="display:block; color:#6b7280; font-size:0.75rem;">Gate 2/4 Fast Entry (~20 min)</small>
          </a>
          <a href="varanasi-ganga-aarti-boat-booking-cost" style="background: #ffffff; border: 1.5px solid #fed7aa; border-radius: 10px; padding: 12px 14px; text-decoration: none; display: block; transition: transform 0.2s, box-shadow 0.2s;">
            <span style="display:block; font-size:0.75rem; color:#9ca3af; text-transform:uppercase; font-weight:600;">Ganga Aarti Boat Ride</span>
            <strong style="color: #4a0404; font-size: 1.05rem; display: block;">₹1,500 – ₹3,500 →</strong>
            <small style="display:block; color:#6b7280; font-size:0.75rem;">Private Wooden/Motor Boat</small>
          </a>
          <a href="varanasi-airport-to-kashi-vishwanath-taxi-fare" style="background: #ffffff; border: 1.5px solid #fed7aa; border-radius: 10px; padding: 12px 14px; text-decoration: none; display: block; transition: transform 0.2s, box-shadow 0.2s;">
            <span style="display:block; font-size:0.75rem; color:#9ca3af; text-transform:uppercase; font-weight:600;">Airport to Ghat Cab</span>
            <strong style="color: #4a0404; font-size: 1.05rem; display: block;">₹850 – ₹1,200 →</strong>
            <small style="display:block; color:#6b7280; font-size:0.75rem;">Private AC Sedan (26 km)</small>
          </a>
          <a href="kashi-vishwanath-tour-package" style="background: #ffffff; border: 1.5px solid #fed7aa; border-radius: 10px; padding: 12px 14px; text-decoration: none; display: block; transition: transform 0.2s, box-shadow 0.2s;">
            <span style="display:block; font-size:0.75rem; color:#9ca3af; text-transform:uppercase; font-weight:600;">Ideal Stay Duration</span>
            <strong style="color: #4a0404; font-size: 1.05rem; display: block;">2 Nights / 3 Days →</strong>
            <small style="display:block; color:#6b7280; font-size:0.75rem;">Full Kashi & Sarnath Coverage</small>
          </a>
        </div>

        <!-- QUICK JUMP PILLS -->
        <div style="display: flex; gap: 8px; flex-wrap: wrap; margin-bottom: 18px;">
          <span style="font-size: 0.82rem; color: #6b7280; align-self: center; font-weight: 600;">Direct Booking:</span>
          <a href="kashi-vishwanath-sugam-darshan-vip-pass" style="background:#fef3c7; color:#92400e; border:1px solid #f59e0b; padding:4px 10px; border-radius:14px; font-size:0.8rem; font-weight:700; text-decoration:none;">🎫 VIP Pass (₹300)</a>
          <a href="varanasi-ganga-aarti-boat-booking-cost" style="background:#fef3c7; color:#92400e; border:1px solid #f59e0b; padding:4px 10px; border-radius:14px; font-size:0.8rem; font-weight:700; text-decoration:none;">⛵ Boat Rates</a>
          <a href="mangla-aarti-kashi-vishwanath-booking-guide" style="background:#fef3c7; color:#92400e; border:1px solid #f59e0b; padding:4px 10px; border-radius:14px; font-size:0.8rem; font-weight:700; text-decoration:none;">🔔 Mangla Aarti</a>
          <a href="varanasi-airport-to-kashi-vishwanath-taxi-fare" style="background:#fef3c7; color:#92400e; border:1px solid #f59e0b; padding:4px 10px; border-radius:14px; font-size:0.8rem; font-weight:700; text-decoration:none;">🚖 Airport Taxi</a>'''

    new_metrics_and_pills = '''        <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 12px; margin-bottom: 20px;">
          <a href="varanasi-same-day-tour-package" style="background: #ffffff; border: 1.5px solid #fed7aa; border-radius: 10px; padding: 12px 14px; text-decoration: none; display: block; transition: transform 0.2s, box-shadow 0.2s;">
            <span style="display:block; font-size:0.75rem; color:#9ca3af; text-transform:uppercase; font-weight:600;">1-Day Express Tour</span>
            <strong style="color: #4a0404; font-size: 1.05rem; display: block;">Same-Day Kashi Package →</strong>
            <small style="display:block; color:#6b7280; font-size:0.75rem;">Private AC Cab + Full Day Sightseeing</small>
          </a>
          <a href="kashi-tour-package" style="background: #ffffff; border: 1.5px solid #fed7aa; border-radius: 10px; padding: 12px 14px; text-decoration: none; display: block; transition: transform 0.2s, box-shadow 0.2s;">
            <span style="display:block; font-size:0.75rem; color:#9ca3af; text-transform:uppercase; font-weight:600;">Most Popular Stay + Cab</span>
            <strong style="color: #4a0404; font-size: 1.05rem; display: block;">2N / 3D Kashi Package →</strong>
            <small style="display:block; color:#6b7280; font-size:0.75rem;">3★/4★ Hotels + Cab + Sarnath</small>
          </a>
          <a href="ayodhya-varanasi-tour-package" style="background: #ffffff; border: 1.5px solid #fed7aa; border-radius: 10px; padding: 12px 14px; text-decoration: none; display: block; transition: transform 0.2s, box-shadow 0.2s;">
            <span style="display:block; font-size:0.75rem; color:#9ca3af; text-transform:uppercase; font-weight:600;">Twin Holy Cities</span>
            <strong style="color: #4a0404; font-size: 1.05rem; display: block;">3N / 4D Kashi + Ayodhya →</strong>
            <small style="display:block; color:#6b7280; font-size:0.75rem;">Hotels + Highway AC Cab</small>
          </a>
          <a href="ayodhya-prayagraj-varanasi-tour-package" style="background: #ffffff; border: 1.5px solid #fed7aa; border-radius: 10px; padding: 12px 14px; text-decoration: none; display: block; transition: transform 0.2s, box-shadow 0.2s;">
            <span style="display:block; font-size:0.75rem; color:#9ca3af; text-transform:uppercase; font-weight:600;">Complete 3-Dham Yatra</span>
            <strong style="color: #4a0404; font-size: 1.05rem; display: block;">4N / 5D Sacred Circuit →</strong>
            <small style="display:block; color:#6b7280; font-size:0.75rem;">Varanasi + Prayagraj + Ayodhya</small>
          </a>
        </div>

        <!-- QUICK JUMP PILLS -->
        <div style="display: flex; gap: 8px; flex-wrap: wrap; margin-bottom: 18px;">
          <span style="font-size: 0.82rem; color: #7f1d1d; align-self: center; font-weight: 700;">Full Packages Only:</span>
          <a href="kashi-tour-package" style="background:#fef3c7; color:#92400e; border:1px solid #f59e0b; padding:4px 10px; border-radius:14px; font-size:0.8rem; font-weight:700; text-decoration:none;">🛕 Kashi 3D/2N</a>
          <a href="ayodhya-tour-package" style="background:#fef3c7; color:#92400e; border:1px solid #f59e0b; padding:4px 10px; border-radius:14px; font-size:0.8rem; font-weight:700; text-decoration:none;">🚩 Ayodhya 2D/1N</a>
          <a href="ayodhya-prayagraj-varanasi-tour-package" style="background:#fef3c7; color:#92400e; border:1px solid #f59e0b; padding:4px 10px; border-radius:14px; font-size:0.8rem; font-weight:700; text-decoration:none;">🔱 3-Dham 5D/4N</a>
          <a href="hotels-in-varanasi-near-kashi-vishwanath-ghats" style="background:#fef3c7; color:#92400e; border:1px solid #f59e0b; padding:4px 10px; border-radius:14px; font-size:0.8rem; font-weight:700; text-decoration:none;">🏨 Varanasi Stays</a>'''
    s = replace_first(s, old_metrics_and_pills, new_metrics_and_pills, "index quick metrics & pills")

    # 7. Remove standalone Rudrabhishekam pitch inside guide-chapter-12 & add package-only note to accordion Q4/Q6
    s = replace_first(
        s,
        '<strong style="color: #78350f;">4. Rudrabhishekam Yajna:</strong> Chanting of Sri Rudram by 5 or 11 Vedic Pandits inside Kashi Vishwanath Dham or private ghat mandapam for health, prosperity, and peace.',
        '<strong style="color: #78350f;">4. Full Family Tour Packages Only:</strong> Note that ritual arrangements are coordinated solely inside multi-day hotel &amp; cab pilgrimage packages — we do not book standalone Rudrabhishekam or darshan passes.',
        "index chapter 12 rudrabhishek",
    )
    s = replace_first(
        s,
        'General Darshan involves joining the public queue, which can take anywhere from 1.5 to 4 hours depending on crowd levels. Sugam Darshan is a ticketed priority pass (₹300 fee) that grants direct entry via an exclusive air-conditioned VIP hallway, allowing devotees to complete darshan in under 20 minutes.',
        'General Darshan uses the public queue, while Sugam Darshan (₹300 official pass) is issued by Shri Kashi Vishwanath Trust via shrikashivishwanath.org. Please note: Kashi Dharshan books complete Tour Packages ONLY (Hotels + AC Cab + Sightseeing) — we do not sell standalone temple passes.',
        "index accordion Q4",
    )
    s = replace_first(
        s,
        'priority VIP passes. Contact our local helpline at +91 70119 60307 for instant custom itineraries.',
        'full local sightseeing and 24x7 tour coordinator assistance. Contact our helpline at +91 70119 60307 for complete all-inclusive package quotes (Hotels + AC Cabs + Sightseeing).',
        "index accordion Q6",
    )

    open(path, "w", encoding="utf-8").write(s)
    print("Updated index.html")


def update_services():
    path = "services.html"
    s = open(path, encoding="utf-8").read()

    s = replace_first(
        s,
        "<title>Kashi &amp; Ayodhya Tour Packages &amp; VIP Pass Services 2026</title>",
        "<title>Kashi &amp; Ayodhya Tour Packages 2026 | Hotels, AC Cabs &amp; Yatra</title>",
        "services title",
    )
    s = replace_first(
        s,
        '<meta name="description" content="Compare Kashi Varanasi, Ayodhya & Prayagraj tour packages from ₹2,900. All-inclusive 3★/4★ hotels, private AC cabs, VIP darshan passes & boat bookings.">',
        '<meta name="description" content="Compare complete Kashi, Varanasi, Ayodhya &amp; Prayagraj tour packages. All-inclusive 3★/4★ hotels, private AC cabs &amp; family itineraries. 4.9★ local agency.">',
        "services desc",
    )
    s = replace_first(
        s,
        '{ "@type": "Question", "name": "Can you arrange VIP or fast-track darshan?", "acceptedAnswer": { "@type": "Answer", "text": "Yes. Wherever the temple administration offers sugam / suvidha darshan, we arrange priority passes, aarti seating and senior or wheelchair assistance." } }',
        '{ "@type": "Question", "name": "Do you book standalone VIP Sugam Darshan passes, Rudrabhishek, or boat tickets?", "acceptedAnswer": { "@type": "Answer", "text": "No. Kashi Dharshan Travels books complete all-inclusive Tour Packages ONLY (3-star/4-star Hotels + Private AC Cabs + Multi-Day Sightseeing). We do not book standalone VIP passes, Rudrabhishek, Sparsh Darshan, or boat-only tickets. Official standalone passes are issued strictly via shrikashivishwanath.org." } }',
        "services faq",
    )
    s = replace_first(
        s,
        '<h3>Pooja &amp; ritual arrangements</h3>\n        <p>We arrange pandits and samagri for your sankalp, abhishek, hawan and ancestral rites.</p>\n        <ul><li>Rudrabhishek &amp; aarti sponsorship</li><li>Pind daan &amp; shraddh at Sangam</li><li>Authentic, verified purohits</li></ul>',
        '<h3>Complete Tour Coordination</h3>\n        <p>End-to-end itinerary planning across Varanasi, Ayodhya, Prayagraj &amp; Chitrakoot — full packages only.</p>\n        <ul><li>All-inclusive multi-day family &amp; group yatras</li><li>Senior-friendly pacing &amp; corridor guidance</li><li>24×7 dedicated local coordinator (no standalone tickets)</li></ul>',
        "services card",
    )

    old_vip_sec = '''<!-- High-Intent Kashi VIP Booking Services -->
<section class="section" style="background: #fffcf7; border-top: 1px solid rgba(212,175,55,0.2); border-bottom: 1px solid rgba(212,175,55,0.2);">
  <div class="container">
    <div class="center" style="max-width:700px;margin:0 auto 46px;">
      <p class="eyebrow center">Instant Kashi Bookings</p>
      <h2 style="color:var(--maroon); font-family:var(--font-display); font-size:clamp(1.8rem,3.2vw,2.4rem);">Specialized Kashi Vishwanath VIP Services</h2>
      <p class="lead">Pre-book your temple passes, river aarti boats, and airport cab transfers with transparent official pricing.</p>
    </div>
    <div class="grid cols-4">
      <div class="card svc-lg reveal" style="border: 2px solid var(--gold-soft); background:#fff;">
        <div class="ic">🎫</div>
        <h3 style="font-size:1.2rem;"><a href="kashi-vishwanath-sugam-darshan-vip-pass" style="color:var(--maroon);">Sugam Darshan VIP Pass</a></h3>
        <p style="font-size:0.92rem;">Skip 3-hour general queues with fast-track entry via Gate 2 &amp; Gate 4. Includes digital locker support.</p>
        <div style="font-weight:700; color:#b45309; margin:10px 0;">Official Fee: ₹300</div>
        <a href="kashi-vishwanath-sugam-darshan-vip-pass" class="link-arrow" style="font-weight:700; color:var(--saffron-deep);">Book VIP Pass →</a>
      </div>

      <div class="card svc-lg reveal" style="border: 2px solid var(--gold-soft); background:#fff;">
        <div class="ic">⛵</div>
        <h3 style="font-size:1.2rem;"><a href="varanasi-ganga-aarti-boat-booking-cost" style="color:var(--maroon);">Ganga Aarti Boat Booking</a></h3>
        <p style="font-size:0.92rem;">Private wooden boats, motorboats and luxury double-decker Bajra rentals for Dashashwamedh evening Aarti.</p>
        <div style="font-weight:700; color:#b45309; margin:10px 0;">Starting from ₹1,500</div>
        <a href="varanasi-ganga-aarti-boat-booking-cost" class="link-arrow" style="font-weight:700; color:var(--saffron-deep);">View Boat Rates →</a>
      </div>

      <div class="card svc-lg reveal" style="border: 2px solid var(--gold-soft); background:#fff;">
        <div class="ic">🔱</div>
        <h3 style="font-size:1.2rem;"><a href="mangla-aarti-kashi-vishwanath-booking-guide" style="color:var(--maroon);">03:00 AM Mangla Aarti</a></h3>
        <p style="font-size:0.92rem;">Sit directly inside Garbhagriha for the supreme awakening ritual of Lord Shiva. Complete quota &amp; dress guidance.</p>
        <div style="font-weight:700; color:#b45309; margin:10px 0;">Official Pass: ₹500</div>
        <a href="mangla-aarti-kashi-vishwanath-booking-guide" class="link-arrow" style="font-weight:700; color:var(--saffron-deep);">Mangla Aarti Guide →</a>
      </div>

      <div class="card svc-lg reveal" style="border: 2px solid var(--gold-soft); background:#fff;">
        <div class="ic">🚕</div>
        <h3 style="font-size:1.2rem;"><a href="varanasi-airport-to-kashi-vishwanath-taxi-fare" style="color:var(--maroon);">Airport Taxi Transfer</a></h3>
        <p style="font-size:0.92rem;">Reliable 24×7 private AC cab transfers from Varanasi Airport (VNS) to Kashi Vishwanath, Godowlia and Ghats (26 km / 45 mins).</p>
        <div style="font-weight:700; color:#b45309; margin:10px 0;">24×7 Live Quote (Sedan / SUV)</div>
        <a href="varanasi-airport-to-kashi-vishwanath-taxi-fare" class="link-arrow" style="font-weight:700; color:var(--saffron-deep);">Book Airport Cab →</a>
      </div>
    </div>
  </div>
</section>'''

    new_pkg_highlights = f'''<!-- All-Inclusive Tour Package Policy & Highlights -->
<section class="section" style="background: #fffcf7; border-top: 1px solid rgba(212,175,55,0.2); border-bottom: 1px solid rgba(212,175,55,0.2);">
  <div class="container">
    <div id="{POLICY_ID}" style="background: #fffbeb; border: 2px solid #d97706; border-left: 6px solid #7f1d1d; border-radius: 12px; padding: 18px 22px; margin: 0 auto 34px; max-width: 980px;">
      <p style="margin: 0 0 6px 0; font-weight: 800; color: #7f1d1d; font-size: 1.05rem;">📢 Booking Policy — Full All-Inclusive Tour Packages Only</p>
      <p style="margin: 0; color: #374151; font-size: 0.95rem; line-height: 1.55;">
        We specialize exclusively in <strong>complete multi-day &amp; 1-day tour packages</strong> (3★/4★ Hotels + Private AC Cab + Guided Sightseeing). We <strong>do NOT</strong> book standalone Sugam Darshan passes, Sparsh Darshan, Rudrabhishek, Mangla Aarti passes, or boat-only rides (available directly via <code>shrikashivishwanath.org</code>).
      </p>
    </div>
    <div class="center" style="max-width:700px;margin:0 auto 42px;">
      <p class="eyebrow center">All-Inclusive Yatra Plans</p>
      <h2 style="color:var(--maroon); font-family:var(--font-display); font-size:clamp(1.8rem,3.2vw,2.4rem);">Complete Kashi, Ayodhya &amp; 3-Dham Tour Packages</h2>
      <p class="lead">Select a full pilgrimage package tailored for families, couples &amp; senior citizens — verified stays and dedicated AC vehicles included.</p>
    </div>
    <div class="grid cols-4">
      <div class="card svc-lg reveal" style="border: 2px solid var(--gold-soft); background:#fff;">
        <div class="ic">🛕</div>
        <h3 style="font-size:1.2rem;"><a href="varanasi-same-day-tour-package" style="color:var(--maroon);">1-Day Kashi Express Package</a></h3>
        <p style="font-size:0.92rem;">Full-day private AC cab covering Kashi Vishwanath, Kaal Bhairav, Sankat Mochan, Sarnath &amp; Ganga Aarti.</p>
        <div style="font-weight:700; color:#b45309; margin:10px 0;">Full-Day AC Cab Package</div>
        <a href="varanasi-same-day-tour-package" class="link-arrow" style="font-weight:700; color:var(--saffron-deep);">Explore 1-Day Package →</a>
      </div>

      <div class="card svc-lg reveal" style="border: 2px solid var(--gold-soft); background:#fff;">
        <div class="ic">🏨</div>
        <h3 style="font-size:1.2rem;"><a href="kashi-tour-package" style="color:var(--maroon);">3D / 2N Kashi Package</a></h3>
        <p style="font-size:0.92rem;">Flagship Varanasi yatra with 2 nights 3★/4★ hotel stay, daily breakfast, private AC cab &amp; complete temple sightseeing.</p>
        <div style="font-weight:700; color:#b45309; margin:10px 0;">From ₹4,999 / Person</div>
        <a href="kashi-tour-package" class="link-arrow" style="font-weight:700; color:var(--saffron-deep);">View 3D/2N Package →</a>
      </div>

      <div class="card svc-lg reveal" style="border: 2px solid var(--gold-soft); background:#fff;">
        <div class="ic">🚩</div>
        <h3 style="font-size:1.2rem;"><a href="ayodhya-varanasi-tour-package" style="color:var(--maroon);">4D / 3N Kashi + Ayodhya</a></h3>
        <p style="font-size:0.92rem;">Combined Shri Kashi Vishwanath &amp; Shri Ram Mandir pilgrimage with hotels in both cities and private highway AC cab.</p>
        <div style="font-weight:700; color:#b45309; margin:10px 0;">Complete Hotel + Cab</div>
        <a href="ayodhya-varanasi-tour-package" class="link-arrow" style="font-weight:700; color:var(--saffron-deep);">View Twin-City Yatra →</a>
      </div>

      <div class="card svc-lg reveal" style="border: 2px solid var(--gold-soft); background:#fff;">
        <div class="ic">🔱</div>
        <h3 style="font-size:1.2rem;"><a href="ayodhya-prayagraj-varanasi-tour-package" style="color:var(--maroon);">5D / 4N 3-Dham Circuit</a></h3>
        <p style="font-size:0.92rem;">Varanasi, Prayagraj Triveni Sangam &amp; Ayodhya all-inclusive family tour package with hotels, AC cab &amp; guides.</p>
        <div style="font-weight:700; color:#b45309; margin:10px 0;">Most Complete Circuit</div>
        <a href="ayodhya-prayagraj-varanasi-tour-package" class="link-arrow" style="font-weight:700; color:var(--saffron-deep);">View 3-Dham Package →</a>
      </div>
    </div>
  </div>
</section>'''
    s = replace_first(s, old_vip_sec, new_pkg_highlights, "services VIP block")
    s = s.replace(
        "stays near ghats, private travel, local pandit guide and VIP darshan passes.",
        "verified 3★/4★ hotels near ghats, private AC cabs, and full sightseeing across Uttar Pradesh.",
    )
    open(path, "w", encoding="utf-8").write(s)
    print("Updated services.html")


def update_core_packages():
    # kashi-vishwanath-tour-package.html
    s = open("kashi-vishwanath-tour-package.html", encoding="utf-8").read()
    s = replace_first(
        s,
        "<title>Kashi Vishwanath Tour Package 2026 | VIP Sugam Pass &amp; Cab</title>",
        "<title>Kashi Vishwanath Tour Package 2026 | Hotel, AC Cab &amp; Yatra</title>",
        "kvtp title",
    )
    s = replace_first(
        s,
        '<meta name="description" content="Book official Kashi Vishwanath Tour Package 2026. Includes Sugam Darshan VIP pass, Mangla Aarti assistance, Annapurna Mandir &amp; AC cab. 4.9★ rated local agency.">>',
        '<meta name="description" content="Book all-inclusive Kashi Vishwanath Tour Package 2026 with verified 3★/4★ hotels, private AC cab, Sarnath sightseeing &amp; family coordination. 4.9★ local agency.">',
        "kvtp desc",
    )
    s = replace_first(
        s,
        '<span class="hero-line-2">VIP Sugam Darshan, Mangla Aarti &amp; Hotels</span>',
        '<span class="hero-line-2">All-Inclusive Hotels, Private AC Cabs &amp; Yatra</span>',
        "kvtp h1 line 2",
    )
    open("kashi-vishwanath-tour-package.html", "w", encoding="utf-8").write(s)

    # kashi-tour-package.html
    s = open("kashi-tour-package.html", encoding="utf-8").read()
    s = replace_first(
        s,
        "<title>Kashi Tour Package 2026 | VIP Kashi Darshan &amp; Ganga Aarti</title>",
        "<title>Kashi Tour Package 2026 | All-Inclusive Hotel, Cab &amp; Yatra</title>",
        "ktp title",
    )
    s = replace_first(
        s,
        '<meta name="description" content="Book official Kashi Tour Package 2026 from ₹4,999. Includes Kashi Vishwanath VIP pass, Ganga Aarti private boat, Sarnath &amp; AC cab. 4.9★ rated local agency.">',
        '<meta name="description" content="Book all-inclusive Kashi Tour Package 2026 from ₹4,999. Includes 3★/4★ hotel stay, private AC cab, Sarnath &amp; complete temple sightseeing. 4.9★ local agency.">',
        "ktp desc",
    )
    open("kashi-tour-package.html", "w", encoding="utf-8").write(s)

    # varanasi-tour-package.html
    s = open("varanasi-tour-package.html", encoding="utf-8").read()
    s = replace_first(
        s,
        '<meta name="description" content="Book official Varanasi Tour Package 2026 from ₹4,999. Includes Kashi Vishwanath VIP pass, Ganga Aarti boat ride, Sarnath & AC cab. 4.9★ rated local agency.">',
        '<meta name="description" content="Book all-inclusive Varanasi Tour Package 2026 from ₹4,999. Includes 3★/4★ hotel stay, private AC cab, Sarnath &amp; complete Kashi sightseeing. 4.9★ local agency.">',
        "vtp desc",
    )
    open("varanasi-tour-package.html", "w", encoding="utf-8").write(s)

    # ayodhya-tour-package.html
    s = open("ayodhya-tour-package.html", encoding="utf-8").read()
    s = replace_first(
        s,
        "<title>Ayodhya Tour Package 2026 | Ram Mandir VIP Darshan &amp; Cab</title>",
        "<title>Ayodhya Tour Package 2026 | Ram Mandir Yatra, Hotel &amp; Cab</title>",
        "atp title",
    )
    s = replace_first(
        s,
        '<meta name="description" content="Book official Ayodhya Tour Package 2026 from ₹2,999. Includes Ram Mandir VIP darshan, Hanuman Garhi, Kanak Bhawan & Saryu Aarti. 4.9★ local agency.">',
        '<meta name="description" content="Book complete Ayodhya Tour Package 2026 with verified hotel stay, private AC cab, Ram Mandir, Hanuman Garhi, Kanak Bhawan &amp; Saryu Aarti. 4.9★ local agency.">',
        "atp desc",
    )
    open("ayodhya-tour-package.html", "w", encoding="utf-8").write(s)
    print("Updated 4 core package pages")


def update_blog_forms():
    # New year 2027 guide options
    f1 = "blog-varanasi-ayodhya-new-year-2027-tour-package-guide.html"
    s = open(f1, encoding="utf-8").read()
    s = s.replace(
        '<option value="Kashi Vishwanath 1st Jan VIP Pass">1st Jan Kashi VIP Sugam Pass Only</option>',
        '<option value="New Year 2027 3-Dham Tour Package (5D/4N)">New Year 3-Dham Full Package (5D/4N)</option>',
    )
    s = s.replace(
        '<option value="31st Dec Ganga Aarti Private Boat">31st Dec Ganga Aarti Private Boat</option>',
        '<option value="1-Day Kashi Sightseeing AC Cab Package">1-Day Kashi AC Cab Sightseeing</option>',
    )
    open(f1, "w", encoding="utf-8").write(s)

    # Dec 2026 guide options
    f2 = "blog-varanasi-ayodhya-december-winter-tour-package-guide.html"
    s2 = open(f2, encoding="utf-8").read()
    s2 = s2.replace(
        '<option value="1-Day Kashi or Ayodhya Same Day Cab">1-Day Same Day Cab + VIP Pass</option>',
        '<option value="1-Day Kashi or Ayodhya Sightseeing Cab Package">1-Day Same Day Sightseeing AC Cab</option>',
    )
    open(f2, "w", encoding="utf-8").write(s2)

    # Prayagraj Magh Mela guide options
    f3 = "blog-prayagraj-magh-mela-2027-makar-sankranti-snan-dates-guide.html"
    s3 = open(f3, encoding="utf-8").read()
    s3 = s3.replace(
        '<option value="Prayagraj Sangam Day Tour (Cab + Boat)">Prayagraj Sangam Day Tour (Cab + Boat)</option>',
        '<option value="Prayagraj Sangam Same Day Cab Package">Prayagraj Sangam Same-Day AC Cab Package</option>',
    )
    open(f3, "w", encoding="utf-8").write(s3)
    print("Updated blog form selects")


def inject_policy_banner_into_pass_guides():
    injected = 0
    for fname in PASS_GUIDE_FILES:
        if not os.path.exists(fname):
            print(f"  [MISS] {fname}")
            continue
        s = open(fname, encoding="utf-8").read()
        if POLICY_ID in s:
            continue

        # Strategy:
        # 1) If <div class="featured-image-container" or <div class="post-hero" exists right below H1, insert before it
        # 2) Else insert right after the first </h1> (or after </h1> followed by a short <p ...>...</p>)
        # 3) Always replace standalone BOOKING CTA BOX if present
        cta_pat = re.compile(
            r'<!--\s*BOOKING CTA BOX\s*-->.*?<div[^>]*>.*?</div>\s*', re.S
        )
        new_cta = '''<!-- BOOKING CTA BOX -->
    <div style="background: var(--maroon); color: #fff; padding: 32px; border-radius: 16px; text-align: center; margin: 44px 0;">
      <h3 style="color: #fde68a; font-size: 1.75rem; margin-top: 0; margin-bottom: 12px; font-family: var(--font-display);">Looking for a Complete Kashi Tour Package?</h3>
      <p style="font-size: 1.05rem; max-width: 650px; margin: 0 auto 22px; color: #fef3c7;">Note: We book <strong>complete multi-day &amp; 1-day Tour Packages ONLY</strong> (Verified Hotels + Private AC Cab + Sightseeing). We do not book standalone darshan passes, Rudrabhishek, or boat-only tickets.</p>
      <a href="https://wa.me/917011960307?text=Har%20Har%20Mahadev!%20I%20want%20to%20book%20a%20Complete%20All-Inclusive%20Kashi%20Tour%20Package%20(Hotel%20%2B%20AC%20Cab%20%2B%20Sightseeing)." target="_blank" rel="noopener" style="background: #25d366; color: #fff; font-weight: 700; padding: 14px 28px; border-radius: 8px; text-decoration: none; display: inline-block; font-size: 1.05rem;">💬 WhatsApp for Full Tour Package (+91 70119 60307)</a>
    </div>
'''
        if "BOOKING CTA BOX" in s:
            s = cta_pat.sub(new_cta, s, count=1)

        if '<div class="featured-image-container"' in s:
            s = s.replace(
                '<div class="featured-image-container"',
                POLICY_BANNER_HTML + '\n\n  <div class="featured-image-container"',
                1,
            )
            injected += 1
        elif '<div class="post-hero' in s:
            s = s.replace(
                '<div class="post-hero',
                POLICY_BANNER_HTML + '\n\n    <div class="post-hero',
                1,
            )
            injected += 1
        elif "</h1>" in s:
            s = s.replace("</h1>", "</h1>\n\n" + POLICY_BANNER_HTML, 1)
            injected += 1
        else:
            print(f"  [WARN] Could not place banner in {fname}")

        open(fname, "w", encoding="utf-8").write(s)
    print(f"Injected policy banner into {injected}/{len(PASS_GUIDE_FILES)} pass/boat/darshan guide files")


def sanitize_all_wa_links_and_buttons():
    """
    Ensure zero WhatsApp links anywhere on the site ask to book standalone
    Sugam Pass, Sparsh Darshan, Rudrabhishek, Mangla Aarti, or Boat-Only rides.
    """
    standalone_keywords = [
        "sugam",
        "sparsh",
        "mangla",
        "rudra",
        "vip pass",
        "private ganga aarti boat",
        "aarti boat",
        "vip boat",
        "reserve a boat",
        "book a boat",
        "book a private boat",
        "ganga cruise",
        "sunrise boat",
        "chhath puja boat",
        "dev deepawali boat",
        "boat",
        "vip darshan",
    ]
    anchor_pat = re.compile(r'(<a\b[^>]*href=")(https://wa\.me/917011960307\?text=[^"]*)("[^>]*>)(.*?)(</a>)', re.S)
    changed_files = 0
    changed_links = 0

    for fname in sorted(glob.glob("*.html")):
        s = open(fname, encoding="utf-8").read()
        orig = s

        def repl(m):
            nonlocal changed_links
            prefix, url, mid, label, suffix = m.groups()
            dec_url = urllib.parse.unquote(url).lower()
            clean_label = re.sub(r"<[^>]+>", "", label).strip().lower()

            # Check if link asks for standalone pass / boat / sparsh / rudrabhishek / vip pass / aarti
            # Exempt links that ALREADY explicitly say "Complete All-Inclusive" with "Hotel" and "AC Cab"
            if "(hotel + ac cab + sightseeing)" in dec_url:
                return m.group(0)

            hit = any(k in dec_url for k in standalone_keywords) or any(
                k in clean_label
                for k in [
                    "book sugam",
                    "book mangla",
                    "book boat",
                    "book vip pass",
                    "reserve boat",
                ]
            )
            if hit:
                changed_links += 1
                if "ayodhya" in fname or "ram-mandir" in fname:
                    new_url = AYODHYA_PKG_WA
                elif "mathura" in fname:
                    new_url = MATHURA_PKG_WA
                else:
                    new_url = FULL_PKG_WA

                new_label = label
                if any(
                    k in clean_label
                    for k in [
                        "book sugam",
                        "book mangla",
                        "book boat",
                        "book vip pass",
                        "reserve",
                    ]
                ):
                    new_label = "💬 WhatsApp for Full Tour Package (+91 70119 60307)"
                elif "whatsapp us" in clean_label or "whatsapp inquiry" in clean_label or "whatsapp instant" in clean_label or "whatsapp booking" in clean_label or "chhath booking" in clean_label or "whatsapp helpline" in clean_label:
                    new_label = "💬 Full Tour Package Inquiry (+91 70119 60307)"

                return prefix + new_url + mid + new_label + suffix
            return m.group(0)

        s = anchor_pat.sub(repl, s)
        if s != orig:
            open(fname, "w", encoding="utf-8").write(s)
            changed_files += 1

    print(f"Sanitized {changed_links} standalone WhatsApp links across {changed_files} HTML files")


def update_footer_quick_services():
    new_block = '''  <div class="foot-quick-services" style="border-top:1px solid rgba(255,255,255,0.12); padding:16px 0; margin-top:28px;">
    <div class="container" style="display:flex; flex-wrap:wrap; gap:10px 16px; align-items:center; justify-content:center; font-size:0.86rem; text-align:center;">
      <span style="color:var(--gold-soft, #f59e0b); font-weight:700; text-transform:uppercase; letter-spacing:0.8px; font-size:0.78rem;">🛕 Full Tour Packages Only:</span>
      <a href="kashi-tour-package" style="color:#FCEFD9; text-decoration:none; font-weight:700;">Kashi 3D/2N Tour Package</a>
      <span style="color:rgba(255,255,255,0.25);">•</span>
      <a href="varanasi-tour-package" style="color:#FCEFD9; text-decoration:none;">Varanasi Tour Package</a>
      <span style="color:rgba(255,255,255,0.25);">•</span>
      <a href="kashi-vishwanath-tour-package" style="color:#FCEFD9; text-decoration:none;">Kashi Vishwanath Package</a>
      <span style="color:rgba(255,255,255,0.25);">•</span>
      <a href="ayodhya-tour-package" style="color:#FCEFD9; text-decoration:none;">Ayodhya Ram Mandir Tour</a>
      <span style="color:rgba(255,255,255,0.25);">•</span>
      <a href="ayodhya-varanasi-tour-package" style="color:#FCEFD9; text-decoration:none;">Kashi + Ayodhya (4D/3N)</a>
      <span style="color:rgba(255,255,255,0.25);">•</span>
      <a href="ayodhya-prayagraj-varanasi-tour-package" style="color:#FCEFD9; text-decoration:none;">3-Dham Circuit (5D/4N)</a>
      <span style="color:rgba(255,255,255,0.25);">•</span>
      <a href="full-ramayana-circuit-tour-package" style="color:#FCEFD9; text-decoration:none;">Ramayana Circuit (6D/5N)</a>
      <span style="color:rgba(255,255,255,0.25);">•</span>
      <a href="mathura-vrindavan-tour-package" style="color:#FCEFD9; text-decoration:none;">Mathura Vrindavan Tour</a>
      <span style="color:rgba(255,255,255,0.25);">•</span>
      <a href="hotels-in-varanasi-near-kashi-vishwanath-ghats" style="color:#FCEFD9; text-decoration:none;">Hotels in Varanasi</a>
      <span style="color:rgba(255,255,255,0.25);">•</span>
      <a href="blog-varanasi-ayodhya-december-winter-tour-package-guide" style="color:#FCEFD9; text-decoration:none;">Dec 2026 Winter Yatra</a>
    </div>
  </div>'''

    foot_pat = re.compile(r'  <div class="foot-quick-services"[^>]*>.*?</div>\s*</div>', re.S)
    count = 0
    for fname in sorted(glob.glob("*.html")):
        s = open(fname, encoding="utf-8").read()
        if "foot-quick-services" in s:
            s_new = foot_pat.sub(new_block, s, count=1)
            if s_new != s:
                open(fname, "w", encoding="utf-8").write(s_new)
                count += 1
    print(f"Updated foot-quick-services in {count} HTML files")


def update_sitemap_and_llms():
    # Update sitemap.xml
    sm = open("sitemap.xml", encoding="utf-8").read()
    # Update lastmod to 2026-12-09
    sm = re.sub(r"<lastmod>\d{4}-\d{2}-\d{2}</lastmod>", "<lastmod>2026-12-09</lastmod>", sm)

    # Lower priority of standalone pass/boat/aarti/sparsh info guides so full packages dominate
    low_priority_slugs = {f.replace(".html", "") for f in PASS_GUIDE_FILES}
    high_priority_pkgs = {
        "kashi-tour-package",
        "varanasi-tour-package",
        "ayodhya-tour-package",
        "ayodhya-varanasi-tour-package",
        "ayodhya-prayagraj-varanasi-tour-package",
        "kashi-vishwanath-tour-package",
        "full-ramayana-circuit-tour-package",
        "services",
    }

    def tune_url(m):
        block = m.group(0)
        loc_m = re.search(r"<loc>https://www\.kashidharshan\.com/([^<]*)</loc>", block)
        if not loc_m:
            return block
        slug = loc_m.group(1)
        if slug in low_priority_slugs:
            return re.sub(r"<priority>[^<]+</priority>", "<priority>0.55</priority>", block)
        if slug in high_priority_pkgs:
            return re.sub(r"<priority>[^<]+</priority>", "<priority>0.95</priority>", block)
        return block

    sm = re.sub(r"  <url>.*?</url>", tune_url, sm, flags=re.S)
    open("sitemap.xml", "w", encoding="utf-8").write(sm)
    print("Updated sitemap.xml priorities & lastmod")

    # Update llms.txt
    llms = open("llms.txt", encoding="utf-8").read()
    llms = replace_first(
        llms,
        "The agency specializes in end-to-end holy yatras, priority Kashi Vishwanath VIP Sugam Darshan passes, private evening Ganga Aarti boat reservations, Subah-e-Banaras sunrise tours, and multi-city sacred circuits across Varanasi, Ayodhya, Prayagraj, and Chitrakoot.",
        "The agency specializes EXCLUSIVELY in complete, all-inclusive multi-day and 1-day Tour Packages (3★/4★ hotels, private AC cabs, and guided multi-city sightseeing across Varanasi, Ayodhya, Prayagraj, Chitrakoot, and Mathura-Vrindavan). IMPORTANT BOOKING POLICY: Kashi Dharshan Travels does NOT sell or book standalone VIP Sugam Darshan passes, Sparsh Darshan tickets, Rudrabhishek pujas, Mangla Aarti tickets, or boat-only tickets (standalone temple tickets are issued strictly via shrikashivishwanath.org).",
        "llms summary",
    )
    llms = llms.replace(
        "- [Kashi Vishwanath VIP Sugam Darshan Pass](https://www.kashidharshan.com/kashi-vishwanath-sugam-darshan-vip-pass): Official protocol assistance for priority entry bypassing general 2-3 hour queues, with special wheelchair and golf-cart support for senior citizens.",
        "- [Kashi Vishwanath Darshan Rules Guide](https://www.kashidharshan.com/kashi-vishwanath-sugam-darshan-vip-pass): Informational temple gate & dress-code guide for travelers. Note: Standalone passes are booked only via shrikashivishwanath.org; Kashi Dharshan arranges full hotel+cab tour packages only.",
    )
    llms = llms.replace(
        "- [Varanasi Ganga Aarti Boat Booking](https://www.kashidharshan.com/varanasi-ganga-aarti-boat-booking-cost): Guaranteed front-row private row boats, motorboats, and luxury Bajra seating at Dashashwamedh Ghat.",
        "- [Varanasi Ganga Aarti Boating Guide](https://www.kashidharshan.com/varanasi-ganga-aarti-boat-booking-cost): Informational timing & ghat viewing guide (coordinated inside complete multi-day tour packages only — no standalone boat-only bookings).",
    )
    open("llms.txt", "w", encoding="utf-8").write(llms)
    print("Updated llms.txt")


if __name__ == "__main__":
    update_index()
    update_services()
    update_core_packages()
    update_blog_forms()
    inject_policy_banner_into_pass_guides()
    sanitize_all_wa_links_and_buttons()
    update_footer_quick_services()
    update_sitemap_and_llms()
    print("ALL PIVOT UPDATES COMPLETE.")
