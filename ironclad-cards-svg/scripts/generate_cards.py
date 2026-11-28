#!/usr/bin/env python3
"""Generate standalone SVG cards for all 75 Slay the Spire Ironclad cards."""

from __future__ import annotations

import json
import os
import re
import textwrap
import xml.etree.ElementTree as ET
from pathlib import Path
from xml.sax.saxutils import escape

from cards_data import IRONCLAD_CARDS
from art_pack_1 import ART_PACK as ART_PACK_1
from art_pack_2 import ART_PACK as ART_PACK_2
from art_pack_3 import ART_PACK as ART_PACK_3

ROOT_DIR = Path(__file__).resolve().parent.parent
CARDS_DIR = ROOT_DIR / "cards"

KEYWORDS = {
    "Block",
    "Vulnerable",
    "Weak",
    "Strength",
    "Exhaust",
    "Exhausted",
    "Ethereal",
    "Innate",
    "Wound",
    "Wounds",
    "Dazed",
    "Burn",
    "Status",
    "Curse",
    "Fatal",
    "Energy",
    "Attack",
    "Attacks",
    "Skill",
    "Skills",
    "Power",
}

RARITY_THEMES = {
    "Basic": {
        "banner_top": "#8e96a1",
        "banner_mid": "#5d646e",
        "banner_bot": "#383d44",
        "banner_stroke": "#bcc4cf",
        "gem": "#9aa3b0",
        "gem_hi": "#e2e7ee",
        "label": "BASIC",
        "label_color": "#b4bcc7",
    },
    "Common": {
        "banner_top": "#9ba3ae",
        "banner_mid": "#68707a",
        "banner_bot": "#3e434b",
        "banner_stroke": "#cdd4de",
        "gem": "#b5bec9",
        "gem_hi": "#eef2f7",
        "label": "COMMON",
        "label_color": "#c9d0da",
    },
    "Uncommon": {
        "banner_top": "#57c1ec",
        "banner_mid": "#267ba3",
        "banner_bot": "#144864",
        "banner_stroke": "#8be0ff",
        "gem": "#4bc2f0",
        "gem_hi": "#c9f2ff",
        "label": "UNCOMMON",
        "label_color": "#7fd4f7",
    },
    "Rare": {
        "banner_top": "#e8be4a",
        "banner_mid": "#b37714",
        "banner_bot": "#633c06",
        "banner_stroke": "#ffe894",
        "gem": "#f5c547",
        "gem_hi": "#fff6c7",
        "label": "RARE",
        "label_color": "#f6d16e",
    },
}

TYPE_THEMES = {
    "Attack": {
        "frame_hi": "#e07a5f",
        "frame_mid": "#8c2c23",
        "frame_lo": "#40110e",
        "badge_bg": "#4d1512",
        "badge_stroke": "#d97a58",
        "badge_text": "#ffd5c2",
    },
    "Skill": {
        "frame_hi": "#c0b4a8",
        "frame_mid": "#6e625a",
        "frame_lo": "#362f2b",
        "badge_bg": "#2b2426",
        "badge_stroke": "#b8aba0",
        "badge_text": "#ece4dc",
    },
    "Power": {
        "frame_hi": "#f2cb6b",
        "frame_mid": "#9e6821",
        "frame_lo": "#4a2c09",
        "badge_bg": "#3b230b",
        "badge_stroke": "#e8ba55",
        "badge_text": "#ffe7a8",
    },
}

TOKEN_RE = re.compile(r'("Strike"|[A-Za-z]+|\d+|[^A-Za-z\d"]+)')


def format_line_tspans(line: str) -> str:
    """Apply keyword & numeric highlight styling within a description line."""
    parts: list[str] = []
    for tok in TOKEN_RE.findall(line):
        esc = escape(tok)
        if tok in KEYWORDS or tok == '"Strike"':
            parts.append(f'<tspan fill="#f7ca65" font-weight="700">{esc}</tspan>')
        elif tok.isdigit() or tok == "X":
            parts.append(f'<tspan fill="#ffffff" font-weight="700">{esc}</tspan>')
        else:
            parts.append(esc)
    return "".join(parts)


def render_description_lines(desc: str) -> str:
    """Wrap description cleanly inside the 252x138 rule box with zero overflow."""
    # Choose wrap width and font size based on length
    if len(desc) <= 45:
        wrap_w, font_size, line_h = 26, 14.5, 20.5
    elif len(desc) <= 78:
        wrap_w, font_size, line_h = 28, 13.5, 19.0
    else:
        wrap_w, font_size, line_h = 31, 12.5, 17.5

    lines = textwrap.wrap(desc, width=wrap_w)
    if len(lines) > 5:
        wrap_w, font_size, line_h = 34, 11.8, 16.5
        lines = textwrap.wrap(desc, width=wrap_w)

    box_center_y = 307.0
    total_h = (len(lines) - 1) * line_h
    start_y = box_center_y - total_h / 2.0 + font_size * 0.34

    out = []
    for idx, line in enumerate(lines):
        y = start_y + idx * line_h
        styled = format_line_tspans(line)
        out.append(
            f'    <text x="150" y="{y:.1f}" text-anchor="middle" '
            f'font-family="Georgia, \'Times New Roman\', serif" '
            f'font-size="{font_size}" fill="#efe3d6">{styled}</text>'
        )
    return "\n".join(out)


def art_frame_shapes(card_type: str, uid: str) -> tuple[str, str]:
    """Return (clipPath SVG, frame border SVG) tailored to Attack / Skill / Power."""
    if card_type == "Attack":
        # Angular battle-crest beveled frame
        d = "M 36 56 L 264 56 L 272 68 L 272 204 L 254 220 L 46 220 L 28 204 L 28 68 Z"
        clip = f'    <clipPath id="{uid}_artclip"><path d="{d}"/></clipPath>'
        frame = f"""    <path d="{d}" fill="none" stroke="#120708" stroke-width="6"/>
    <path d="{d}" fill="none" stroke="url(#{uid}_frame)" stroke-width="3.2"/>
    <path d="M 41 61 L 259 61 L 266 71 L 266 201 L 251 215 L 49 215 L 34 201 L 34 71 Z" fill="none" stroke="#ffd8c4" stroke-opacity="0.22" stroke-width="1"/>"""
        return clip, frame

    if card_type == "Power":
        # Ornate circular/oval arcane medallion frame
        clip = f'    <clipPath id="{uid}_artclip"><ellipse cx="150" cy="138" rx="108" ry="82"/></clipPath>'
        frame = f"""    <ellipse cx="150" cy="138" rx="109" ry="83" fill="none" stroke="#140908" stroke-width="7"/>
    <ellipse cx="150" cy="138" rx="109" ry="83" fill="none" stroke="url(#{uid}_frame)" stroke-width="3.8"/>
    <ellipse cx="150" cy="138" rx="103" ry="77" fill="none" stroke="#fff0b5" stroke-opacity="0.28" stroke-width="1"/>
    <circle cx="42" cy="138" r="4" fill="url(#{uid}_frame)" stroke="#1b0c09" stroke-width="1"/>
    <circle cx="258" cy="138" r="4" fill="url(#{uid}_frame)" stroke="#1b0c09" stroke-width="1"/>"""
        return clip, frame

    # Skill: classic rounded shield-arch frame
    clip = f'    <clipPath id="{uid}_artclip"><rect x="28" y="56" width="244" height="164" rx="14" ry="14"/></clipPath>'
    frame = f"""    <rect x="28" y="56" width="244" height="164" rx="14" ry="14" fill="none" stroke="#140809" stroke-width="6"/>
    <rect x="28" y="56" width="244" height="164" rx="14" ry="14" fill="none" stroke="url(#{uid}_frame)" stroke-width="3.2"/>
    <rect x="33" y="61" width="234" height="154" rx="10" ry="10" fill="none" stroke="#ffffff" stroke-opacity="0.18" stroke-width="1"/>"""
    return clip, frame


def build_card_svg(card: dict, art_defs: str, art_body: str) -> str:
    slug = card["enum_id"].lower()
    uid = f"c_{slug}"
    rarity = RARITY_THEMES[card["rarity"]]
    ctype = TYPE_THEMES[card["type"]]
    clip_svg, frame_svg = art_frame_shapes(card["type"], uid)

    name = card["name"]
    if len(name) <= 13:
        name_size = 17.5
    elif len(name) <= 16:
        name_size = 15.8
    else:
        name_size = 14.4

    cost_text = escape(card["cost"])
    upgrade_raw = f"+ {card['upgrade_note']}"
    upgrade_text = escape(upgrade_raw)
    upgrade_size = 8.1 if len(upgrade_raw) > 15 else 9.0
    upgrade_x = 183 if card["rarity"] == "Uncommon" else 178
    num_text = f"{card['num']:02d}/75"
    desc_svg = render_description_lines(card["description"])

    return f"""<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 420" width="300" height="420" role="img" aria-label="{escape(name)} - Ironclad {escape(card['rarity'])} {escape(card['type'])}">
  <title>{escape(name)} ({escape(card['enum_id'])})</title>
  <defs>
    <!-- Card Body & Rim Gradients -->
    <linearGradient id="{uid}_rim" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#7c635c"/>
      <stop offset="35%" stop-color="#3a2829"/>
      <stop offset="70%" stop-color="#211517"/>
      <stop offset="100%" stop-color="#6b514a"/>
    </linearGradient>
    <radialGradient id="{uid}_body" cx="50%" cy="32%" r="72%">
      <stop offset="0%" stop-color="#9c2620"/>
      <stop offset="48%" stop-color="#661414"/>
      <stop offset="100%" stop-color="#2d080a"/>
    </radialGradient>
    <linearGradient id="{uid}_frame" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="{ctype['frame_hi']}"/>
      <stop offset="50%" stop-color="{ctype['frame_mid']}"/>
      <stop offset="100%" stop-color="{ctype['frame_lo']}"/>
    </linearGradient>
    <linearGradient id="{uid}_banner" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="{rarity['banner_top']}"/>
      <stop offset="52%" stop-color="{rarity['banner_mid']}"/>
      <stop offset="100%" stop-color="{rarity['banner_bot']}"/>
    </linearGradient>
    <linearGradient id="{uid}_textbox" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#261718"/>
      <stop offset="100%" stop-color="#140c0d"/>
    </linearGradient>
    <radialGradient id="{uid}_orb" cx="35%" cy="30%" r="70%">
      <stop offset="0%" stop-color="#ffe082"/>
      <stop offset="35%" stop-color="#f56a25"/>
      <stop offset="78%" stop-color="#b51c12"/>
      <stop offset="100%" stop-color="#5c0806"/>
    </radialGradient>
    <linearGradient id="{uid}_orbrim" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#f2c47d"/>
      <stop offset="50%" stop-color="#7c4727"/>
      <stop offset="100%" stop-color="#2d140e"/>
    </linearGradient>
    <pattern id="{uid}_weave" width="12" height="12" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">
      <line x1="0" y1="0" x2="0" y2="12" stroke="#000000" stroke-opacity="0.10" stroke-width="2"/>
    </pattern>
{clip_svg}
    <!-- Bespoke Artwork Gradients -->
{art_defs}
  </defs>

  <!-- Outer Card Base -->
  <rect x="3" y="3" width="294" height="414" rx="18" ry="18" fill="#12090a"/>
  <rect x="6" y="6" width="288" height="408" rx="16" ry="16" fill="url(#{uid}_rim)"/>
  <rect x="12" y="12" width="276" height="396" rx="13" ry="13" fill="url(#{uid}_body)"/>
  <rect x="12" y="12" width="276" height="396" rx="13" ry="13" fill="url(#{uid}_weave)"/>
  <rect x="14" y="14" width="272" height="392" rx="11" ry="11" fill="none" stroke="#d99b7c" stroke-opacity="0.18" stroke-width="1"/>

  <!-- Forged Corner Rivets -->
  <circle cx="22" cy="398" r="2.6" fill="#6b524c" stroke="#1b0d0e" stroke-width="1"/>
  <circle cx="278" cy="398" r="2.6" fill="#6b524c" stroke="#1b0d0e" stroke-width="1"/>
  <circle cx="278" cy="22" r="2.6" fill="#6b524c" stroke="#1b0d0e" stroke-width="1"/>

  <!-- Bespoke Clipped Card Artwork -->
  <g clip-path="url(#{uid}_artclip)">
{art_body}
  </g>
{frame_svg}

  <!-- Top Rarity Nameplate Banner -->
  <path d="M 38 20 Q 150 11 268 20 L 276 34 L 268 48 Q 150 42 38 48 L 30 34 Z" fill="#130809" opacity="0.65" transform="translate(0, 2.5)"/>
  <path d="M 38 20 Q 150 11 268 20 L 276 34 L 268 48 Q 150 42 38 48 L 30 34 Z" fill="url(#{uid}_banner)" stroke="{rarity['banner_stroke']}" stroke-width="1.6"/>
  <path d="M 44 23 Q 150 15 262 23" fill="none" stroke="#ffffff" stroke-opacity="0.35" stroke-width="1"/>
  <text x="157" y="39.5" text-anchor="middle" font-family="Georgia, 'Times New Roman', serif" font-size="{name_size}" font-weight="700" fill="#1a0c0a" opacity="0.75">{escape(name)}</text>
  <text x="156" y="38.2" text-anchor="middle" font-family="Georgia, 'Times New Roman', serif" font-size="{name_size}" font-weight="700" fill="#fffaf0" letter-spacing="0.2">{escape(name)}</text>

  <!-- Energy Orb (Top Left) -->
  <circle cx="33" cy="34" r="24" fill="#140707" opacity="0.75"/>
  <circle cx="32" cy="33" r="22.5" fill="url(#{uid}_orbrim)" stroke="#170908" stroke-width="1.5"/>
  <circle cx="32" cy="33" r="18.2" fill="url(#{uid}_orb)"/>
  <path d="M 20 26 Q 27 17 40 20 Q 29 22 23 30 Z" fill="#fff5cc" opacity="0.48"/>
  <text x="32" y="40.5" text-anchor="middle" font-family="'Trebuchet MS', Verdana, sans-serif" font-size="22" font-weight="900" fill="#290705" stroke="#290705" stroke-width="3.6" stroke-linejoin="round">{cost_text}</text>
  <text x="32" y="40.5" text-anchor="middle" font-family="'Trebuchet MS', Verdana, sans-serif" font-size="22" font-weight="900" fill="#ffffff">{cost_text}</text>

  <!-- Description Box -->
  <rect x="22" y="232" width="256" height="148" rx="9" ry="9" fill="url(#{uid}_textbox)" stroke="#5c3a32" stroke-width="1.5"/>
  <rect x="25" y="235" width="250" height="142" rx="7" ry="7" fill="none" stroke="#000000" stroke-opacity="0.55" stroke-width="1"/>
  <!-- Subtle Top Accent Divider -->
  <line x1="56" y1="246" x2="244" y2="246" stroke="{ctype['badge_stroke']}" stroke-opacity="0.22" stroke-width="1"/>

  <!-- Card Type Pill (Overlapping Art Bottom) -->
  <path d="M 103 211 L 197 211 L 207 222 L 197 233 L 103 233 L 93 222 Z" fill="#120708" opacity="0.8" transform="translate(0, 1.5)"/>
  <path d="M 103 211 L 197 211 L 207 222 L 197 233 L 103 233 L 93 222 Z" fill="{ctype['badge_bg']}" stroke="{ctype['badge_stroke']}" stroke-width="1.5"/>
  <text x="150" y="225.8" text-anchor="middle" font-family="'Trebuchet MS', Verdana, sans-serif" font-size="10.5" font-weight="700" fill="{ctype['badge_text']}" letter-spacing="1.8">{escape(card['type'].upper())}</text>

  <!-- Rule Description Text -->
  <g>
{desc_svg}
  </g>

  <!-- Collector Footer: Rarity Gem, Upgrade Summary, Number -->
  <polygon points="34,394 40,388 46,394 40,400" fill="{rarity['gem']}" stroke="#1a0c0a" stroke-width="1"/>
  <polygon points="37,393 40,390 43,393 40,395" fill="{rarity['gem_hi']}" opacity="0.85"/>
  <text x="52" y="397.5" font-family="'Trebuchet MS', Verdana, sans-serif" font-size="8.8" font-weight="700" fill="{rarity['label_color']}" letter-spacing="1.1">{rarity['label']}</text>

  <text x="{upgrade_x}" y="397.5" text-anchor="middle" font-family="'Trebuchet MS', Verdana, sans-serif" font-size="{upgrade_size}" font-weight="700" fill="#82e585">{upgrade_text}</text>
  <text x="272" y="397.5" text-anchor="end" font-family="'Trebuchet MS', Verdana, sans-serif" font-size="8.4" font-weight="600" fill="#a88c86">{num_text}</text>
</svg>
"""


def main() -> None:
    CARDS_DIR.mkdir(parents=True, exist_ok=True)
    art_map: dict[str, tuple[str, str]] = {}
    art_map.update(ART_PACK_1)
    art_map.update(ART_PACK_2)
    art_map.update(ART_PACK_3)

    assert len(IRONCLAD_CARDS) == 75, f"Expected 75 cards, got {len(IRONCLAD_CARDS)}"
    missing = [c["enum_id"] for c in IRONCLAD_CARDS if c["enum_id"] not in art_map]
    assert not missing, f"Missing artwork for: {missing}"

    manifest = []
    for card in IRONCLAD_CARDS:
        enum_id = card["enum_id"]
        filename = f"{enum_id.lower()}.svg"
        art_defs, art_body = art_map[enum_id]
        svg_str = build_card_svg(card, art_defs, art_body)

        # Strict XML validation before writing
        root = ET.fromstring(svg_str)
        # Check for duplicate IDs within each standalone SVG
        ids = [el.attrib["id"] for el in root.iter() if "id" in el.attrib]
        if len(ids) != len(set(ids)):
            dupes = {i for i in ids if ids.count(i) > 1}
            raise ValueError(f"Duplicate SVG ids in {filename}: {dupes}")

        out_path = CARDS_DIR / filename
        out_path.write_text(svg_str, encoding="utf-8")

        entry = dict(card)
        entry["file"] = f"cards/{filename}"
        manifest.append(entry)

    (ROOT_DIR / "manifest.json").write_text(
        json.dumps(
            {
                "character": "IRONCLAD",
                "source_simulator": "https://github.com/gamerpuppy/sts_lightspeed (commit 7476a81)",
                "total_cards": len(manifest),
                "counts_by_rarity": {
                    r: sum(1 for c in manifest if c["rarity"] == r)
                    for r in ("Basic", "Common", "Uncommon", "Rare")
                },
                "counts_by_type": {
                    t: sum(1 for c in manifest if c["type"] == t)
                    for t in ("Attack", "Skill", "Power")
                },
                "cards": manifest,
            },
            indent=2,
        ),
        encoding="utf-8",
    )
    print(f"Successfully generated & XML-validated {len(manifest)} Ironclad SVG cards in {CARDS_DIR}")


if __name__ == "__main__":
    main()
