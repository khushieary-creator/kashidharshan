#!/usr/bin/env python3
"""
Dec 23, 2026 Proper Technical & Schema SEO Fixes:
1. Fix all 12 BlogPosting schemas missing datePublished or image so every BlogPosting
   meets Google Article Rich Results requirements.
2. Unify organization email across all schemas & active pages -> yatra@kashidharshan.com.
3. Clean last remaining alt text mentioning "Boat Booking" in blog.html.
4. Strengthen internal linking in destinations.html to include Chennai, Hyderabad,
   and Ahmedabad departure packages (eliminating <=3 inlink commercial pages).
5. Cross-link 2027 Magh Mela & Maha Shivratri and Group Tempo Traveller guides cleanly
   inside prayagraj-tour-package.html & varanasi-guide.html.
6. Refresh sitemap.xml lastmod -> 2026-12-23.
"""

import glob
import json
import os
import re

BASE_DIR = "/Users/rishabhjaiswal/.gemini/antigravity/scratch/kashidharshan"
os.chdir(BASE_DIR)

GUIDE_DATE_PUBLISHED = "2026-07-15T10:00:00+05:30"

BLOG_IMAGE_MAP = {
    "blog-chitrakoot-ram-vanvas-tour-guide.html": "https://www.kashidharshan.com/assets/destinations/mandakini-river.webp",
    "blog-naimisharanya-chakra-tirth-guide.html": "https://www.kashidharshan.com/assets/destinations/ram-mandir.webp",
    "blog-prayagraj-sangam-tour-guide.html": "https://www.kashidharshan.com/assets/destinations/triveni-sangam.webp",
    "blog-vindhyachal-trikon-parikrama-guide.html": "https://www.kashidharshan.com/assets/vindhyachal.webp",
}

CITY_GUIDES_MISSING_PUBLISHED = [
    "ayodhya-guide.html",
    "chitrakoot-guide.html",
    "mathura-guide.html",
    "naimisharanya-guide.html",
    "prayagraj-guide.html",
    "varanasi-guide.html",
    "vindhyachal-guide.html",
    "vrindavan-guide.html",
]


def active_html_files():
    return [
        f
        for f in sorted(glob.glob("*.html"))
        if not f.startswith("google")
        and f != "404.html"
        and "noindex" not in open(f, encoding="utf-8").read().lower()
    ]


def fix_blogposting_required_fields():
    fixed = 0
    for f in CITY_GUIDES_MISSING_PUBLISHED:
        if not os.path.exists(f):
            continue
        s = open(f, encoding="utf-8").read()
        if '"datePublished"' not in s and '"dateModified":' in s:
            s = re.sub(
                r'("dateModified":\s*"[^"]+",)',
                f'"datePublished": "{GUIDE_DATE_PUBLISHED}",\n  \\1',
                s,
                count=1,
            )
            open(f, "w", encoding="utf-8").write(s)
            fixed += 1

    for f, img_url in BLOG_IMAGE_MAP.items():
        if not os.path.exists(f):
            continue
        s = open(f, encoding="utf-8").read()
        # Add image inside BlogPosting block if missing
        def patch_bp(m):
            sc = m.group(0)
            if '"BlogPosting"' in sc and '"image"' not in sc:
                sc = sc.replace(
                    '"datePublished":',
                    f'"image": "{img_url}",\n  "datePublished":',
                    1,
                )
            return sc

        s_new = re.sub(
            r'<script\s+type="application/ld\+json">.*?</script>',
            patch_bp,
            s,
            flags=re.S | re.I,
        )
        if s_new != s:
            open(f, "w", encoding="utf-8").write(s_new)
            fixed += 1

    print(f"Fixed BlogPosting schema fields on {fixed}/12 files")


def unify_emails_and_alt():
    changed = 0
    for f in active_html_files():
        s = open(f, encoding="utf-8").read()
        orig = s
        s = s.replace("contact@kashidharshan.com", "yatra@kashidharshan.com")
        s = s.replace("hello@kashidharshan.com", "yatra@kashidharshan.com")
        if f == "blog.html":
            s = s.replace(
                "Varanasi Chhath Puja 2026 Ghat Arghya Timings Sunset Sunrise Boat Booking",
                "Varanasi Chhath Puja 2026 Ghat Arghya Timings and Family Yatra Guide",
            )
        if s != orig:
            open(f, "w", encoding="utf-8").write(s)
            changed += 1
    print(f"Unified emails & cleaned alt attribute across {changed} files")


def strengthen_internal_links():
    # 1. destinations.html -> add Chennai, Hyderabad, Ahmedabad departure packages into hub strip
    d = open("destinations.html", encoding="utf-8").read()
    extra_links = (
        '<a href="chennai-to-ayodhya-tour-package" style="color: #7f1d1d; font-weight: 700; text-decoration: none; padding: 8px 10px; background: #fff; border: 1px solid #fed7aa; border-radius: 8px;">✈️ Chennai to Ayodhya Package →</a>\n        '
        '<a href="hyderabad-to-ayodhya-tour-package" style="color: #7f1d1d; font-weight: 700; text-decoration: none; padding: 8px 10px; background: #fff; border: 1px solid #fed7aa; border-radius: 8px;">✈️ Hyderabad to Ayodhya Package →</a>\n        '
        '<a href="ahmedabad-to-ayodhya-tour-package" style="color: #7f1d1d; font-weight: 700; text-decoration: none; padding: 8px 10px; background: #fff; border: 1px solid #fed7aa; border-radius: 8px;">✈️ Ahmedabad to Ayodhya Package →</a>'
    )
    if "chennai-to-ayodhya-tour-package" not in d:
        d = d.replace(
            '<a href="patna-to-ayodhya-tour-package"',
            extra_links + '\n        <a href="patna-to-ayodhya-tour-package"',
            1,
        )
        open("destinations.html", "w", encoding="utf-8").write(d)

    # 2. prayagraj-tour-package.html & varanasi-guide.html -> add contextual links to 2027 Magh Mela & Group Family guides
    ptp = open("prayagraj-tour-package.html", encoding="utf-8").read()
    if "blog-varanasi-ayodhya-maha-shivratri-magh-mela-2027-tour-package" not in ptp and "</main>" in ptp:
        note = '''
<section class="section" style="padding-top:12px;">
  <div class="container" style="max-width:920px;">
    <div style="background:#fffbeb; border:1.5px solid #d97706; border-radius:12px; padding:16px 20px;">
      <strong style="color:#7f1d1d;">🔱 Planning Early 2027 Magh Mela or Family Group Yatra?</strong> Explore our dedicated <a href="blog-varanasi-ayodhya-maha-shivratri-magh-mela-2027-tour-package" style="color:#7f1d1d; font-weight:700; text-decoration:underline;">Magh Mela &amp; Maha Shivratri 2027 Family Packages</a> and <a href="varanasi-ayodhya-group-tempo-traveller-family-tour-package" style="color:#7f1d1d; font-weight:700; text-decoration:underline;">6–17+ Group Tempo Traveller Packages</a>.
    </div>
  </div>
</section>
'''
        ptp = ptp.replace("</main>", note + "\n</main>", 1)
        open("prayagraj-tour-package.html", "w", encoding="utf-8").write(ptp)

    vg = open("varanasi-guide.html", encoding="utf-8").read()
    if "varanasi-ayodhya-senior-citizen-family-tour-package" not in vg and "</main>" in vg:
        vnote = '''
<section class="section" style="padding-top:12px;">
  <div class="container" style="max-width:920px;">
    <div style="background:#fffbeb; border:1.5px solid #d97706; border-radius:12px; padding:16px 20px;">
      <strong style="color:#7f1d1d;">👪 2027 All-Inclusive Kashi Tour Options:</strong> Plan a comfortable stay with our <a href="varanasi-ayodhya-senior-citizen-family-tour-package" style="color:#7f1d1d; font-weight:700; text-decoration:underline;">Senior Citizen Lift-Hotel Family Packages</a>, <a href="varanasi-ayodhya-group-tempo-traveller-family-tour-package" style="color:#7f1d1d; font-weight:700; text-decoration:underline;">Extended Family Tempo Traveller Tours</a>, and <a href="kashi-tour-package" style="color:#7f1d1d; font-weight:700; text-decoration:underline;">Flagship 3D/2N Kashi Tour Package</a>.
    </div>
  </div>
</section>
'''
        vg = vg.replace("</main>", vnote + "\n</main>", 1)
        open("varanasi-guide.html", "w", encoding="utf-8").write(vg)

    print("Strengthened metro departure & 2027 commercial internal links")


def update_sitemap_lastmod():
    sm = open("sitemap.xml", encoding="utf-8").read()
    sm = re.sub(r"<lastmod>\d{4}-\d{2}-\d{2}</lastmod>", "<lastmod>2026-12-23</lastmod>", sm)
    open("sitemap.xml", "w", encoding="utf-8").write(sm)
    print("Updated sitemap.xml lastmod=2026-12-23")


if __name__ == "__main__":
    fix_blogposting_required_fields()
    unify_emails_and_alt()
    strengthen_internal_links()
    update_sitemap_lastmod()
    print("DEC 23 TECHNICAL & SCHEMA SEO UPDATES COMPLETE.")
