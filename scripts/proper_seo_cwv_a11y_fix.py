#!/usr/bin/env python3
"""
Dec 16, 2026 Proper Skill-Driven SEO, Technical SEO, Internal Linking & Accessibility Pass:
1. Eliminate ALL 66 internal links on active (indexable) pages pointing to
   de-indexed (noindex) pass/boat/cab pages -> redirect internal link equity
   cleanly to matching Full Tour Package pages with honest anchor text.
2. Add <main> landmark cleanly across all 64 active pages missing it.
3. Add accessible aria-label attributes to all 67 form inputs/selects missing
   explicit labels/ids (improving accessibility & UX).
4. Normalize semantic heading hierarchy inside main content (never altering
   visual inline font-size or footer <h4> styling).
5. Ensure video#modalVideo uses preload="none" in index.html for faster CWV.
"""

import glob
import os
import re

BASE_DIR = "/Users/rishabhjaiswal/.gemini/antigravity/scratch/kashidharshan"
os.chdir(BASE_DIR)

# Mapping from de-indexed standalone pass/boat/cab slugs -> full package target & anchor replacement
REMAP_NOINDEX = {
    "blog-ayodhya-kashi-vip-darshan-complete-guide": (
        "ayodhya-varanasi-tour-package",
        "Complete Ayodhya &amp; Kashi Multi-City Package Guide",
    ),
    "blog-ayodhya-to-prayagraj-distance-travel-guide": (
        "ayodhya-prayagraj-tour-package",
        "Ayodhya &amp; Prayagraj Full Tour Package",
    ),
    "blog-ayodhya-to-varanasi-taxi-fare-cab-booking": (
        "ayodhya-varanasi-tour-package",
        "Ayodhya &amp; Varanasi Complete Tour Package",
    ),
    "blog-ayodhya-to-varanasi-distance-travel-guide": (
        "ayodhya-varanasi-tour-package",
        "Ayodhya to Varanasi Combined Tour Package",
    ),
    "blog-lucknow-to-ayodhya-travel-guide-taxi": (
        "lucknow-to-ayodhya-same-day-tour-package",
        "Lucknow to Ayodhya Complete Tour Package",
    ),
    "blog-ram-mandir-vip-pass-booking-guide": (
        "ayodhya-tour-package",
        "Complete Ayodhya Ram Mandir Family Tour Package",
    ),
    "blog-vip-darshan-ayodhya-ram-mandir": (
        "ayodhya-dharshan-tour-package",
        "Complete 3-Day Ayodhya Family Package",
    ),
    "kashi-vishwanath-sugam-darshan-vip-pass": (
        "kashi-vishwanath-tour-package",
        "Kashi Vishwanath Complete Tour Package",
    ),
    "blog-kashi-vishwanath-vip-pass-booking-online": (
        "kashi-vishwanath-tour-package",
        "Kashi Vishwanath Complete Family Package",
    ),
    "blog-kashi-vishwanath-vip-pass-online-booking-price-guide": (
        "kashi-vishwanath-tour-package",
        "Kashi Vishwanath Hotel + AC Cab Packages",
    ),
    "blog-kashi-vishwanath-all-aarti-timings-ticket-price-booking-guide-2026": (
        "kashi-vishwanath-tour-package",
        "Kashi Vishwanath Full Family Yatra Package",
    ),
    "blog-kashi-vishwanath-mangla-aarti-online-booking-guide-2026": (
        "kashi-vishwanath-tour-package",
        "Kashi Vishwanath Multi-Day Tour Package",
    ),
    "blog-kashi-vishwanath-sparsh-darshan-booking-rules-2026": (
        "kashi-vishwanath-tour-package",
        "Complete Kashi Vishwanath Tour Package",
    ),
    "blog-kashi-vishwanath-vip-darshan-booking-guide": (
        "kashi-tour-package",
        "Complete Kashi 3D/2N Tour Package",
    ),
    "blog-kashi-vishwanath-sawan-vip-darshan-guide": (
        "kashi-tour-package",
        "Kashi Vishwanath Multi-Day Family Package",
    ),
    "blog-varanasi-kashi-vishwanath-vip-darshan-guide": (
        "kashi-tour-package",
        "Complete Kashi Family Tour Package",
    ),
    "mangla-aarti-kashi-vishwanath-booking-guide": (
        "kashi-vishwanath-tour-package",
        "Kashi Vishwanath All-Inclusive Package",
    ),
    "varanasi-ganga-aarti-boat-booking-cost": (
        "varanasi-tour-package",
        "Complete Varanasi 3-Day Tour Package",
    ),
    "blog-varanasi-ganga-aarti-vip-boat-booking": (
        "varanasi-tour-package",
        "Varanasi Complete Family Tour Package",
    ),
    "blog-varanasi-ganga-cruise-booking-guide": (
        "varanasi-tour-package",
        "Complete Varanasi Tour Package (Hotel + Cab)",
    ),
    "blog-varanasi-dev-deepawali-2026-vip-boat-booking-guide": (
        "blog-varanasi-dev-deepawali-tour-package-2026-complete-itinerary-cost",
        "Dev Deepawali 3D/2N Tour Package",
    ),
    "blog-varanasi-dev-deepawali-boat-booking-guide": (
        "blog-varanasi-dev-deepawali-tour-package-2026-complete-itinerary-cost",
        "Dev Deepawali All-Inclusive Package",
    ),
    "varanasi-airport-to-kashi-vishwanath-taxi-fare": (
        "kashi-tour-package",
        "Kashi Hotel + Private AC Cab Package",
    ),
    "blog-sawan-yatra-vip-darshan-guide": (
        "ayodhya-varanasi-tour-package",
        "Complete Kashi &amp; Ayodhya Yatra Package",
    ),
    "blog-mathura-vrindavan-vip-darshan-guide": (
        "mathura-vrindavan-tour-package",
        "Mathura &amp; Vrindavan Complete Tour Package",
    ),
}


def active_html_files():
    return [
        f
        for f in sorted(glob.glob("*.html"))
        if not f.startswith("google")
        and "noindex" not in open(f, encoding="utf-8").read().lower()
    ]


def reroute_links_to_noindex_pages():
    fixed = 0
    files_changed = 0
    anchor_pat = re.compile(r'(<a\b[^>]*href=")([^"#?]+)("[^>]*>)(.*?)(</a>)', re.S)

    for fname in active_html_files():
        s = open(fname, encoding="utf-8").read()
        orig = s

        def repl(m):
            nonlocal fixed
            prefix, href, mid, inner, suffix = m.groups()
            if href.startswith(("http", "tel:", "mailto:", "javascript:", "data:")):
                return m.group(0)
            slug = href.strip("/").replace(".html", "")
            if slug in REMAP_NOINDEX:
                new_slug, default_anchor = REMAP_NOINDEX[slug]
                fixed += 1
                clean_inner = re.sub(r"<[^>]+>", "", inner).strip()
                # Preserve badge icons/arrows inside buttons while replacing standalone pass/cab wording
                if any(
                    bad in clean_inner.lower()
                    for bad in ["pass", "taxi", "cab", "boat", "vip"]
                ):
                    if "<svg" in inner:
                        svg_part = inner[inner.find("<svg") :]
                        new_inner = f"{default_anchor} {svg_part}"
                    else:
                        new_inner = default_anchor
                else:
                    new_inner = inner
                return prefix + new_slug + mid + new_inner + suffix
            return m.group(0)

        s = anchor_pat.sub(repl, s)
        if s != orig:
            open(fname, "w", encoding="utf-8").write(s)
            files_changed += 1

    print(f"Re-routed {fixed} internal links away from noindex pages across {files_changed} active files")


def add_main_landmark_and_video_preload():
    added_main = 0
    for fname in active_html_files():
        s = open(fname, encoding="utf-8").read()
        orig = s

        if "<main" not in s.lower() and 'role="main"' not in s.lower():
            if "</nav>" in s and "<footer" in s:
                s = s.replace("</nav>", "</nav>\n<main>", 1)
                s = re.sub(r"<footer\b", "</main>\n<footer", s, count=1)
                added_main += 1

        if fname == "index.html":
            s = s.replace(
                '<video id="modalVideo" loop playsinline></video>',
                '<video id="modalVideo" preload="none" loop playsinline></video>',
            )

        if s != orig:
            open(fname, "w", encoding="utf-8").write(s)
    print(f"Added <main> semantic landmark to {added_main} active HTML pages (+ preload=none video optimization)")


def add_accessible_input_labels():
    input_pat = re.compile(r'(<(?:input|select|textarea)\b)([^>]*)(>)', re.I)
    fixed_inputs = 0
    fixed_files = 0

    for fname in active_html_files():
        s = open(fname, encoding="utf-8").read()
        orig = s

        def repl(m):
            nonlocal fixed_inputs
            start, attrs, end = m.groups()
            low = attrs.lower()
            if 'type="hidden"' in low or 'type="submit"' in low:
                return m.group(0)
            if "id=" in low or "aria-label=" in low:
                return m.group(0)

            ph = re.search(r'placeholder="([^"]+)"', attrs, re.I)
            nm = re.search(r'name="([^"]+)"', attrs, re.I)
            label_txt = ph.group(1) if ph else (nm.group(1).replace("_", " ").title() if nm else "Pilgrimage inquiry field")
            fixed_inputs += 1
            return f'{start}{attrs} aria-label="{label_txt}"{end}'

        s = input_pat.sub(repl, s)
        if s != orig:
            open(fname, "w", encoding="utf-8").write(s)
            fixed_files += 1

    print(f"Added accessible aria-label to {fixed_inputs} form controls across {fixed_files} active files")


def fix_heading_hierarchy():
    """
    Fix skipped heading levels (h1->h3, h2->h4) strictly inside page main body
    (before <footer) so footer styling and inline visual sizes remain unchanged.
    """
    fixed_files = 0
    for fname in active_html_files():
        s = open(fname, encoding="utf-8").read()
        foot_idx = s.find("<footer")
        if foot_idx == -1:
            continue
        body_part = s[:foot_idx]
        foot_part = s[foot_idx:]

        # Find current headings in body_part sequentially and downgrade skips cleanly:
        # Collect match spans
        matches = list(re.finditer(r'<(/?)h([1-6])\b([^>]*)>', body_part, re.I))
        if not matches:
            continue

        # Simple, safe rule: rewrite opening/closing pairs where open tag skips a level
        pair_pat = re.compile(r'<h([1-6])\b([^>]*)>(.*?)</h\1>', re.S | re.I)
        pairs = list(pair_pat.finditer(body_part))
        last_level = 1
        edits = []
        for m in pairs:
            lvl = int(m.group(1))
            if lvl == 1:
                last_level = 1
                continue
            if lvl - last_level > 1:
                new_lvl = last_level + 1
                attrs = m.group(2)
                inner = m.group(3)
                edits.append((m.start(), m.end(), f"<h{new_lvl}{attrs}>{inner}</h{new_lvl}>"))
                last_level = new_lvl
            else:
                last_level = lvl

        if edits:
            out = []
            prev = 0
            for st, en, rep in edits:
                out.append(body_part[prev:st])
                out.append(rep)
                prev = en
            out.append(body_part[prev:])
            new_s = "".join(out) + foot_part
            open(fname, "w", encoding="utf-8").write(new_s)
            fixed_files += 1

    print(f"Normalized heading hierarchy inside main content on {fixed_files} active files")


if __name__ == "__main__":
    reroute_links_to_noindex_pages()
    add_main_landmark_and_video_preload()
    add_accessible_input_labels()
    fix_heading_hierarchy()
    print("ALL PROPER SKILL-DRIVEN SEO / A11Y / CWV FIXES COMPLETE.")
