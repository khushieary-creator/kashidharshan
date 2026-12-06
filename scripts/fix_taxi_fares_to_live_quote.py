#!/usr/bin/env python3
"""
Dec 06, 2026: Replace all unrealistic fixed cheap local/airport taxi rates across the site
with Seasonal Live Quote / WhatsApp Quote CTAs so guests never argue over outdated cheap fares.
Also syncs sitemap/rss/dateModified to 2026-12-06.
"""

import os
import re
import glob

BASE_DIR = "/Users/rishabhjaiswal/.gemini/antigravity/scratch/kashidharshan"
TODAY_DATE = "2026-12-06"
TODAY_DATETIME = "2026-12-06T11:35:00+05:30"
TODAY_RSS_DATE = "Sun, 06 Dec 2026 11:35:00 +0530"

WA_LINK = lambda pkg: f'<a href="https://wa.me/917011960307?text=Har%20Har%20Mahadev!%20Please%20share%20today%27s%20live%20cab%20rate%20for%20{pkg}" target="_blank" rel="noopener" style="color:#047857; font-weight:700; text-decoration:underline;">💬 Get Live Quote</a>'

def fix_kashi_darshan_blog():
    fp = os.path.join(BASE_DIR, "blog-kashi-darshan-places-to-visit-1-day-2-days-itinerary-guide-2026.html")
    with open(fp, "r", encoding="utf-8") as f:
        c = f.read()

    # Replace Section 4 table rows with Seasonal Quote / Live WhatsApp Quote
    old_sec4 = re.search(r'<!-- SECTION 4: TRANSPORT & RATE CARD -->.*?</section>', c, re.S)
    if old_sec4:
        new_sec4 = f"""<!-- SECTION 4: TRANSPORT & RATE CARD -->
    <section style="margin-bottom: 40px;">
      <h2 style="color: var(--maroon); font-family: var(--font-display); font-size: 1.9rem; border-bottom: 2px solid rgba(212,175,55,0.3); padding-bottom: 8px;">4. Kashi Darshan Private Cab &amp; Sightseeing Fleet (2026)</h2>
      <p style="line-height: 1.7; color: var(--ink-2);">Verified commercial AC cabs with local Varanasi chauffeurs experienced in corridor parking rules and ghat zone timings. <em>(Rates vary by travel season, festival rush &amp; route — request instant live quote on WhatsApp):</em></p>

      <div style="overflow-x: auto; margin-top: 16px;">
        <table style="width: 100%; border-collapse: collapse; font-size: 0.95rem; text-align: left;">
          <thead>
            <tr style="background: var(--maroon); color: #fff;">
              <th style="padding: 12px 14px; border: 1px solid rgba(255,255,255,0.2);">Vehicle Type</th>
              <th style="padding: 12px 14px; border: 1px solid rgba(255,255,255,0.2);">Capacity</th>
              <th style="padding: 12px 14px; border: 1px solid rgba(255,255,255,0.2);">Full Day Sightseeing (8h/80km)</th>
              <th style="padding: 12px 14px; border: 1px solid rgba(255,255,255,0.2);">Airport Pickup / Drop</th>
              <th style="padding: 12px 14px; border: 1px solid rgba(255,255,255,0.2);">Best For</th>
            </tr>
          </thead>
          <tbody>
            <tr style="background: #fff; border-bottom: 1px solid var(--line);">
              <td style="padding: 12px 14px; font-weight: 700; color: var(--maroon);">Sedan (Swift Dzire / Etios)</td>
              <td style="padding: 12px 14px;">Up to 4 Passengers</td>
              <td style="padding: 12px 14px;">{WA_LINK('Sedan%20Full%20Day%20Kashi%20Darshan')}</td>
              <td style="padding: 12px 14px;">Seasonal Rate · {WA_LINK('Sedan%20Varanasi%20Airport%20Pickup')}</td>
              <td style="padding: 12px 14px;">Couples &amp; Small Families</td>
            </tr>
            <tr style="background: #faf7f2; border-bottom: 1px solid var(--line);">
              <td style="padding: 12px 14px; font-weight: 700; color: var(--maroon);">Compact SUV (Ertiga AC)</td>
              <td style="padding: 12px 14px;">Up to 6 Passengers</td>
              <td style="padding: 12px 14px;">{WA_LINK('Ertiga%20SUV%20Full%20Day%20Kashi%20Darshan')}</td>
              <td style="padding: 12px 14px;">Seasonal Rate · {WA_LINK('Ertiga%20Varanasi%20Airport%20Pickup')}</td>
              <td style="padding: 12px 14px;">Families with Extra Luggage</td>
            </tr>
            <tr style="background: #fff; border-bottom: 1px solid var(--line);">
              <td style="padding: 12px 14px; font-weight: 700; color: var(--maroon);">Premium SUV (Innova Crysta)</td>
              <td style="padding: 12px 14px;">Up to 7 Passengers</td>
              <td style="padding: 12px 14px;">{WA_LINK('Innova%20Crysta%20Full%20Day%20Kashi%20Darshan')}</td>
              <td style="padding: 12px 14px;">Seasonal Rate · {WA_LINK('Innova%20Crysta%20Airport%20Pickup')}</td>
              <td style="padding: 12px 14px;">Senior Citizens &amp; Luxury Stays</td>
            </tr>
            <tr style="background: #faf7f2; border-bottom: 1px solid var(--line);">
              <td style="padding: 12px 14px; font-weight: 700; color: var(--maroon);">Tempo Traveller (12/17 Seater)</td>
              <td style="padding: 12px 14px;">12–17 Passengers</td>
              <td style="padding: 12px 14px;">{WA_LINK('Tempo%20Traveller%20Kashi%20Darshan')}</td>
              <td style="padding: 12px 14px;">Seasonal Rate · {WA_LINK('Tempo%20Traveller%20Airport%20Pickup')}</td>
              <td style="padding: 12px 14px;">Large Pilgrim Groups &amp; Sanghas</td>
            </tr>
          </tbody>
        </table>
      </div>
      <p style="font-size: 0.88rem; color: var(--ink-3); margin-top: 8px;"><em>*Exact taxi quote depends on travel dates, peak season rush, pickup zone &amp; parking/toll inclusions. WhatsApp <a href="https://wa.me/917011960307" style="color:var(--maroon); font-weight:700;">+91 70119 60307</a> for today's confirmed cab fare.</em></p>
    </section>"""
        c = c[:old_sec4.start()] + new_sec4 + c[old_sec4.end():]

    # Also update FAQ schema & HTML answer so no cheap fixed cab price causes confusion
    old_faq = "A standard 1-day Kashi Darshan tour with private AC cab (Dzire/Ertiga) costs ₹2,500 to ₹3,500 for vehicle rental (8 hours/80 km). Complete guided packages including VIP Sugam Darshan pass assistance and private boat ride start at ₹2,900 to ₹4,999 per couple or family group."
    new_faq = "1-day Kashi Darshan cab & guided tour pricing depends on vehicle type (Sedan, Ertiga SUV, Innova Crysta, Tempo Traveller), travel season, and VIP pass or private boat add-ons. Message us on WhatsApp (+91 70119 60307) with your travel date and group size for an instant, transparent live quote."
    c = c.replace(old_faq, new_faq)

    with open(fp, "w", encoding="utf-8") as f:
        f.write(c)
    print("✅ Updated Section 4 & FAQ in blog-kashi-darshan-places-to-visit-1-day-2-days-itinerary-guide-2026.html")

def fix_airport_taxi_page():
    fp = os.path.join(BASE_DIR, "varanasi-airport-to-kashi-vishwanath-taxi-fare.html")
    with open(fp, "r", encoding="utf-8") as f:
        c = f.read()

    # Meta desc
    c = re.sub(
        r'<meta name="description" content="[^"]*">',
        '<meta name="description" content="Book verified Varanasi Airport (VNS) to Kashi Vishwanath Temple AC taxi. Sedan, Ertiga &amp; Innova Crysta 24×7 pickups. WhatsApp for today\'s live cab rate.">',
        c, count=1
    )
    c = re.sub(
        r'<meta property="og:title" content="[^"]*">',
        '<meta property="og:title" content="Varanasi Airport to Kashi Vishwanath Taxi Service 2026 | Kashi Dharshan">',
        c, count=1
    )
    # Schema Offer -> remove low 999 price
    c = re.sub(
        r'"offers":\s*\{[^}]*\}',
        '"offers": {\n    "@type": "Offer",\n    "priceCurrency": "INR",\n    "availability": "https://schema.org/InStock",\n    "url": "https://www.kashidharshan.com/varanasi-airport-to-kashi-vishwanath-taxi-fare"\n  }',
        c, count=1
    )
    # Schema FAQ answer
    c = c.replace(
        "The fixed pre-paid fare is ₹999 for an AC Sedan (Dzire/Etios), ₹1,499 for an AC SUV (Ertiga), and ₹2,200 for a luxury Toyota Innova Crysta.",
        "Varanasi Airport (VNS) to Kashi Vishwanath / Godowlia cab fares depend on vehicle category (AC Sedan, Ertiga SUV, Innova Crysta, or Tempo Traveller), travel season, and toll/parking requirements. Message +91 70119 60307 on WhatsApp for today's live all-inclusive quote."
    )
    # Hero eyebrow & subtitle
    c = c.replace("Fixed Transparent Pricing · No Hidden Toll Charges", "24×7 Airport Pickup · Verified AC Fleet &amp; Seasonal Quotes")
    c = c.replace("Taxi Fare 2026: Fixed Cab Rates, Distance &amp; Timing", "Taxi Service 2026: Fleet, Route, Timing &amp; Live Quote")

    # Replace Table rows
    old_tbody = re.search(r'<tbody>.*?</tbody>', c, re.S)
    if old_tbody:
        new_tbody = f"""<tbody>
          <tr style="background: #fffcf7;">
            <td style="padding: 12px; border: 1px solid #ddd;"><strong>AC Sedan (Dzire / Etios)</strong></td>
            <td style="padding: 12px; border: 1px solid #ddd;">Up to 4 Pax + 2 Bags</td>
            <td style="padding: 12px; border: 1px solid #ddd;">{WA_LINK('AC%20Sedan%20Varanasi%20Airport%20Pickup')}</td>
            <td style="padding: 12px; border: 1px solid #ddd;">Airport gate pickup, AC cab &amp; drop near Godowlia/Hotel</td>
          </tr>
          <tr>
            <td style="padding: 12px; border: 1px solid #ddd;"><strong>AC SUV (Maruti Ertiga)</strong></td>
            <td style="padding: 12px; border: 1px solid #ddd;">Up to 6 Pax + 4 Bags</td>
            <td style="padding: 12px; border: 1px solid #ddd;">{WA_LINK('AC%20Ertiga%20SUV%20Varanasi%20Airport%20Pickup')}</td>
            <td style="padding: 12px; border: 1px solid #ddd;">Spacious SUV with extra luggage space &amp; AC comfort</td>
          </tr>
          <tr style="background: #fffcf7;">
            <td style="padding: 12px; border: 1px solid #ddd;"><strong>Luxury MPV (Innova Crysta)</strong></td>
            <td style="padding: 12px; border: 1px solid #ddd;">Up to 7 Pax + 5 Bags</td>
            <td style="padding: 12px; border: 1px solid #ddd;">{WA_LINK('Innova%20Crysta%20Varanasi%20Airport%20Pickup')}</td>
            <td style="padding: 12px; border: 1px solid #ddd;">VIP captain seats, plush suspension ideal for seniors</td>
          </tr>
          <tr>
            <td style="padding: 12px; border: 1px solid #ddd;"><strong>Tempo Traveller (12 / 17 Seater)</strong></td>
            <td style="padding: 12px; border: 1px solid #ddd;">12 to 17 Pilgrims</td>
            <td style="padding: 12px; border: 1px solid #ddd;">{WA_LINK('Tempo%20Traveller%20Varanasi%20Airport%20Pickup')}</td>
            <td style="padding: 12px; border: 1px solid #ddd;">Group yatra transfer with overhead luggage carrier</td>
          </tr>
        </tbody>"""
        c = c[:old_tbody.start()] + new_tbody + c[old_tbody.end():]
    c = c.replace("1. Official 2026 Fixed Cab Rate Card", "1. 2026 Airport Cab Fleet &amp; Live Seasonal Quotes")
    c = c.replace("One-Way Fixed Fare", "Today's Live Rate")

    with open(fp, "w", encoding="utf-8") as f:
        f.write(c)
    print("✅ Updated varanasi-airport-to-kashi-vishwanath-taxi-fare.html")

def fix_index_services_blog_guides():
    # 1. index.html cab fare table
    idx_fp = os.path.join(BASE_DIR, "index.html")
    with open(idx_fp, "r", encoding="utf-8") as f:
        idx = f.read()

    cab_replacements = [
        ("Sedan: ₹950 – ₹1,200 | SUV: ₹1,600", f'Sedan / SUV · {WA_LINK("Varanasi%20Airport%20Cab")}'),
        ("Auto: ₹150 | Sedan Cab: ₹450", f'Sedan / SUV · {WA_LINK("Cantt%20Station%20to%20Ghat%20Cab")}'),
        ("Sedan Cab: ₹500 | SUV: ₹800", f'Sedan / SUV · {WA_LINK("Banaras%20Station%20to%20Ghat%20Cab")}'),
        ("Sedan Cab: ₹900 | SUV: ₹1,400", f'Sedan / SUV · {WA_LINK("DDU%20Station%20to%20Kashi%20Cab")}'),
        ("Half-day Sightseeing Cab: ₹1,600", f'Sedan / SUV · {WA_LINK("Sarnath%20Sightseeing%20Cab")}'),
        ("Same-Day Roundtrip Cab: ₹3,800", f'Sedan / SUV · {WA_LINK("Varanasi%20to%20Prayagraj%20Cab")}'),
        ("Sedan: ₹4,500 | SUV Ertiga: ₹6,500", f'Sedan / SUV · {WA_LINK("Varanasi%20to%20Ayodhya%20Cab")}'),
    ]
    for old, new in cab_replacements:
        idx = idx.replace(old, new)
    with open(idx_fp, "w", encoding="utf-8") as f:
        f.write(idx)
    print("✅ Updated transit cab table in index.html")

    # 2. services.html line 215
    svc_fp = os.path.join(BASE_DIR, "services.html")
    with open(svc_fp, "r", encoding="utf-8") as f:
        svc = f.read()
    svc = svc.replace("Fixed Rate: ₹999 (Sedan)", "24×7 Live Quote (Sedan / SUV)")
    svc = svc.replace("Fixed pre-paid cab fare from Varanasi Airport (VNS) to Kashi Vishwanath", "Reliable 24×7 private AC cab transfers from Varanasi Airport (VNS) to Kashi Vishwanath")
    with open(svc_fp, "w", encoding="utf-8") as f:
        f.write(svc)
    print("✅ Updated services.html airport taxi card")

    # 3. blog.html line 327-328
    blog_fp = os.path.join(BASE_DIR, "blog.html")
    with open(blog_fp, "r", encoding="utf-8") as f:
        bl = f.read()
    bl = bl.replace(
        "Varanasi Airport to Kashi Vishwanath Taxi Fare (Fixed Rates 2026)",
        "Varanasi Airport to Kashi Vishwanath Taxi Service (2026 Guide)"
    )
    bl = bl.replace(
        "Fixed rate ₹999 (Sedan) / ₹1,499 (Ertiga SUV). Distance 26 km, travel time 45 mins &amp; direct drops near temple.",
        "Verified 24×7 AC Sedan, Ertiga &amp; Innova Crysta pickups from VNS Airport (26 km). Get instant seasonal quote on WhatsApp."
    )
    with open(blog_fp, "w", encoding="utf-8") as f:
        f.write(bl)
    print("✅ Updated blog.html airport taxi card")

    # 4. varanasi-guide.html line 173
    vg_fp = os.path.join(BASE_DIR, "varanasi-guide.html")
    with open(vg_fp, "r", encoding="utf-8") as f:
        vg = f.read()
    old_vg_ul = '<ul><li><strong>AC Sedan (Dzire / Etios):</strong> ₹2,200 – ₹2,500 / day (8 Hours / 80 Km)</li><li><strong>AC SUV (Ertiga / Carens):</strong> ₹3,200 – ₹3,800 / day</li><li><strong>Premium SUV (Innova Crysta):</strong> ₹4,200 – ₹4,800 / day</li></ul>'
    new_vg_ul = '<ul><li><strong>AC Sedan (Dzire / Etios):</strong> 4 Pax — <a href="https://wa.me/917011960307?text=Har%20Har%20Mahadev!%20Please%20share%20AC%20Sedan%20rate%20for%20Varanasi" target="_blank" rel="noopener" style="color:var(--maroon); font-weight:700;">Get Seasonal Quote on WhatsApp</a></li><li><strong>AC SUV (Ertiga / Carens):</strong> 6 Pax — <a href="https://wa.me/917011960307?text=Har%20Har%20Mahadev!%20Please%20share%20AC%20Ertiga%20SUV%20rate%20for%20Varanasi" target="_blank" rel="noopener" style="color:var(--maroon); font-weight:700;">Get Seasonal Quote on WhatsApp</a></li><li><strong>Premium SUV (Innova Crysta):</strong> 7 Pax — <a href="https://wa.me/917011960307?text=Har%20Har%20Mahadev!%20Please%20share%20Innova%20Crysta%20rate%20for%20Varanasi" target="_blank" rel="noopener" style="color:var(--maroon); font-weight:700;">Get Seasonal Quote on WhatsApp</a></li></ul>'
    vg = vg.replace(old_vg_ul, new_vg_ul)
    with open(vg_fp, "w", encoding="utf-8") as f:
        f.write(vg)
    print("✅ Updated varanasi-guide.html cab rate list")

def fix_ayodhya_budget_cab_mention():
    fp = os.path.join(BASE_DIR, "blog-ayodhya-tour-cost-budget-planner.html")
    if not os.path.exists(fp):
        return
    with open(fp, "r", encoding="utf-8") as f:
        c = f.read()
    c = re.sub(
        r'<strong>Local AC Taxi Cab \(Full Day\):</strong> ₹2,000 to ₹2,500[^<]*',
        '<strong>Local AC Taxi Cab (Full Day):</strong> Seasonal quote for Sedan, Ertiga SUV, or Innova Crysta depending on travel dates &amp; sightseeing route — WhatsApp +91 70119 60307 for live rates.',
        c
    )
    with open(fp, "w", encoding="utf-8") as f:
        f.write(c)
    print("✅ Updated local cab cost note in blog-ayodhya-tour-cost-budget-planner.html")

def sync_today_dates():
    sm_path = os.path.join(BASE_DIR, "sitemap.xml")
    with open(sm_path, "r", encoding="utf-8") as f:
        sm = f.read()
    sm = re.sub(r'<lastmod>[^<]+</lastmod>', f'<lastmod>{TODAY_DATE}</lastmod>', sm)
    with open(sm_path, "w", encoding="utf-8") as f:
        f.write(sm)

    rss_path = os.path.join(BASE_DIR, "rss.xml")
    with open(rss_path, "r", encoding="utf-8") as f:
        rss = f.read()
    rss = re.sub(r'<lastBuildDate>.*?</lastBuildDate>', f'<lastBuildDate>{TODAY_RSS_DATE}</lastBuildDate>', rss)
    with open(rss_path, "w", encoding="utf-8") as f:
        f.write(rss)

    for fp in glob.glob(os.path.join(BASE_DIR, "*.html")):
        if os.path.basename(fp).startswith("google"):
            continue
        with open(fp, "r", encoding="utf-8", errors="ignore") as f:
            cnt = f.read()
        if '"dateModified"' in cnt:
            new_cnt = re.sub(r'"dateModified":\s*"[^"]*"', f'"dateModified": "{TODAY_DATETIME}"', cnt)
            if new_cnt != cnt:
                with open(fp, "w", encoding="utf-8") as f:
                    f.write(new_cnt)
    print(f"✅ Updated sitemap.xml, rss.xml, and schema dateModified to {TODAY_DATE}")

if __name__ == "__main__":
    fix_kashi_darshan_blog()
    fix_airport_taxi_page()
    fix_index_services_blog_guides()
    fix_ayodhya_budget_cab_mention()
    sync_today_dates()
