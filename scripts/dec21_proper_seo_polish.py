#!/usr/bin/env python3
"""
Dec 21, 2026 Proper SEO Polish & Conversion Consistency:
1. Eliminate all remaining VIP pass / Sugam pass / Boat booking promises across all 81 active pages
   (city departure pages, Ayodhya/Varanasi/Mathura/Vindhyachal guides, budget planner, hotel guide, etc.).
2. Standardize JSON-LD logo -> assets/logo.webp & refresh dateModified on modified active pages.
3. Upgrade remaining evergreen tour package titles from 2026 -> 2027 (strict 35-61c titles & 120-160c desc).
4. Enrich 5 thin city guides (vindhyachal-guide, mathura-guide, naimisharanya-guide, chitrakoot-guide,
   prayagraj-guide) + blog-ayodhya-ram-mandir-pratishtha-dwadashi-january-2027-guide to 750+ words.
5. Upgrade mobile sticky WhatsApp CTAs sitewide to specify Complete All-Inclusive Tour Packages.
6. Update sitemap.xml lastmod -> 2026-12-21.
"""

import glob
import html
import os
import re

BASE_DIR = "/Users/rishabhjaiswal/.gemini/antigravity/scratch/kashidharshan"
os.chdir(BASE_DIR)

MOBILE_PKG_WA = "https://wa.me/917011960307?text=Har%20Har%20Mahadev!%20I%20want%20to%20enquire%20about%20a%20Complete%20All-Inclusive%20Tour%20Package%20(Hotels%20%2B%20AC%20Cab%20%2B%20Sightseeing)."


def active_html_files():
    return [
        f
        for f in sorted(glob.glob("*.html"))
        if not f.startswith("google")
        and "noindex" not in open(f, encoding="utf-8").read().lower()
    ]


def clean_remaining_pass_boat_copy_and_logos():
    exact_repls = [
        # Ayodhya city departure template banner
        (
            "Get complete details on Shri Ram Janmabhoomi Mandir VIP passes, Hanuman Garhi, Kanak Bhawan, Saryu Aarti, and 1-day itinerary in our dedicated Ayodhya guide.",
            "Explore verified 3★/4★ hotels, private AC cab routes, Ram Mandir timings, Hanuman Garhi, Kanak Bhawan &amp; Saryu Aarti inside our Complete Ayodhya Tour Packages.",
        ),
        (
            "Get complete details on Shri Ram Janmabhoomi Mandir VIP passes, Hanuman Garhi, Kanak Bhawan, Saryu Aarti, and",
            "Explore verified hotels, private AC cab routes, Ram Mandir timings, Hanuman Garhi &amp; Saryu Aarti",
        ),
        # ayodhya-dharshan-tour-package.html
        (
            "Sugam darshan/VIP passes will be managed and provided according to temple trust slot availability.",
            "Note: Standalone darshan passes are issued solely via official temple trust portals; our packages cover all-inclusive Hotels, AC Cabs &amp; local tour coordination.",
        ),
        # ayodhya-same-day-tour.html
        (
            "Are entry fees and VIP passes included in the price?",
            "What is included in our Ayodhya Tour Package price?",
        ),
        (
            "Any government entry tickets/VIP passes will be clearly quoted upfront.",
            "Hotels (on multi-day plans), private AC vehicle, driver allowance, tolls &amp; full sightseeing coordination are included; personal pooja expenses remain extra.",
        ),
        # ayodhya-varanasi-tour-package.html form placeholder
        (
            'placeholder="Tell us if you require Kashi boat bookings or senior citizen support"',
            'placeholder="Share preferred hotel tier (3★/4★), group size &amp; senior citizen needs"',
        ),
        # ayodhya-guide.html
        (
            "Shri Ram Janmabhoomi Mandir &amp; VIP Pass",
            "Shri Ram Janmabhoomi Mandir Darshan &amp; Timings",
        ),
        (
            "Shri Ram Janmabhoomi Mandir & VIP Pass",
            "Shri Ram Janmabhoomi Mandir Darshan & Timings",
        ),
        (
            "obtain pre-booked <strong>Sugam Darshan (VIP Passes)</strong> to bypass long queues.",
            "book darshan slots on the official trust portal while Kashi Dharshan arranges your complete Hotels + Private AC Cab itinerary.",
        ),
        (
            "How to book Shri Ram Janmabhoomi VIP Sugam Darshan pass in Ayodhya?",
            "How does Kashi Dharshan plan a complete Ayodhya family tour package?",
        ),
        (
            "VIP Sugam Darshan and Aarti passes can be booked through the official Shri Ram Janmabhoomi Teerth Kshetra portal or arranged through our Ayodhya yatra coordinators with priority entry assistance.",
            "Standalone Sugam passes are issued directly via the Shri Ram Janmabhoomi Teerth Kshetra trust portal; Kashi Dharshan specializes strictly in complete multi-day Tour Packages (Hotels + AC Cab + Guided Sightseeing).",
        ),
        # varanasi-guide.html
        (
            "Shri Kashi Vishwanath Mandir &amp; VIP Sugam Pass",
            "Shri Kashi Vishwanath Dham Corridor &amp; Timings",
        ),
        (
            "Shri Kashi Vishwanath Mandir & VIP Sugam Pass",
            "Shri Kashi Vishwanath Dham Corridor & Timings",
        ),
        # mathura-guide.html
        (
            "Shri Krishna Janmabhoomi, Bankey Bihari VIP pass, Prem Mandir light show, and Yamuna Aarti packages",
            "Shri Krishna Janmabhoomi, Banke Bihari Temple, Prem Mandir light show, and Yamuna Aarti multi-day packages",
        ),
        # patna-to-ayodhya-tour-package.html
        (
            "using our VIP Sugam passes to bypass queues.",
            "with smooth local coordinator guidance &amp; comfortable arrival scheduling.",
        ),
        # hotels-in-varanasi-near-kashi-vishwanath-ghats.html
        (
            "🎫 Bundle Hotel with VIP Sugam Darshan",
            "🏨 Bundle Hotel With Private AC Cab &amp; Sightseeing",
        ),
        # destinations.html
        (
            "Take VIP Sugam Darshan at Shri Kashi Vishwanath Dham, glide a",
            "Visit Shri Kashi Vishwanath Dham with verified hotel stays, private AC cabs, and guided local sightseeing —",
        ),
        # blog-ayodhya-tour-cost-budget-planner.html
        (
            "₹3,000 (VIP passes + Reserved Aarti seats)",
            "Included in Multi-Day Tour Planning",
        ),
        (
            "with wheelchair access and pre-arranged VIP passes",
            "with lift-equipped 3★/4★ hotels, private AC Innova &amp; wheelchair corridor guidance",
        ),
        # blog-varanasi-dev-deepawali-tour-package-2026-complete-itinerary-cost.html
        (
            "3-Day Yatra Cost, VIP Boat Booking &amp; Itinerary",
            "3-Day Yatra Cost, Hotels, AC Cab &amp; Itinerary",
        ),
        # blog-varanasi-dev-deepawali-2026-traffic-advisory-parking-boat-safety-rules.html
        (
            "with boat and VIP pass?",
            "with verified hotel &amp; AC cab?",
        ),
        # blog-ayodhya-deepotsav-kashi-dev-deepawali-tour-package-2026.html
        (
            "Combined Yatra, VIP Passes &amp; Boat Booking",
            "Combined Hotel, AC Cab &amp; Family Itinerary",
        ),
        # blog-ayodhya-ram-mandir-pratishtha-dwadashi-january-2027-guide.html
        (
            "Ram Mandir Sugam VIP pass guidance, heated Ram Path stays &amp; combined Magh Mela",
            "heated Ram Path hotel stays, private AC cabs &amp; combined Magh Mela",
        ),
        (
            "Kashi Vishwanath VIP Sugam Darshan",
            "Kashi Vishwanath Dham Family Tour",
        ),
        # blog-varanasi-ayodhya-december-winter-tour-package-guide.html
        (
            "Kashi Vishwanath VIP Sugam passes, Ram Mandir slots, heated hotels",
            "complete Kashi &amp; Ayodhya sightseeing, heated 3★/4★ hotels, private AC cabs",
        ),
        # blog-varanasi-ayodhya-new-year-2027-tour-package-guide.html
        (
            "1st January Kashi Vishwanath VIP Sugam Darshan, and Ayodhya Ram Mandir",
            "1st January Kashi Vishwanath Dham visit, private AC cabs, and Ayodhya Ram Mandir",
        ),
        # blog.html & index.html img alt strings
        (
            "Ram Mandir Pratishtha Dwadashi 2027 Dates &amp; VIP Pass",
            "Ram Mandir Pratishtha Dwadashi 2027 Complete Family Tour Plan",
        ),
        (
            "Dev Deepawali Varanasi Tour Package 2026 84 Ghats Boat Booking",
            "Dev Deepawali Varanasi 3-Day Family Tour Package Hotel and Cab",
        ),
    ]

    files_modified = 0
    for f in active_html_files():
        s = open(f, encoding="utf-8").read()
        orig = s

        # Standardize schema logo.png -> logo.webp
        s = s.replace("https://www.kashidharshan.com/assets/logo.png", "https://www.kashidharshan.com/assets/logo.webp")

        # Upgrade mobile sticky CTA WhatsApp links
        s = s.replace(
            "https://wa.me/917011960307?text=Har%20Har%20Mahadev!%20I%20am%20on%20website%20and%20want%20instant%20tour%20package%20details",
            MOBILE_PKG_WA,
        )

        # Apply exact residual pass/boat cleanup
        for old_str, new_str in exact_repls:
            if old_str in s:
                s = s.replace(old_str, new_str)

        # Bump dateModified if schema contains blogPosting dateModified
        s = re.sub(
            r'"dateModified":\s*"2026-12-(?:0[1-9]|1[0-7])[^"]*"',
            '"dateModified": "2026-12-21T15:00:00+05:30"',
            s,
        )

        if s != orig:
            open(f, "w", encoding="utf-8").write(s)
            files_modified += 1

    print(f"Cleaned remaining pass/boat copy, standardized logo.webp & sticky WA CTAs across {files_modified} active files")


def upgrade_evergreen_titles_to_2027():
    # Update remaining evergreen package titles/descriptions from 2026 -> 2027 (strict 35-61c / 120-160c)
    meta_updates = {
        "ahmedabad-to-ayodhya-tour-package.html": (
            "Ahmedabad to Ayodhya Tour Package 2027 | Hotel &amp; AC Cab",
            "Book Ahmedabad to Ayodhya family tour package 2027. Includes verified 3★/4★ hotel stay, private AC cab, Ram Mandir &amp; Hanuman Garhi sightseeing. 4.9★ agency.",
        ),
        "bengaluru-to-ayodhya-tour-package.html": (
            "Bengaluru to Ayodhya Tour Package 2027 | Ram Mandir Yatra",
            "Book Bengaluru to Ayodhya family tour package 2027. Includes 3★/4★ hotel stay, private AC cab, Ram Mandir &amp; Hanuman Garhi sightseeing. 4.9★ rated agency.",
        ),
        "chennai-to-ayodhya-tour-package.html": (
            "Chennai to Ayodhya Tour Package 2027 | Hotel &amp; Cab Yatra",
            "Book Chennai to Ayodhya tour package 2027. Includes 3★/4★ hotel stays, private AC cab, Ram Mandir, Saryu Ghat &amp; family coordinator. 4.9★ agency.",
        ),
        "delhi-to-ayodhya-tour-package.html": (
            "Delhi to Ayodhya Tour Package 2027 | Hotel &amp; AC Cab Tour",
            "Book Delhi to Ayodhya tour package 2027. Includes verified 3★/4★ hotel stay, private AC cab &amp; complete Ayodhya family sightseeing. 4.9★ rated agency.",
        ),
        "hyderabad-to-ayodhya-tour-package.html": (
            "Hyderabad to Ayodhya Tour Package 2027 | Hotel &amp; AC Cab",
            "Book Hyderabad to Ayodhya family tour package 2027. Verified 3★/4★ hotel stays, private AC cab, Ram Mandir &amp; Hanuman Garhi sightseeing. 4.9★ local agency.",
        ),
        "kolkata-to-ayodhya-tour-package.html": (
            "Kolkata to Ayodhya Tour Package 2027 | Hotel &amp; AC Cab Yatra",
            "Book Kolkata to Ayodhya tour package 2027. Verified 3★/4★ hotel stays, private AC cab, Ram Mandir, Hanuman Garhi &amp; Saryu Ghat tour. 4.9★ local agency.",
        ),
        "mumbai-to-ayodhya-tour-package.html": (
            "Mumbai to Ayodhya Tour Package 2027 | Hotel &amp; AC Cab Tour",
            "Book Mumbai to Ayodhya family tour package 2027. Includes 3★/4★ hotel stay, private AC cab, Ram Mandir, Kanak Bhawan &amp; Saryu Ghat. 4.9★ agency.",
        ),
        "patna-to-ayodhya-tour-package.html": (
            "Patna to Ayodhya Tour Package 2027 | Family Hotel &amp; Cab",
            "Book Patna to Ayodhya family tour package 2027. Includes verified hotel stays, private AC cab, Ram Mandir, Hanuman Garhi &amp; Kanak Bhawan. 4.9★ local agency.",
        ),
        "ayodhya-dharshan-tour-package.html": (
            "Ayodhya Tour Package 2027: 3-Day Ram Mandir Yatra &amp; Hotel",
            "Book 3-Day Ayodhya tour package 2027. Includes verified hotels, private AC cab, Ram Mandir, Hanuman Garhi, Kanak Bhawan &amp; Saryu Ghat. 4.9★ agency.",
        ),
        "ayodhya-prayagraj-tour-package.html": (
            "Ayodhya Prayagraj Tour Package 2027 | 3-Day Yatra &amp; Cab",
            "Book 3-Day Ayodhya Prayagraj tour package 2027. Includes Ram Mandir, Triveni Sangam, verified 3★/4★ hotels &amp; private AC cab sightseeing. 4.9★ agency.",
        ),
        "ayodhya-prayagraj-chitrakoot-varanasi-tour-package.html": (
            "Kashi Prayagraj Chitrakoot Ayodhya Package 2027 (6 Days)",
            "Book 6-Day Kashi, Prayagraj, Chitrakoot &amp; Ayodhya tour package 2027 with verified 3★/4★ hotels, private AC cab &amp; complete family sightseeing.",
        ),
        "ayodhya-same-day-tour.html": (
            "Ayodhya 1-Day Sightseeing Package 2027 | Ram Mandir Yatra",
            "Book Ayodhya 1-Day guided tour package 2027 covering Ram Mandir, Hanuman Garhi, Kanak Bhawan &amp; Saryu Ghat with private AC car. 4.9★ rated local agency.",
        ),
        "lucknow-to-ayodhya-same-day-tour-package.html": (
            "Lucknow to Ayodhya Day Tour Package 2027 | Private AC Cab",
            "Book Lucknow to Ayodhya guided tour package 2027 with private AC cab pickup, Ram Mandir, Hanuman Garhi &amp; Kanak Bhawan sightseeing. 4.9★ agency.",
        ),
        "varanasi-same-day-tour-package.html": (
            "Varanasi Same Day Tour Package 2027 | Complete Kashi Yatra",
            "Book 1-Day Varanasi sightseeing package 2027 covering Kashi Vishwanath Dham, Kaal Bhairav, Sankat Mochan &amp; Sarnath by private AC cab. 4.9★ agency.",
        ),
        "chitrakoot-tour-package.html": (
            "Chitrakoot Tour Package 2027: Kamadgiri &amp; Ramghat Yatra",
            "Book Chitrakoot family tour package 2027 covering Kamadgiri Parikrama, Ramghat, Gupt Godavari &amp; Hanuman Dhara with hotels &amp; AC cab. 4.9★ agency.",
        ),
        "prayagraj-tour-package.html": (
            "Prayagraj Tour Package 2027: Triveni Sangam &amp; Kashi",
            "Book Prayagraj Triveni Sangam family tour package 2027 covering Bade Hanuman Temple, Akshayavat, Anand Bhawan &amp; Kashi option with AC cab. 4.9★.",
        ),
        "mathura-tour-package.html": (
            "Mathura Vrindavan Tour Packages 2027 | Hotel &amp; AC Cab",
            "Book Mathura Vrindavan tour package 2027 with verified hotel stay, private AC cab, Shri Krishna Janmabhoomi, Dwarkadhish Temple &amp; Vishram Ghat. 4.9★.",
        ),
        "vrindavan-tour-package.html": (
            "Vrindavan Tour Package 2027 | Hotel, Cab &amp; Braj Yatra",
            "Book Vrindavan Tour Package 2027 with verified hotel stay, private AC cab, Banke Bihari Temple, Prem Mandir, ISKCON &amp; Nidhivan sightseeing. 4.9★ agency.",
        ),
        "naimisharanya-tour-package.html": (
            "Naimisharanya Tour Package 2027: Chakra Tirth Yatra",
            "Book Naimisharanya family tour package 2027 covering Chakra Tirth, Maa Lalita Devi Shaktipeeth &amp; Vyas Gaddi with hotel &amp; private AC cab. 4.9★.",
        ),
        "vindhyachal-tour-package.html": (
            "Vindhyachal Tour Package 2027: Trikon Parikrama Guide",
            "Book Vindhyachal Tour Package 2027 with private AC cab, Maa Vindhyavasini, Ashtabhuja Devi, Kali Khoh Trikon Parikrama &amp; local coordinator. 4.9★.",
        ),
        "mathura-vrindavan-tour-package.html": (
            "Mathura Vrindavan Tour Package 2027 | Hotel &amp; AC Cab",
            "Book 3-Day Mathura Vrindavan family tour package 2027 covering Krishna Janmabhoomi, Banke Bihari, Prem Mandir &amp; Govardhan with hotel &amp; AC cab.",
        ),
    }

    updated = 0
    for fname, (nt, nd) in meta_updates.items():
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
        updated += 1
    print(f"Upgraded {updated} evergreen commercial titles & descriptions for 2027")


def enrich_thin_guides():
    guides = {
        "vindhyachal-guide.html": (
            "vindhyachal-tour-package",
            "Vindhyachal Dham Planning Essentials: Route, Rail Access &amp; Full Package Guide",
            "Vindhyachal Shaktipeeth lies ~75 km southwest of Varanasi (~2 hours via NH-19/Mirzapur highway), making it ideal inside a 1-day excursion bundled within our 3-Day/4-Day Kashi Tour Packages.",
            [
                ("Nearest Airport", "Lal Bahadur Shastri International Airport, Varanasi (VNS) — ~85 km (~2 hrs 15 mins drive)."),
                ("Nearest Railway Station", "Vindhyachal Station (BDL) is 1 km from Maa Vindhyavasini temple; Mirzapur (MZP) is 8 km away."),
                ("Complete Trikon Sequence", "Maa Vindhyavasini Dham -> Kali Khoh Temple -> Ashtabhuja Devi Mandir (best done mornings between 06:00 AM and 11:30 AM)."),
                ("Package Combination", "Combine Vindhyachal Shaktipeeth cleanly with <a href=\"kashi-tour-package\" style=\"color:#7f1d1d; font-weight:700;\">Kashi 3D/2N Tour Package</a> or <a href=\"prayagraj-tour-package\" style=\"color:#7f1d1d; font-weight:700;\">Prayagraj Triveni Sangam Tour</a>."),
            ],
        ),
        "mathura-guide.html": (
            "mathura-vrindavan-tour-package",
            "Mathura Dham Travel Logistics: Connectivity, Best Stay Zones &amp; Braj Packages",
            "Located ~145 km from New Delhi along the Yamuna Expressway and 55 km from Agra, Mathura pairs seamlessly with Vrindavan and Govardhan inside a 2-Day or 3-Day family package.",
            [
                ("Nearest Rail &amp; Air Links", "Mathura Junction (MTJ) connects directly to Delhi, Mumbai, Jaipur, and Agra; Delhi IGI Airport is ~3 hours via Yamuna Expressway."),
                ("Morning &amp; Evening Darshan Windows", "Shri Krishna Janmabhoomi opens early mornings (05:00 AM–12:00 PM) and evenings (04:00 PM–09:30 PM); mobile phones &amp; leather belts stay in lockers outside."),
                ("Recommended Stays", "Choose family hotels along Bhuteshwar Road, Dampier Nagar, or Vrindavan Parikrama Marg with clean lifts and dedicated cab parking."),
                ("Recommended Package", "Explore our all-inclusive <a href=\"mathura-vrindavan-tour-package\" style=\"color:#7f1d1d; font-weight:700;\">3-Day Mathura Vrindavan Family Package</a> (Hotels + Private AC Cab)."),
            ],
        ),
        "naimisharanya-guide.html": (
            "naimisharanya-tour-package",
            "Naimisharanya Tapobhumi Planning Guide: Access From Lucknow &amp; Stay Tips",
            "Situated ~95 km north of Lucknow in Sitapur district along the sacred Gomti River, Naimisharanya is a serene forest pilgrimage ideal for families seeking spiritual calm and Puranic heritage.",
            [
                ("Nearest Airport &amp; Railheads", "Chaudhary Charan Singh Airport, Lucknow (LKO) is ~100 km (~2.5 hrs via Sitapur highway); Naimisharanya (NM) &amp; Sitapur City stations serve nearby trains."),
                ("Key Temple Sequence", "Begin with Chakra Tirth snan/darshan, then Maa Lalita Devi Shakti Peeth, Hanuman Garhi, Vyas Gaddi, Suta Gaddi, and Dadhichi Kund."),
                ("Ideal Duration &amp; Combo", "1 full day inside a Lucknow-origin package or combined 4-Day itinerary alongside <a href=\"ayodhya-tour-package\" style=\"color:#7f1d1d; font-weight:700;\">Ayodhya Ram Mandir Package</a>."),
                ("Elder Accessibility", "Flat stone courtyards around Chakra Tirth and Maa Lalita Devi make visits comfortable for senior citizens traveling by private AC Innova/Ertiga."),
            ],
        ),
        "chitrakoot-guide.html": (
            "chitrakoot-tour-package",
            "Chitrakoot Ram Vanvas Route Guide: Highway Access, Parikrama &amp; Family Stays",
            "Chitrakoot sits ~130 km southwest of Prayagraj along the UP–MP border, famous for the forested Mandakini riverfront and the sacred 5-km Kamadgiri Parikrama path.",
            [
                ("Nearest Airport &amp; Railway Station", "Chitrakoot Dham Karwi (CKTD) is 8 km from Ramghat; Prayagraj Airport (IXD) is ~125 km (~3 hrs drive)."),
                ("Must-Cover Sites", "Kamadgiri Parikrama, Ramghat Mandakini Aarti, Gupt Godavari caves, Sati Anusuya Ashram, Sphatik Shila, and Hanuman Dhara (ropeway available for elders)."),
                ("Recommended Multi-City Circuit", "Best experienced inside our <a href=\"full-ramayana-circuit-tour-package\" style=\"color:#7f1d1d; font-weight:700;\">6-Day Full Ramayana Circuit Package</a> or <a href=\"ayodhya-prayagraj-chitrakoot-varanasi-tour-package\" style=\"color:#7f1d1d; font-weight:700;\">4-City Family Yatra</a>."),
                ("Seasonal Tip", "October to March offers crisp forested mornings ideal for unhurried walking; summers (May–June) require early 05:30 AM temple starts."),
            ],
        ),
        "prayagraj-guide.html": (
            "prayagraj-tour-package",
            "Prayagraj Triveni Sangam Travel Guide: 2027 Magh Mela, Connectivity &amp; Combos",
            "Prayagraj sits almost equidistant between Varanasi (125 km / 2.5 hrs via NH-19) and Ayodhya (165 km / 3.5 hrs), forming the central link of our 3-Dham UP Sacred Triangle.",
            [
                ("Airport &amp; Rail Connectivity", "Bamrauli Airport Prayagraj (IXD) is 12 km from Civil Lines; Prayagraj Junction (PRYJ) connects all major metro corridors across India."),
                ("Key 2027 Spiritual Window", "Prayagraj Magh Mela 2027 runs from Makar Sankranti (15 Jan) through Mauni Amavasya (6 Feb) to Maha Shivratri (6 Mar 2027) at Triveni Sangam."),
                ("Must-Visit Temples", "Triveni Sangam Sangam point, Bade Lete Hanuman Temple, Akshayavat &amp; Patalpuri Temple, Alopi Devi Shaktipeeth, and Anand Bhawan."),
                ("Package Integration", "Cover Prayagraj comfortably inside our <a href=\"ayodhya-prayagraj-varanasi-tour-package\" style=\"color:#7f1d1d; font-weight:700;\">5D/4N 3-Dham Family Package</a> or <a href=\"blog-varanasi-ayodhya-maha-shivratri-magh-mela-2027-tour-package\" style=\"color:#7f1d1d; font-weight:700;\">2027 Magh Mela &amp; Shivratri Package</a>."),
            ],
        ),
    }

    enriched = 0
    for fname, (pkg_slug, title, intro, bullets) in guides.items():
        if not os.path.exists(fname):
            continue
        s = open(fname, encoding="utf-8").read()
        if title in s:
            continue
        li_html = "".join(f"<li style=\"margin-bottom:8px;\"><strong>{k}:</strong> {v}</li>" for k, v in bullets)
        block = f'''
<section class="section" style="padding-top:18px;">
  <div class="container" style="max-width:920px;">
    <h2 style="color:var(--maroon); font-family:var(--font-display); font-size:1.7rem; margin-bottom:10px;">{title}</h2>
    <p style="color:#374151; line-height:1.75; margin-bottom:14px;">{intro}</p>
    <ul style="color:#374151; line-height:1.8; padding-left:20px; margin-bottom:20px;">
      {li_html}
    </ul>
    <div style="background:#fffbeb; border:1.5px solid #d97706; border-radius:10px; padding:14px 18px;">
      <strong>Complete Tour Packages Only:</strong> Kashi Dharshan arranges verified multi-day Hotels + Private AC Cab packages for this destination — <a href="{pkg_slug}" style="color:#7f1d1d; font-weight:700; text-decoration:underline;">View All-Inclusive Package Details →</a>
    </div>
  </div>
</section>
'''
        if "</main>" in s:
            s = s.replace("</main>", block + "\n</main>", 1)
            open(fname, "w", encoding="utf-8").write(s)
            enriched += 1

    # Also enrich blog-ayodhya-ram-mandir-pratishtha-dwadashi-january-2027-guide.html cleanly to 750+ words
    j27 = "blog-ayodhya-ram-mandir-pratishtha-dwadashi-january-2027-guide.html"
    if os.path.exists(j27):
        js = open(j27, encoding="utf-8").read()
        if "Recommended Stay Zones &amp; Travel Safety for Jan 2027" not in js:
            j_block = '''
    <h2 style="color:var(--maroon); font-family:var(--font-display); font-size:1.6rem; margin-top:28px;">2. Recommended Stay Zones &amp; Travel Safety for Jan 2027</h2>
    <p style="line-height:1.75; color:#374151;">Mid-January in Ayodhya and Varanasi sees crisp early-morning fog (8°C–20°C) along the Purvanchal Expressway and NH-330. Planning your family trip around fixed hotel zones and daylight driving windows makes the pilgrimage smooth even for elderly parents:</p>
    <ul style="line-height:1.85; color:#374151;">
      <li><strong>Ayodhya Stay Priority:</strong> Choose lift-equipped 3★/4★ hotels along Ram Path, Civil Lines, or near Nayaghat with heated rooms, hot water geysers, and easy e-rickshaw access when private four-wheelers face Ram Janmabhoomi perimeter diversions.</li>
      <li><strong>Fog-Safe Highway Timing:</strong> Schedule Varanasi–Prayagraj–Ayodhya intercity AC Sedan/Innova transfers between <strong>10:00 AM and 04:30 PM</strong> for maximum highway visibility.</li>
      <li><strong>Full Packages Only Policy:</strong> Standalone temple darshan slots are issued exclusively by the Shri Ram Janmabhoomi Teerth Kshetra Trust portal. Kashi Dharshan specializes only in complete multi-day <strong>Hotels + Private AC Cab + Guided Sightseeing Tour Packages</strong> (see <a href="varanasi-ayodhya-senior-citizen-family-tour-package" style="color:var(--maroon); font-weight:700;">Senior Citizen &amp; Family Packages</a>).</li>
    </ul>
'''
            js = js.replace(
                '<div style="background: linear-gradient(135deg, #fff8f0 0%, #fff3e0 100%);',
                j_block + '\n    <div style="background: linear-gradient(135deg, #fff8f0 0%, #fff3e0 100%);',
                1,
            )
            open(j27, "w", encoding="utf-8").write(js)
            enriched += 1

    print(f"Enriched {enriched} thin city & Jan 2027 guides cleanly")


def update_sitemap_date():
    sm = open("sitemap.xml", encoding="utf-8").read()
    sm = re.sub(r"<lastmod>\d{4}-\d{2}-\d{2}</lastmod>", "<lastmod>2026-12-21</lastmod>", sm)
    open("sitemap.xml", "w", encoding="utf-8").write(sm)
    print("Updated sitemap.xml lastmod=2026-12-21")


if __name__ == "__main__":
    clean_remaining_pass_boat_copy_and_logos()
    upgrade_evergreen_titles_to_2027()
    enrich_thin_guides()
    update_sitemap_date()
    print("DEC 21 PROPER SEO POLISH COMPLETE.")
