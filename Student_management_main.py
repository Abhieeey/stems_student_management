import base64
import datetime
import html
import inspect
import io
import json
import math
import os
import random
import re
import sqlite3

import altair as alt
import pandas as pd
import streamlit as st
import streamlit.components.v1 as components

# ==============================================================================
# 1. PAGE CONFIG & CONSTANTS
# ==============================================================================
st.set_page_config(
    page_title="AURA & CO. | Modern E-Commerce & Inventory Suite",
    page_icon="🛍️",
    layout="wide",
    initial_sidebar_state="expanded",
)

DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "ecommerce_store.db")

DEPARTMENTS = [
    ("Home", "🏠 Home Showcase", "All"),
    ("Page 1: Electronics", "⚡ Page 1: Electronics", "Electronics"),
    ("Page 2: Groceries", "🥑 Page 2: Groceries", "Groceries"),
    ("Page 3: Home Decoration", "🛋️ Page 3: Home Decoration", "Home Decoration"),
    ("Page 4: Dress & Fashion", "👗 Page 4: Dress & Fashion", "Dress & Fashion"),
    ("Page 5: Plants & Flowers", "🌿 Page 5: Plants & Flowers", "Plants & Flowers"),
]

THEME_PALETTES = {
    "Home": {
        "bg": "#FAF8F5",
        "card_bg": "#FFFFFF",
        "accent": "#111827",
        "highlight": "#C89D66",
        "soft": "#F3EDE4",
        "text": "#18181B",
        "banner_grad": "linear-gradient(135deg, #18181B 0%, #3F342A 100%)",
    },
    "Page 1: Electronics": {
        "bg": "#F4F7FB",
        "card_bg": "#FFFFFF",
        "accent": "#2563EB",
        "highlight": "#0EA5E9",
        "soft": "#E0ECFF",
        "text": "#0F172A",
        "banner_grad": "linear-gradient(135deg, #0F172A 0%, #1E3A8A 100%)",
    },
    "Page 2: Groceries": {
        "bg": "#F5FAF4",
        "card_bg": "#FFFFFF",
        "accent": "#15803D",
        "highlight": "#EA580C",
        "soft": "#DCFCE7",
        "text": "#14301D",
        "banner_grad": "linear-gradient(135deg, #14532D 0%, #16A34A 100%)",
    },
    "Page 3: Home Decoration": {
        "bg": "#FBF9F6",
        "card_bg": "#FFFFFF",
        "accent": "#785A3C",
        "highlight": "#B48A5A",
        "soft": "#EFE8DF",
        "text": "#292524",
        "banner_grad": "linear-gradient(135deg, #292524 0%, #6D5239 100%)",
    },
    "Page 4: Dress & Fashion": {
        "bg": "#FDF9FA",
        "card_bg": "#FFFFFF",
        "accent": "#BE185D",
        "highlight": "#18181B",
        "soft": "#FCE7F3",
        "text": "#1F1622",
        "banner_grad": "linear-gradient(135deg, #18181B 0%, #831843 100%)",
    },
    "Page 5: Plants & Flowers": {
        "bg": "#F2F8F3",
        "card_bg": "#FFFFFF",
        "accent": "#166534",
        "highlight": "#B45309",
        "soft": "#DCF3E2",
        "text": "#122B1A",
        "banner_grad": "linear-gradient(135deg, #064E3B 0%, #15803D 100%)",
    },
    "Face 2": {
        "bg": "#F8FAFC",
        "card_bg": "#FFFFFF",
        "accent": "#0F172A",
        "highlight": "#0D9488",
        "soft": "#E2E8F0",
        "text": "#0F172A",
        "banner_grad": "linear-gradient(135deg, #0F172A 0%, #0D9488 100%)",
    },
}


# ==============================================================================
# 2. CUSTOM BASE64 SVG PRODUCT ARTWORK ENGINE (OFFLINE-SAFE, CRISP 3D STYLE)
# ==============================================================================
def _svg_to_data_uri(svg_body: str, bg1: str = "#F4F4F5", bg2: str = "#E4E4E7") -> str:
    uid = abs(hash(svg_body + bg1 + bg2)) % 1000000
    full_svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 260 200" width="260" height="200">
    <defs>
      <linearGradient id="bg_{uid}" x1="0" y1="0" x2="1" y2="1">
        <stop offset="0%" stop-color="{bg1}"/>
        <stop offset="100%" stop-color="{bg2}"/>
      </linearGradient>
      <radialGradient id="sh_{uid}" cx="50%" cy="50%" r="50%">
        <stop offset="0%" stop-color="rgba(0,0,0,0.22)"/>
        <stop offset="100%" stop-color="rgba(0,0,0,0)"/>
      </radialGradient>
    </defs>
    <rect width="260" height="200" rx="18" fill="url(#bg_{uid})"/>
    <ellipse cx="130" cy="172" rx="68" ry="11" fill="url(#sh_{uid})"/>
    {svg_body}
    </svg>"""
    encoded = base64.b64encode(full_svg.encode("utf-8")).decode("utf-8")
    return f"data:image/svg+xml;base64,{encoded}"


def get_product_image_uri(art_key: str, accent: str = "#1E293B") -> str:
    arts = {
        # --- ELECTRONICS ---
        "tv": (
            f'<rect x="38" y="34" width="184" height="106" rx="8" fill="#0F172A" stroke="#475569" stroke-width="4"/>'
            f'<rect x="46" y="42" width="168" height="90" rx="4" fill="#1D4ED8"/>'
            f'<path d="M46 132 L110 70 L165 110 L214 55 L214 132 Z" fill="#38BDF8" opacity="0.65"/>'
            f'<circle cx="90" cy="68" r="14" fill="#FDE047" opacity="0.85"/>'
            f'<rect x="120" y="140" width="20" height="18" fill="#334155"/>'
            f'<rect x="85" y="156" width="90" height="7" rx="3" fill="#1E293B"/>',
            "#E0E7FF", "#C7D2FE"
        ),
        "phone": (
            f'<rect x="92" y="24" width="76" height="142" rx="14" fill="#0F172A"/>'
            f'<rect x="97" y="30" width="66" height="130" rx="10" fill="#38BDF8"/>'
            f'<circle cx="130" cy="95" r="24" fill="#FFFFFF" opacity="0.35"/>'
            f'<rect x="116" y="34" width="28" height="6" rx="3" fill="#0F172A"/>'
            f'<circle cx="130" cy="150" r="4" fill="#E0F2FE"/>',
            "#DBEAFE", "#BFDBFE"
        ),
        "headphone": (
            f'<path d="M72 108 C72 52 188 52 188 108" fill="none" stroke="#1E293B" stroke-width="14" stroke-linecap="round"/>'
            f'<path d="M76 105 C76 58 184 58 184 105" fill="none" stroke="#CBD5E1" stroke-width="6" stroke-linecap="round"/>'
            f'<ellipse cx="74" cy="122" rx="18" ry="28" fill="#0F172A"/>'
            f'<ellipse cx="186" cy="122" rx="18" ry="28" fill="#0F172A"/>'
            f'<ellipse cx="78" cy="122" rx="8" ry="19" fill="#334155"/>'
            f'<ellipse cx="182" cy="122" rx="8" ry="19" fill="#334155"/>',
            "#F1F5F9", "#E2E8F0"
        ),
        "computer": (
            f'<rect x="52" y="36" width="156" height="96" rx="8" fill="#1E293B"/>'
            f'<rect x="59" y="43" width="142" height="80" rx="4" fill="#0EA5E9"/>'
            f'<polygon points="40,148 220,148 206,134 54,134" fill="#94A3B8"/>'
            f'<rect x="108" y="139" width="44" height="5" rx="2" fill="#475569"/>',
            "#E0F2FE", "#BAE6FD"
        ),
        "tablet": (
            f'<rect x="64" y="30" width="132" height="128" rx="12" fill="#0F172A"/>'
            f'<rect x="72" y="38" width="116" height="112" rx="6" fill="#6366F1"/>'
            f'<circle cx="130" cy="94" r="32" fill="#A5B4FC" opacity="0.5"/>'
            f'<line x1="175" y1="55" x2="208" y2="128" stroke="#E2E8F0" stroke-width="6" stroke-linecap="round"/>',
            "#EDE9FE", "#DDD6FE"
        ),
        "speaker": (
            f'<rect x="92" y="34" width="76" height="126" rx="24" fill="#1E293B"/>'
            f'<circle cx="130" cy="76" r="20" fill="#334155" stroke="#64748B" stroke-width="3"/>'
            f'<circle cx="130" cy="124" r="26" fill="#334155" stroke="#64748B" stroke-width="3"/>'
            f'<circle cx="130" cy="124" r="10" fill="#38BDF8"/>',
            "#E2E8F0", "#CBD5E1"
        ),
        "gaming": (
            f'<path d="M62 112 C62 82 95 76 112 86 L148 86 C165 76 198 82 198 112 L205 144 C206 156 188 160 176 146 L160 128 L100 128 L84 146 C72 160 54 156 55 144 Z" fill="#1E293B"/>'
            f'<circle cx="94" cy="106" r="10" fill="#38BDF8"/>'
            f'<circle cx="164" cy="98" r="5" fill="#F43F5E"/>'
            f'<circle cx="176" cy="108" r="5" fill="#22C55E"/>'
            f'<circle cx="154" cy="108" r="5" fill="#EAB308"/>'
            f'<circle cx="164" cy="118" r="5" fill="#3B82F6"/>',
            "#E0E7FF", "#C7D2FE"
        ),
        "gpu": (
            f'<rect x="44" y="64" width="172" height="72" rx="8" fill="#0F172A"/>'
            f'<rect x="50" y="70" width="160" height="60" rx="5" fill="#1E293B"/>'
            f'<circle cx="90" cy="100" r="22" fill="#334155" stroke="#38BDF8" stroke-width="2"/>'
            f'<circle cx="145" cy="100" r="22" fill="#334155" stroke="#38BDF8" stroke-width="2"/>'
            f'<rect x="178" y="78" width="24" height="44" rx="3" fill="#0284C7"/>'
            f'<rect x="74" y="136" width="84" height="8" fill="#F59E0B"/>',
            "#E0F2FE", "#CBD5E1"
        ),
        "ram": (
            f'<rect x="42" y="74" width="176" height="46" rx="4" fill="#1E293B"/>'
            f'<rect x="46" y="70" width="168" height="10" rx="3" fill="#EC4899"/>'
            f'<rect x="58" y="88" width="24" height="24" fill="#334155"/>'
            f'<rect x="94" y="88" width="24" height="24" fill="#334155"/>'
            f'<rect x="130" y="88" width="24" height="24" fill="#334155"/>'
            f'<rect x="166" y="88" width="24" height="24" fill="#334155"/>'
            f'<rect x="52" y="120" width="156" height="8" fill="#F59E0B"/>',
            "#FCE7F3", "#DDD6FE"
        ),
        "storage": (
            f'<rect x="72" y="42" width="116" height="114" rx="10" fill="#1E293B"/>'
            f'<rect x="82" y="52" width="96" height="72" rx="6" fill="#0284C7"/>'
            f'<circle cx="130" cy="88" r="22" fill="#E0F2FE" opacity="0.8"/>'
            f'<circle cx="130" cy="88" r="7" fill="#0F172A"/>'
            f'<rect x="94" y="136" width="72" height="8" rx="3" fill="#F59E0B"/>',
            "#E0F2FE", "#E2E8F0"
        ),

        # --- GROCERIES ---
        "fruits": (
            f'<circle cx="105" cy="112" r="34" fill="#EF4444"/>'
            f'<path d="M105 78 Q115 58 132 64 Q118 78 105 78 Z" fill="#16A34A"/>'
            f'<circle cx="154" cy="118" r="30" fill="#F97316"/>'
            f'<circle cx="145" cy="108" r="4" fill="#FDBA74"/>'
            f'<path d="M72 135 Q130 170 188 135 L176 156 Q130 175 84 156 Z" fill="#92400E"/>',
            "#FEF3C7", "#FDE68A"
        ),
        "vegetables": (
            f'<ellipse cx="110" cy="118" rx="28" ry="34" fill="#15803D"/>'
            f'<circle cx="110" cy="86" r="18" fill="#22C55E"/>'
            f'<circle cx="96" cy="94" r="14" fill="#16A34A"/>'
            f'<circle cx="124" cy="94" r="14" fill="#16A34A"/>'
            f'<path d="M148 82 L182 146 L142 150 Z" fill="#F97316"/>'
            f'<path d="M164 84 L156 64 M164 84 L174 66" stroke="#15803D" stroke-width="5" stroke-linecap="round"/>',
            "#DCFCE7", "#BBF7D0"
        ),
        "food": (
            f'<ellipse cx="130" cy="126" rx="58" ry="28" fill="#D97706"/>'
            f'<ellipse cx="130" cy="118" rx="52" ry="22" fill="#F59E0B"/>'
            f'<path d="M98 106 L112 124 M126 102 L138 122 M152 106 L162 124" stroke="#FEF3C7" stroke-width="4" stroke-linecap="round"/>'
            f'<rect x="78" y="64" width="38" height="58" rx="8" fill="#16A34A" opacity="0.9"/>',
            "#FFEDD5", "#FED7AA"
        ),

        # --- HOME DECOR ---
        "lights": (
            f'<line x1="130" y1="16" x2="130" y2="62" stroke="#44403C" stroke-width="4"/>'
            f'<path d="M76 112 C76 64 184 64 184 112 Z" fill="#292524"/>'
            f'<ellipse cx="130" cy="112" rx="54" ry="12" fill="#FDE047"/>'
            f'<circle cx="130" cy="116" r="14" fill="#FEF9C3"/>',
            "#F5F5F4", "#E7E5E4"
        ),
        "sofa": (
            f'<rect x="46" y="76" width="168" height="54" rx="16" fill="#D6D3D1"/>'
            f'<rect x="38" y="96" width="28" height="48" rx="10" fill="#A8A29E"/>'
            f'<rect x="194" y="96" width="28" height="48" rx="10" fill="#A8A29E"/>'
            f'<rect x="56" y="108" width="148" height="36" rx="8" fill="#E7E5E4"/>'
            f'<rect x="60" y="144" width="10" height="16" fill="#57534E"/>'
            f'<rect x="190" y="144" width="10" height="16" fill="#57534E"/>',
            "#F5F0EB", "#E8DFD5"
        ),
        "chair": (
            f'<path d="M84 150 L84 66 C84 42 120 42 120 66 L120 150" fill="none" stroke="#D6CFC7" stroke-width="22" stroke-linecap="round"/>'
            f'<path d="M140 150 L140 66 C140 42 176 42 176 66 L176 150" fill="none" stroke="#C5BDB4" stroke-width="22" stroke-linecap="round"/>'
            f'<ellipse cx="130" cy="108" rx="46" ry="16" fill="#B45309"/>',
            "#F5F5F4", "#E7E5E4"
        ),
        "table": (
            f'<ellipse cx="130" cy="78" rx="76" ry="22" fill="#92400E"/>'
            f'<ellipse cx="130" cy="74" rx="72" ry="18" fill="#B45309"/>'
            f'<path d="M112 96 L98 156 L162 156 L148 96 Z" fill="#78350F"/>',
            "#F5EFE6", "#E6DCCF"
        ),
        "fan": (
            f'<line x1="130" y1="20" x2="130" y2="74" stroke="#44403C" stroke-width="6"/>'
            f'<ellipse cx="76" cy="84" rx="44" ry="12" fill="#92400E"/>'
            f'<ellipse cx="184" cy="84" rx="44" ry="12" fill="#92400E"/>'
            f'<ellipse cx="130" cy="104" rx="14" ry="30" fill="#B45309"/>'
            f'<circle cx="130" cy="84" r="18" fill="#1C1917"/>'
            f'<circle cx="130" cy="88" r="10" fill="#FEF08A"/>',
            "#F5F5F4", "#E5E7EB"
        ),
        "tile": (
            f'<polygon points="130,36 206,76 130,116 54,76" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="3"/>'
            f'<polygon points="130,54 196,90 130,126 64,90" fill="#E2E8F0" stroke="#94A3B8" stroke-width="2"/>'
            f'<polygon points="130,72 196,108 130,144 64,108" fill="#CBD5E1" stroke="#64748B" stroke-width="2"/>',
            "#F1F5F9", "#E2E8F0"
        ),

        # --- DRESS & FASHION ---
        "shirt": (
            f'<path d="M84 42 L112 34 L130 48 L148 34 L176 42 L202 82 L176 96 L166 78 L166 156 L94 156 L94 78 L84 96 L58 82 Z" fill="{accent}"/>'
            f'<path d="M112 34 L130 56 L148 34" fill="none" stroke="#FFFFFF" stroke-width="3"/>',
            "#FDF2F8", "#FCE7F3"
        ),
        "pants": (
            f'<path d="M84 36 L176 36 L184 158 L144 158 L130 88 L116 158 L76 158 Z" fill="#1E3A8A"/>'
            f'<line x1="84" y1="48" x2="176" y2="48" stroke="#60A5FA" stroke-width="3"/>',
            "#EFF6FF", "#DBEAFE"
        ),
        "tee": (
            f'<path d="M82 46 L108 38 C118 50 142 50 152 38 L178 46 L206 78 L182 98 L168 82 L168 156 L92 156 L92 82 L78 98 L54 78 Z" fill="#18181B"/>'
            f'<circle cx="130" cy="96" r="18" fill="#EC4899" opacity="0.85"/>',
            "#F4F4F5", "#E4E4E7"
        ),
        "shoes": (
            f'<path d="M56 128 C56 106 86 96 104 76 L132 94 C156 106 202 108 206 132 L206 146 L56 146 Z" fill="#18181B"/>'
            f'<rect x="54" y="138" width="154" height="12" rx="5" fill="#FFFFFF"/>'
            f'<path d="M112 114 L152 126" stroke="#EC4899" stroke-width="6" stroke-linecap="round"/>',
            "#F4F4F5", "#FCE7F3"
        ),
        "heels": (
            f'<path d="M68 62 L92 62 L134 128 L194 134 C202 136 204 146 190 146 L116 146 L86 96 L84 146 L72 146 Z" fill="#BE185D"/>',
            "#FFF1F2", "#FFE4E6"
        ),
        "specs": (
            f'<rect x="54" y="76" width="64" height="44" rx="16" fill="#0F172A" opacity="0.85" stroke="#B45309" stroke-width="5"/>'
            f'<rect x="142" y="76" width="64" height="44" rx="16" fill="#0F172A" opacity="0.85" stroke="#B45309" stroke-width="5"/>'
            f'<path d="M118 92 Q130 82 142 92" fill="none" stroke="#B45309" stroke-width="5"/>',
            "#FEF3C7", "#FDE68A"
        ),
        "jewelry": (
            f'<circle cx="130" cy="108" r="42" fill="none" stroke="#D97706" stroke-width="9"/>'
            f'<polygon points="130,44 148,64 130,82 112,64" fill="#38BDF8" stroke="#0284C7" stroke-width="2"/>'
            f'<circle cx="94" cy="134" r="7" fill="#FEF3C7"/>'
            f'<circle cx="166" cy="134" r="7" fill="#FEF3C7"/>',
            "#FFFBEB", "#FEF3C7"
        ),
        "bag": (
            f'<path d="M96 68 C96 36 164 36 164 68" fill="none" stroke="#18181B" stroke-width="8"/>'
            f'<rect x="66" y="68" width="128" height="88" rx="14" fill="{accent}"/>'
            f'<path d="M66 92 L130 118 L194 92" fill="none" stroke="#FFFFFF" stroke-width="3" opacity="0.5"/>'
            f'<rect x="120" y="108" width="20" height="16" rx="4" fill="#FBBF24"/>',
            "#FAF5FF", "#FCE7F3"
        ),

        # --- PLANTS & FLOWERS (REFERENCING IMAGES 7, 8, 10, 11, 12) ---
        "monstera": (
            f'<path d="M94 128 L104 164 L156 164 L166 128 Z" fill="#D6D3D1"/>'
            f'<ellipse cx="102" cy="84" rx="34" ry="26" fill="#15803D"/>'
            f'<ellipse cx="158" cy="82" rx="34" ry="28" fill="#166534"/>'
            f'<ellipse cx="130" cy="64" rx="32" ry="28" fill="#22C55E"/>'
            f'<line x1="78" y1="84" x2="96" y2="84" stroke="#F2F8F3" stroke-width="4" stroke-linecap="round"/>'
            f'<line x1="164" y1="78" x2="184" y2="78" stroke="#F2F8F3" stroke-width="4" stroke-linecap="round"/>'
            f'<line x1="130" y1="64" x2="130" y2="128" stroke="#14532D" stroke-width="4"/>',
            "#ECFDF5", "#D1FAE5"
        ),
        "palm": (
            f'<path d="M98 130 L106 164 L154 164 L162 130 Z" fill="#E7E5E4"/>'
            f'<path d="M130 130 Q95 72 52 72" fill="none" stroke="#15803D" stroke-width="10" stroke-linecap="round"/>'
            f'<path d="M130 130 Q165 72 208 72" fill="none" stroke="#16A34A" stroke-width="10" stroke-linecap="round"/>'
            f'<path d="M130 130 Q112 52 84 34" fill="none" stroke="#22C55E" stroke-width="9" stroke-linecap="round"/>'
            f'<path d="M130 130 Q148 52 176 34" fill="none" stroke="#166534" stroke-width="9" stroke-linecap="round"/>',
            "#F0FDF4", "#DCFCE7"
        ),
        "peace_lily": (
            f'<path d="M96 130 L104 164 L156 164 L164 130 Z" fill="#292524"/>'
            f'<ellipse cx="98" cy="110" rx="28" ry="18" fill="#166534"/>'
            f'<ellipse cx="162" cy="110" rx="28" ry="18" fill="#15803D"/>'
            f'<ellipse cx="130" cy="108" rx="30" ry="20" fill="#22C55E"/>'
            f'<path d="M104 82 C92 52 116 42 118 76 Z" fill="#FFFFFF"/>'
            f'<path d="M148 76 C136 44 166 44 162 78 Z" fill="#FFFFFF"/>'
            f'<line x1="108" y1="68" x2="108" y2="56" stroke="#FACC15" stroke-width="4" stroke-linecap="round"/>'
            f'<line x1="152" y1="66" x2="152" y2="54" stroke="#FACC15" stroke-width="4" stroke-linecap="round"/>',
            "#ECFDF5", "#E2E8F0"
        ),
        "bird_paradise": (
            f'<path d="M100 134 L106 164 L154 164 L160 134 Z" fill="#57534E"/>'
            f'<ellipse cx="92" cy="82" rx="16" ry="44" transform="rotate(-20 92 82)" fill="#15803D"/>'
            f'<ellipse cx="168" cy="82" rx="16" ry="44" transform="rotate(20 168 82)" fill="#166534"/>'
            f'<polygon points="130,40 166,64 130,72" fill="#F97316"/>'
            f'<polygon points="130,46 154,54 130,66" fill="#3B82F6"/>'
            f'<line x1="130" y1="68" x2="130" y2="134" stroke="#16A34A" stroke-width="6"/>',
            "#FFF7ED", "#DCFCE7"
        ),
        "fern": (
            f'<path d="M92 132 L104 164 L156 164 L168 132 Z" fill="#B45309"/>'
            f'<path d="M130 132 Q74 106 54 78" fill="none" stroke="#65A30D" stroke-width="14" stroke-linecap="round"/>'
            f'<path d="M130 132 Q186 106 206 78" fill="none" stroke="#84CC16" stroke-width="14" stroke-linecap="round"/>'
            f'<path d="M130 132 Q104 86 92 50" fill="none" stroke="#4D7C0F" stroke-width="14" stroke-linecap="round"/>'
            f'<path d="M130 132 Q156 86 168 50" fill="none" stroke="#65A30D" stroke-width="14" stroke-linecap="round"/>',
            "#F7FEE7", "#ECFCCB"
        ),
        "rose": (
            f'<rect x="108" y="106" width="44" height="58" rx="8" fill="#BAE6FD" opacity="0.7"/>'
            f'<line x1="130" y1="68" x2="130" y2="146" stroke="#15803D" stroke-width="4"/>'
            f'<circle cx="110" cy="68" r="20" fill="#E11D48"/>'
            f'<circle cx="150" cy="68" r="20" fill="#BE123C"/>'
            f'<circle cx="130" cy="52" r="22" fill="#F43F5E"/>'
            f'<circle cx="130" cy="52" r="10" fill="#9F1239"/>',
            "#FFF1F2", "#FFE4E6"
        ),
        "orchid": (
            f'<ellipse cx="130" cy="146" rx="34" ry="18" fill="#F5F5F4" stroke="#D6D3D1" stroke-width="2"/>'
            f'<path d="M130 134 Q112 72 156 42" fill="none" stroke="#166534" stroke-width="5"/>'
            f'<circle cx="136" cy="64" r="14" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="2"/>'
            f'<circle cx="156" cy="48" r="12" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="2"/>'
            f'<circle cx="136" cy="64" r="5" fill="#EC4899"/>',
            "#FAF5FF", "#F3E8FF"
        ),
        "tulip": (
            f'<rect x="106" y="108" width="48" height="56" rx="10" fill="#FDE68A"/>'
            f'<line x1="112" y1="74" x2="120" y2="114" stroke="#15803D" stroke-width="4"/>'
            f'<line x1="148" y1="74" x2="140" y2="114" stroke="#15803D" stroke-width="4"/>'
            f'<path d="M96 58 C96 86 128 86 128 58 L112 70 Z" fill="#FB7185"/>'
            f'<path d="M132 58 C132 86 164 86 164 58 L148 70 Z" fill="#F472B6"/>',
            "#FDF2F8", "#FCE7F3"
        ),
        "sunflower": (
            f'<rect x="106" y="110" width="48" height="54" rx="8" fill="#E7E5E4"/>'
            f'<circle cx="130" cy="70" r="32" fill="#FACC15"/>'
            f'<circle cx="130" cy="70" r="16" fill="#78350F"/>'
            f'<line x1="130" y1="100" x2="130" y2="120" stroke="#15803D" stroke-width="5"/>',
            "#FEFCE8", "#FEF08A"
        ),
    }
    svg_body, bg1, bg2 = arts.get(art_key, arts["chair"])
    return _svg_to_data_uri(svg_body, bg1, bg2)


# ==============================================================================
# 3. DATABASE LAYER (SQLITE PERSISTENCE FOR PRODUCTS, STOCK & BILLING)
# ==============================================================================
def get_conn():
    conn = sqlite3.connect(DB_PATH, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    return conn


def seed_catalog():
    # (sku, name, department, category, sub_group, price, old_price, stock, rating, reviews, badge, art_key, accent, color_dots, desc)
    return [
        # --- PAGE 1: ELECTRONICS ---
        ("EL-01", "AuraVision 65\" 4K OLED Smart TV", "Electronics", "TV", "Home Cinema", 899.00, 1199.00, 14, 4.9, 342, "25% OFF", "tv", "#1D4ED8", "#0F172A,#64748B", "Ultra-thin HDR10+ OLED panel with Dolby Atmos spatial speakers."),
        ("EL-02", "AuraPro 16 Titanium Phone", "Electronics", "Phone", "Mobile", 799.00, 949.00, 22, 4.8, 510, "HOT", "phone", "#2563EB", "#1E293B,#94A3B8,#2563EB", "Pro triple-lens camera, 120Hz ProMotion display & 5G."),
        ("EL-03", "Roco Wireless ANC Headphone", "Electronics", "Headphone", "Audio", 49.00, 89.00, 35, 4.9, 890, "45% OFF", "headphone", "#0F172A", "#0F172A,#E2E8F0,#2563EB", "40-hour battery life with hybrid active noise cancellation."),
        ("EL-04", "StudioBook M4 Pro Computer", "Electronics", "Computer", "Workstation", 1299.00, 1499.00, 9, 4.9, 215, "BESTSELLER", "computer", "#0284C7", "#334155,#CBD5E1", "16-core creator laptop with liquid retina anti-glare display."),
        ("EL-05", "SlatePad Pro 12.9\" Tablet", "Electronics", "Tablets", "Mobile", 549.00, 649.00, 18, 4.7, 174, "15% OFF", "tablet", "#4F46E5", "#1E293B,#6366F1", "Ultra-responsive stylus support for digital illustration."),
        ("EL-06", "Pulse360 Bluetooth Speaker", "Electronics", "Bluetooth Speaker", "Audio", 79.00, 119.00, 28, 4.8, 405, "33% OFF", "speaker", "#0EA5E9", "#0F172A,#0EA5E9,#DC2626", "Waterproof IP67 360-degree deep bass wireless speaker."),
        ("EL-07", "Nova Pro Gaming Controller & Kit", "Electronics", "Gaming Accessories", "Gaming", 64.00, 89.00, 30, 4.9, 620, "HOT", "gaming", "#2563EB", "#1E293B,#FFFFFF,#2563EB", "Hall-effect triggers with low-latency wireless dongle."),
        ("EL-08", "RTX 5080 Phantom Graphics Card", "Electronics", "Graphics Card", "PC Parts", 999.00, 1149.00, 6, 5.0, 128, "ONLY 6 LEFT", "gpu", "#0284C7", "#0F172A,#38BDF8", "Triple-fan vapor chamber cooling for 4K ray-tracing."),
        ("EL-09", "HyperVolt 32GB DDR5 RGB RAM", "Electronics", "RAM", "PC Parts", 129.00, 169.00, 24, 4.8, 290, "24% OFF", "ram", "#EC4899", "#1E293B,#EC4899", "6400MHz low-latency dual-channel overclocking memory."),
        ("EL-10", "Velocity 2TB NVMe Gen5 SSD", "Electronics", "SSD Storage", "Storage", 159.00, 210.00, 26, 4.9, 340, "SALE", "storage", "#0284C7", "#0F172A,#0284C7", "Blazing 12,400 MB/s read speeds with graphene heatsink."),
        ("EL-11", "VaultMax 8TB Enterprise HDD", "Electronics", "HDD Storage", "Storage", 189.00, 239.00, 16, 4.7, 155, "21% OFF", "storage", "#334155", "#1E293B,#94A3B8", "7200 RPM helium-sealed high-capacity archive drive."),

        # --- PAGE 2: GROCERIES ---
        ("GR-01", "Organic Hass Avocado & Fruit Box", "Groceries", "Fruits", "Fresh Produce", 18.50, 24.00, 45, 4.9, 310, "FRESH", "fruits", "#16A34A", "#16A34A,#F97316", "Tree-ripened avocados, berries, and seasonal orchard fruits."),
        ("GR-02", "Crisp Hydroponic Veggie Basket", "Groceries", "Vegetables", "Fresh Produce", 14.90, 19.50, 50, 4.8, 275, "ORGANIC", "vegetables", "#15803D", "#15803D,#F97316", "Pesticide-free broccoli, kale, carrots & bell peppers."),
        ("GR-03", "Alphonso Mango & Berry Medley", "Groceries", "Fruits", "Fresh Produce", 22.00, 28.00, 20, 5.0, 412, "SEASONAL", "fruits", "#EA580C", "#F59E0B,#EF4444", "Hand-picked golden mangoes paired with sweet blueberries."),
        ("GR-04", "Artisan Sourdough & Olive Pantry", "Groceries", "Food Items", "Gourmet Pantry", 16.00, 21.00, 32, 4.9, 198, "24% OFF", "food", "#D97706", "#D97706,#16A34A", "Slow-fermented loaf with cold-pressed extra virgin olive oil."),
        ("GR-05", "Heirloom Tomato & Baby Spinach", "Groceries", "Vegetables", "Fresh Produce", 9.90, 13.00, 40, 4.7, 164, "FARM PICK", "vegetables", "#16A34A", "#EF4444,#16A34A", "Vine-ripened heirloom tomatoes and tender baby spinach."),
        ("GR-06", "Ceremonial Matcha & Honey Granola", "Groceries", "Food Items", "Breakfast", 24.50, 32.00, 25, 4.9, 240, "BESTSELLER", "food", "#15803D", "#15803D,#F59E0B", "Stone-ground Japanese matcha + roasted almond granola."),

        # --- PAGE 3: HOME DECORATION ---
        ("HD-01", "Luminous Halo Pendant Light", "Home Decoration", "Lights", "Lighting", 145.00, 195.00, 15, 4.9, 204, "26% OFF", "lights", "#292524", "#292524,#D97706", "Architectural matte dome pendant casting warm 2700K glow."),
        ("HD-02", "Darion Cloud Modular Sofa", "Home Decoration", "Sofa", "Living Room", 1190.00, 1490.00, 7, 4.9, 165, "20% OFF", "sofa", "#785A3C", "#E7E5E4,#A8A29E,#57534E", "Deep-seated stain-resistant bouclé modular 3-seater."),
        ("HD-03", "Silvana Sculptural Arch Chair", "Home Decoration", "Chair", "Accent Seating", 389.00, 460.00, 12, 5.0, 289, "DESIGN PICK", "chair", "#B45309", "#D6CFC7,#B45309", "Curved upholstered legs with saddle-leather cushion."),
        ("HD-04", "Nordic Oak 6-Seater Dining Set", "Home Decoration", "Dining Table & Set", "Dining", 849.00, 1099.00, 5, 4.8, 92, "ONLY 5 LEFT", "table", "#78350F", "#92400E,#44403C", "Solid white oak table with 6 ergonomic spindle chairs."),
        ("HD-05", "AeroSilent Walnut Ceiling Fan", "Home Decoration", "Fan", "Cooling & Air", 215.00, 275.00, 19, 4.8, 144, "22% OFF", "fan", "#92400E", "#78350F,#1C1917", "Whisper-quiet DC motor with dimmable integrated LED."),
        ("HD-06", "Carrara Matte Porcelain Floor Tile", "Home Decoration", "Floor Tile", "Surfaces", 68.00, 88.00, 60, 4.9, 318, "PER BOX", "tile", "#64748B", "#F8FAFC,#CBD5E1", "24x24 Italian marble-vein anti-slip porcelain tiles (15 sq.ft)."),

        # --- PAGE 4: DRESS & FASHION (MALE & FEMALE) ---
        ("DF-01", "Male Oxford Tailored Linen Shirt", "Dress & Fashion", "Male - Shirts", "Male", 48.00, 68.00, 28, 4.8, 188, "29% OFF", "shirt", "#1E3A8A", "#FFFFFF,#93C5FD,#1E3A8A", "Breathable European flax linen button-down shirt."),
        ("DF-02", "Male Relaxed Pleated Chino Pants", "Dress & Fashion", "Male - Pants", "Male", 56.00, 79.00, 24, 4.7, 142, "NEW", "pants", "#334155", "#1E293B,#D6D3D1", "Tailored wide-tapered trousers with stretch comfort waist."),
        ("DF-03", "Male StreetDrop Oversized Tee", "Dress & Fashion", "Male - Oversized Tees", "Male", 32.00, 45.00, 42, 4.9, 390, "GEN-Z HIT", "tee", "#18181B", "#18181B,#F4F4F5,#EC4899", "300GSM drop-shoulder boxy heavyweight cotton tee."),
        ("DF-04", "Male Raw Indigo Gen-Z Baggy Jeans", "Dress & Fashion", "Male - Baggy Jeans", "Male", 69.00, 95.00, 26, 4.9, 275, "27% OFF", "pants", "#1D4ED8", "#1E3A8A,#60A5FA", "Relaxed skate-fit wide denim with contrast stitching."),
        ("DF-05", "Male Retro Court Leather Shoes", "Dress & Fashion", "Male - Shoes & Accessories", "Male", 110.00, 145.00, 18, 4.8, 224, "HOT", "shoes", "#18181B", "#FFFFFF,#18181B", "Full-grain leather low-top sneakers + minimalist buckle belt."),
        ("DF-06", "Female Silk Drape Shirt & Pants", "Dress & Fashion", "Female - Shirts & Pants", "Female", 78.00, 110.00, 20, 4.9, 264, "29% OFF", "shirt", "#BE185D", "#FCE7F3,#18181B", "Satin-finish button shirt paired with wide-leg trousers."),
        ("DF-07", "Female Tortoise Optical Specs", "Dress & Fashion", "Female - Specs", "Female", 44.00, 65.00, 30, 4.8, 178, "32% OFF", "specs", "#92400E", "#78350F,#18181B", "UV400 blue-light & sun frame in sculpted acetate."),
        ("DF-08", "Female Baggy Jeans & Ribbed Crop Top", "Dress & Fashion", "Female - Baggy Jeans & Crop Top", "Female", 64.00, 89.00, 25, 4.9, 340, "TRENDING", "pants", "#2563EB", "#60A5FA,#FFFFFF", "High-rise baggy vintage wash denim with studio crop tee."),
        ("DF-09", "Female Pearl Waist Chain & Jewelry Set", "Dress & Fashion", "Female - Jewelleries", "Female", 52.00, 78.00, 34, 4.9, 295, "BRACELET+RING", "jewelry", "#D97706", "#FBBF24,#E2E8F0", "18K gold-plated waist chain, bracelet, ring, earrings & bangles."),
        ("DF-10", "Female Sculpted Stiletto Heels", "Dress & Fashion", "Female - Shoes & Heels", "Female", 94.00, 129.00, 16, 4.8, 196, "27% OFF", "heels", "#BE185D", "#BE185D,#18181B", "Pointed-toe evening heels with cushioned memory sole."),
        ("DF-11", "Heritage GG-Style Luxe Side Bag", "Dress & Fashion", "Female - Bags (Gucci/Chanel/Balenciaga)", "Female", 249.00, 320.00, 9, 5.0, 184, "LUXE PICK", "bag", "#78350F", "#92400E,#18181B", "Monogram canvas & gold hardware crossbody side bag."),
        ("DF-12", "Quilted Chain & Moto City Bags", "Dress & Fashion", "Female - Bags (Gucci/Chanel/Balenciaga)", "Female", 279.00, 359.00, 8, 4.9, 212, "LIMITED", "bag", "#18181B", "#18181B,#BE185D", "Chanel-inspired quilted flap & Balenciaga-style moto edit."),

        # --- PAGE 5: PLANTS & FLOWERS (IMAGES 7, 8, 10, 11, 12 + FLOWERS) ---
        ("PF-01", "Monstera Deliciosa (Swiss Cheese)", "Plants & Flowers", "Tropical Plants", "Plants", 42.00, 58.00, 22, 4.9, 430, "BESTSELLER", "monstera", "#15803D", "#15803D,#D6D3D1", "Lush fenestrated leaves in ceramic pot — Tropical Corner favorite."),
        ("PF-02", "Areca Palm (Dypsis lutescens)", "Plants & Flowers", "Tropical Plants", "Plants", 48.00, 65.00, 18, 4.8, 285, "AIR PURIFIER", "palm", "#16A34A", "#16A34A,#E7E5E4", "Feathery golden-cane palm ideal for bright living corners."),
        ("PF-03", "Peace Lily (Spathiphyllum)", "Plants & Flowers", "Tropical Plants", "Plants", 29.00, 39.00, 30, 4.9, 360, "26% OFF", "peace_lily", "#166534", "#FFFFFF,#292524", "Elegant white spathe blooms; thrives in low-to-medium light."),
        ("PF-04", "Bird of Paradise (Strelitzia)", "Plants & Flowers", "Tropical Plants", "Plants", 68.00, 92.00, 12, 5.0, 245, "ARCHITECTURAL", "bird_paradise", "#EA580C", "#15803D,#F97316", "Iconic upright banana-like foliage with vivid orange crane blooms."),
        ("PF-05", "Bird's Nest Fern & Spider Plant Duo", "Plants & Flowers", "Tropical Plants", "Plants", 34.00, 46.00, 25, 4.8, 190, "PET SAFE", "fern", "#65A30D", "#65A30D,#B45309", "Ripple-edged emerald fern paired with variegated Spider Plant."),
        ("PF-06", "Aglaonema & Calathea Ornata Set", "Plants & Flowers", "Tropical Plants", "Plants", 39.00, 52.00, 20, 4.9, 218, "25% OFF", "monstera", "#166534", "#166534,#EC4899", "Silver-patterned Chinese Evergreen & pinstripe Calathea."),
        ("PF-07", "Alocasia Elephant Ear & Xanadu", "Plants & Flowers", "Tropical Plants", "Plants", 54.00, 74.00, 14, 4.9, 172, "GARDEN BED", "bird_paradise", "#15803D", "#15803D,#57534E", "Dramatic sculptural heart leaves + lush Philodendron Xanadu."),
        ("PF-08", "Architectural Planter & Olive Set", "Plants & Flowers", "Tropical Plants", "Plants", 295.00, 380.00, 5, 5.0, 94, "ONLY 5 LEFT", "palm", "#166534", "#CBD5E1,#166534", "Concrete bench planter with Strelitzia, Olive tree & globe lights."),
        ("PF-09", "Crimson Velvet Garden Rose Bouquet", "Plants & Flowers", "Fresh Flowers", "Flowers", 38.00, 50.00, 28, 4.9, 315, "SAME DAY", "rose", "#E11D48", "#E11D48,#9F1239", "24 long-stem velvet crimson roses in crystal glass vase."),
        ("PF-10", "White Phalaenopsis Orchid Pot", "Plants & Flowers", "Fresh Flowers", "Flowers", 46.00, 62.00, 16, 4.9, 230, "26% OFF", "orchid", "#EC4899", "#FFFFFF,#EC4899", "Cascading dual-spike snow white orchid in stoneware bowl."),
        ("PF-11", "Dutch Pastel Tulip Arrangement", "Plants & Flowers", "Fresh Flowers", "Flowers", 32.00, 44.00, 24, 4.8, 184, "FRESH CUT", "tulip", "#F472B6", "#FB7185,#F472B6", "Hand-tied blush pink & coral Dutch tulips."),
        ("PF-12", "Sunburst Sunflower & Lotus Bundle", "Plants & Flowers", "Fresh Flowers", "Flowers", 28.00, 38.00, 32, 4.9, 210, "BRIGHT PICK", "sunflower", "#EAB308", "#FACC15,#78350F", "Cheerful golden sunflowers mixed with sacred pink lotus stems."),
    ]


def init_db():
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS products (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            sku TEXT UNIQUE NOT NULL,
            name TEXT NOT NULL,
            department TEXT NOT NULL,
            category TEXT NOT NULL,
            sub_group TEXT NOT NULL,
            price REAL NOT NULL,
            old_price REAL NOT NULL,
            stock INTEGER NOT NULL,
            initial_stock INTEGER NOT NULL,
            rating REAL NOT NULL,
            reviews INTEGER NOT NULL,
            badge TEXT NOT NULL,
            art_key TEXT NOT NULL,
            accent TEXT NOT NULL,
            color_dots TEXT NOT NULL,
            description TEXT NOT NULL
        )
    """)
    cur.execute("""
        CREATE TABLE IF NOT EXISTS orders (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            invoice_no TEXT UNIQUE NOT NULL,
            customer_name TEXT NOT NULL,
            customer_email TEXT NOT NULL,
            shipping_address TEXT NOT NULL,
            subtotal REAL NOT NULL,
            discount REAL NOT NULL,
            shipping_fee REAL NOT NULL,
            total_amount REAL NOT NULL,
            items_json TEXT NOT NULL,
            status TEXT NOT NULL,
            created_at TEXT NOT NULL
        )
    """)
    cur.execute("SELECT COUNT(*) FROM products")
    if cur.fetchone()[0] == 0:
        for row in seed_catalog():
            sku, name, dept, cat, sub_g, price, old_p, stock, rat, rev, badge, art, acc, dots, desc = row
            cur.execute("""
                INSERT INTO products (
                    sku, name, department, category, sub_group, price, old_price,
                    stock, initial_stock, rating, reviews, badge, art_key, accent, color_dots, description
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (sku, name, dept, cat, sub_g, price, old_p, stock, stock, rat, rev, badge, art, acc, dots, desc))
    conn.commit()
    conn.close()


def fetch_products(department: str = None) -> pd.DataFrame:
    conn = get_conn()
    if department and department != "All":
        df = pd.read_sql_query("SELECT * FROM products WHERE department = ? ORDER BY id ASC", conn, params=(department,))
    else:
        df = pd.read_sql_query("SELECT * FROM products ORDER BY id ASC", conn)
    conn.close()
    return df


def fetch_orders() -> pd.DataFrame:
    conn = get_conn()
    df = pd.read_sql_query("SELECT * FROM orders ORDER BY id DESC", conn)
    conn.close()
    return df


def update_product_inventory(prod_id: int, new_stock: int, new_price: float, new_old_price: float):
    conn = get_conn()
    conn.execute(
        "UPDATE products SET stock = ?, price = ?, old_price = ? WHERE id = ?",
        (max(0, int(new_stock)), float(new_price), float(new_old_price), int(prod_id)),
    )
    conn.commit()
    conn.close()


def place_order(cart: dict, customer_name: str, customer_email: str, shipping_address: str):
    if not cart:
        return False, "Your cart is empty.", None
    conn = get_conn()
    cur = conn.cursor()
    try:
        line_items = []
        subtotal = 0.0
        savings = 0.0
        for pid_str, qty in cart.items():
            pid = int(pid_str)
            cur.execute("SELECT * FROM products WHERE id = ?", (pid,))
            prod = cur.fetchone()
            if not prod:
                conn.rollback()
                return False, f"Product ID {pid} not found.", None
            if prod["stock"] < qty:
                conn.rollback()
                return False, f"Insufficient stock for {prod['name']} (Available: {prod['stock']}).", None
            line_total = prod["price"] * qty
            line_old = prod["old_price"] * qty
            subtotal += line_total
            savings += max(0.0, line_old - line_total)
            line_items.append({
                "id": prod["id"],
                "sku": prod["sku"],
                "name": prod["name"],
                "department": prod["department"],
                "qty": qty,
                "unit_price": prod["price"],
                "line_total": round(line_total, 2),
            })

        # Deduct stock
        for item in line_items:
            cur.execute("UPDATE products SET stock = stock - ? WHERE id = ?", (item["qty"], item["id"]))

        shipping_fee = 0.0 if subtotal >= 50.0 else 7.50
        total_amount = round(subtotal + shipping_fee, 2)
        invoice_no = f"INV-{datetime.datetime.now().strftime('%Y%m%d')}-{random.randint(1000, 9999)}"
        created_at = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        cur.execute("""
            INSERT INTO orders (
                invoice_no, customer_name, customer_email, shipping_address,
                subtotal, discount, shipping_fee, total_amount, items_json, status, created_at
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            invoice_no,
            customer_name.strip() or "Walk-In Guest",
            customer_email.strip() or "guest@auraco.store",
            shipping_address.strip() or "Express Pickup / Online Delivery",
            round(subtotal, 2),
            round(savings, 2),
            shipping_fee,
            total_amount,
            json.dumps(line_items),
            "PAID",
            created_at,
        ))
        conn.commit()
        return True, f"Order {invoice_no} confirmed! Stock updated.", invoice_no
    except Exception as exc:
        conn.rollback()
        return False, f"Checkout error: {exc}", None
    finally:
        conn.close()


init_db()


# ==============================================================================
# 4. SESSION STATE INITIALIZATION
# ==============================================================================
if "face" not in st.session_state:
    st.session_state.face = "Face 1: Storefront"
if "active_page" not in st.session_state:
    st.session_state.active_page = "Home"
if "cart" not in st.session_state:
    st.session_state.cart = {}  # {str(product_id): qty}
if "last_invoice" not in st.session_state:
    st.session_state.last_invoice = None
if "search_query" not in st.session_state:
    st.session_state.search_query = ""


def add_to_cart(prod_id: int, prod_name: str, max_stock: int):
    key = str(prod_id)
    current = st.session_state.cart.get(key, 0)
    if current + 1 > max_stock:
        st.toast(f"⚠️ Only {max_stock} units of {prod_name} in stock!", icon="⚠️")
    else:
        st.session_state.cart[key] = current + 1
        st.toast(f"Added **{prod_name}** to your cart!", icon="🛒")


def navigate_to(page_key: str):
    st.session_state.face = "Face 1: Storefront"
    st.session_state.active_page = page_key


# ==============================================================================
# 5. GLOBAL 3D POP-UP CSS & DYNAMIC DEPARTMENT STYLING
# ==============================================================================
def inject_theme_css(palette_key: str):
    pal = THEME_PALETTES.get(palette_key, THEME_PALETTES["Home"])
    st.markdown(f"""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&family=Playfair+Display:wght@600;700&display=swap');

    .stApp {{
        background-color: {pal['bg']};
        color: {pal['text']};
        font-family: 'Plus Jakarta Sans', sans-serif;
    }}

    /* Top Pill Nav (Image 5 Darion Style) */
    .aura-topnav {{
        background: rgba(255,255,255,0.92);
        backdrop-filter: blur(12px);
        border: 1px solid rgba(0,0,0,0.06);
        border-radius: 999px;
        padding: 10px 24px;
        display: flex;
        justify-content: space-between;
        align-items: center;
        box-shadow: 0 8px 24px rgba(15,23,42,0.06);
        margin-bottom: 18px;
    }}
    .aura-brand {{
        font-weight: 800;
        font-size: 1.25rem;
        letter-spacing: 0.08em;
        color: {pal['accent']};
    }}
    .aura-nav-pills {{
        display: flex;
        gap: 14px;
        font-size: 0.85rem;
        font-weight: 600;
        color: #4B5563;
        flex-wrap: wrap;
    }}
    .aura-cart-pill {{
        background: {pal['accent']};
        color: #FFFFFF;
        padding: 6px 14px;
        border-radius: 999px;
        font-size: 0.82rem;
        font-weight: 700;
    }}

    /* Giant Typographic Hero (Image 2 & 4 & 5 Fusion) */
    .hero-stage {{
        position: relative;
        background: linear-gradient(135deg, #F5EFE6 0%, #EDE4D8 55%, #E4D7C7 100%);
        border-radius: 26px;
        padding: 44px 36px 28px 36px;
        overflow: hidden;
        box-shadow: 0 22px 48px -15px rgba(24,24,27,0.14);
        margin-bottom: 0;
    }}
    .hero-giant-bg {{
        position: absolute;
        top: 52%;
        left: 50%;
        transform: translate(-50%, -50%);
        font-size: clamp(3.4rem, 9vw, 8.2rem);
        font-weight: 800;
        letter-spacing: -0.04em;
        color: rgba(255,255,255,0.82);
        white-space: nowrap;
        pointer-events: none;
        user-select: none;
        z-index: 1;
    }}
    .hero-content {{
        position: relative;
        z-index: 2;
        display: grid;
        grid-template-columns: 1.15fr 0.85fr;
        align-items: center;
        gap: 24px;
    }}
    @media (max-width: 850px) {{
        .hero-content {{ grid-template-columns: 1fr; }}
    }}
    .hero-badge {{
        display: inline-block;
        background: #DC2626;
        color: #FFF;
        font-size: 0.72rem;
        font-weight: 700;
        padding: 5px 12px;
        border-radius: 999px;
        letter-spacing: 0.05em;
        margin-bottom: 12px;
    }}
    .hero-title {{
        font-family: 'Playfair Display', serif;
        font-size: clamp(2rem, 4vw, 3.2rem);
        line-height: 1.1;
        color: #18181B;
        margin-bottom: 12px;
    }}
    .hero-sub {{
        color: #44403C;
        font-size: 0.96rem;
        max-width: 460px;
        margin-bottom: 18px;
    }}
    .hero-float-card {{
        background: rgba(255,255,255,0.92);
        backdrop-filter: blur(8px);
        border-radius: 22px;
        padding: 18px;
        text-align: center;
        box-shadow: 0 26px 50px -12px rgba(0,0,0,0.22);
        transform: perspective(1000px) rotateY(-6deg) rotateX(2deg);
        transition: transform 0.45s cubic-bezier(0.22, 1, 0.36, 1);
    }}
    .hero-float-card:hover {{
        transform: perspective(1000px) rotateY(0deg) rotateX(0deg) translateY(-8px) scale(1.03);
    }}
    .price-bubble {{
        display: inline-block;
        background: #18181B;
        color: #FFF;
        font-weight: 800;
        font-size: 0.9rem;
        padding: 6px 14px;
        border-radius: 999px;
        margin-top: 8px;
    }}

    /* Dark Trust Strip (Image 5) */
    .trust-strip {{
        background: #111111;
        color: #F4F4F5;
        border-radius: 0 0 22px 22px;
        padding: 14px 24px;
        display: grid;
        grid-template-columns: repeat(4, 1fr);
        gap: 12px;
        text-align: center;
        font-size: 0.82rem;
        font-weight: 600;
        margin-top: -10px;
        margin-bottom: 24px;
        position: relative;
        z-index: 3;
    }}
    @media (max-width: 700px) {{
        .trust-strip {{ grid-template-columns: repeat(2, 1fr); }}
    }}

    /* 3D Pop-Up Product Cards (Image 1, 2, 3 Redesign) */
    .prod-card-3d {{
        background: {pal['card_bg']};
        border-radius: 20px;
        padding: 14px;
        border: 1px solid rgba(15, 23, 42, 0.06);
        box-shadow: 0 8px 20px -6px rgba(15, 23, 42, 0.08);
        transform-style: preserve-3d;
        transition: transform 0.4s cubic-bezier(0.22, 1, 0.36, 1), box-shadow 0.4s ease;
        margin-bottom: 8px;
        position: relative;
    }}
    .prod-card-3d:hover {{
        transform: perspective(900px) translateY(-10px) rotateX(3deg) scale(1.02);
        box-shadow: 0 28px 50px -12px rgba(15, 23, 42, 0.22), 0 0 0 1.5px {pal['accent']}33;
    }}
    .prod-img-wrap {{
        border-radius: 14px;
        overflow: hidden;
        position: relative;
        background: #F8FAFC;
        transition: transform 0.4s ease;
    }}
    .prod-card-3d:hover .prod-img-wrap {{
        transform: scale(1.04) translateZ(16px);
    }}
    .prod-img-wrap img {{
        width: 100%;
        height: 165px;
        object-fit: cover;
        display: block;
    }}
    .card-badge {{
        position: absolute;
        top: 10px;
        left: 10px;
        background: {pal['accent']};
        color: #FFFFFF;
        font-size: 0.68rem;
        font-weight: 800;
        padding: 4px 10px;
        border-radius: 999px;
        letter-spacing: 0.04em;
        box-shadow: 0 4px 10px rgba(0,0,0,0.18);
    }}
    .card-cat-pill {{
        position: absolute;
        top: 10px;
        right: 10px;
        background: rgba(255,255,255,0.92);
        color: #18181B;
        font-size: 0.66rem;
        font-weight: 700;
        padding: 3px 9px;
        border-radius: 999px;
    }}
    .card-meta-row {{
        display: flex;
        justify-content: space-between;
        align-items: center;
        margin-top: 10px;
        font-size: 0.76rem;
    }}
    .card-stars {{
        color: #F59E0B;
        font-weight: 700;
    }}
    .stock-pill-ok {{
        background: #DCFCE7;
        color: #166534;
        padding: 2px 8px;
        border-radius: 999px;
        font-weight: 700;
        font-size: 0.68rem;
    }}
    .stock-pill-low {{
        background: #FEE2E2;
        color: #B91C1C;
        padding: 2px 8px;
        border-radius: 999px;
        font-weight: 800;
        font-size: 0.68rem;
    }}
    .card-title {{
        font-weight: 700;
        font-size: 0.94rem;
        color: {pal['text']};
        margin: 6px 0 3px 0;
        white-space: nowrap;
        overflow: hidden;
        text-overflow: ellipsis;
    }}
    .card-desc {{
        font-size: 0.74rem;
        color: #64748B;
        height: 32px;
        overflow: hidden;
        line-height: 1.35;
    }}
    .swatch-row {{
        display: flex;
        gap: 5px;
        margin-top: 7px;
    }}
    .swatch-dot {{
        width: 10px;
        height: 10px;
        border-radius: 50%;
        border: 1px solid rgba(0,0,0,0.2);
    }}

    /* Department Banner (Image 3 Style) */
    .dept-banner {{
        background: {pal['banner_grad']};
        color: #FFFFFF;
        border-radius: 22px;
        padding: 26px 32px;
        margin-bottom: 20px;
        display: flex;
        justify-content: space-between;
        align-items: center;
        box-shadow: 0 18px 36px -14px rgba(15,23,42,0.3);
    }}

    /* Silvana Value Cards (Image 2) */
    .silvana-card {{
        background: linear-gradient(160deg, #D6CFC7 0%, #B8AEA3 100%);
        color: #FFFFFF;
        border-radius: 22px;
        padding: 22px;
        min-height: 155px;
        box-shadow: 0 12px 28px rgba(0,0,0,0.08);
        transition: transform 0.35s ease;
    }}
    .silvana-card:hover {{
        transform: translateY(-6px);
    }}

    /* Bottom Checkout Bar */
    .bottom-dock-header {{
        background: #111827;
        color: #F9FAFB;
        border-radius: 18px;
        padding: 16px 24px;
        margin-top: 28px;
        margin-bottom: 12px;
        display: flex;
        justify-content: space-between;
        align-items: center;
        box-shadow: 0 16px 36px -10px rgba(17,24,39,0.35);
    }}
    </style>
    """, unsafe_allow_html=True)


# ==============================================================================
# 6. REUSABLE UI COMPONENTS
# ==============================================================================
def render_top_navbar():
    total_qty = sum(st.session_state.cart.values())
    st.markdown(f"""
    <div class="aura-topnav">
        <div class="aura-brand">AURA &amp; CO.</div>
        <div class="aura-nav-pills">
            <span>Electronics</span> •
            <span>Groceries</span> •
            <span>Home Decor</span> •
            <span>Dress &amp; Fashion</span> •
            <span>Plants &amp; Flowers</span>
        </div>
        <div class="aura-cart-pill">🛒 Cart ({total_qty})</div>
    </div>
    """, unsafe_allow_html=True)


def render_product_card_column(row, key_prefix: str):
    """Renders Image 1 & 2 style 3D pop-up card with Pricing on the LEFT and Add to Cart on the RIGHT below the card."""
    img_uri = get_product_image_uri(row["art_key"], row["accent"])
    stock = int(row["stock"])
    in_cart = st.session_state.cart.get(str(row["id"]), 0)
    avail = max(0, stock - in_cart)

    if stock == 0:
        stock_html = '<span class="stock-pill-low">OUT OF STOCK</span>'
    elif stock <= 6:
        stock_html = f'<span class="stock-pill-low">Only {stock} left!</span>'
    else:
        stock_html = f'<span class="stock-pill-ok">{stock} in stock</span>'

    dots_html = "".join(
        f'<span class="swatch-dot" style="background:{html.escape(c.strip())};"></span>'
        for c in str(row["color_dots"]).split(",") if c.strip()
    )

    st.markdown(f"""
    <div class="prod-card-3d">
        <div class="prod-img-wrap">
            <img src="{img_uri}" alt="{html.escape(row['name'])}" />
            <span class="card-badge">{html.escape(row['badge'])}</span>
            <span class="card-cat-pill">{html.escape(row['category'])}</span>
        </div>
        <div class="card-meta-row">
            <span class="card-stars">★ {row['rating']:.1f} <span style="color:#64748B;font-weight:500;">({row['reviews']})</span></span>
            {stock_html}
        </div>
        <div class="card-title" title="{html.escape(row['name'])}">{html.escape(row['name'])}</div>
        <div class="card-desc">{html.escape(row['description'])}</div>
        <div class="swatch-row">{dots_html}</div>
    </div>
    """, unsafe_allow_html=True)

    # Below the product column: Pricing on the LEFT, Add to Cart on the RIGHT
    c_price, c_btn = st.columns([1.15, 1])
    with c_price:
        old_p = float(row["old_price"])
        cur_p = float(row["price"])
        strike = f"<span style='text-decoration:line-through;color:#94A3B8;font-size:0.78rem;margin-left:4px;'>${old_p:,.2f}</span>" if old_p > cur_p else ""
        st.markdown(
            f"<div style='padding-top:4px;'><span style='font-weight:800;font-size:1.08rem;'>${cur_p:,.2f}</span>{strike}</div>",
            unsafe_allow_html=True,
        )
    with c_btn:
        btn_label = "Sold Out" if avail <= 0 else (f"🛒 Add ({in_cart})" if in_cart > 0 else "🛒 Add")
        if st.button(
            btn_label,
            key=f"{key_prefix}_add_{row['id']}",
            disabled=(avail <= 0),
            use_container_width=True,
            type="primary" if avail > 0 else "secondary",
        ):
            add_to_cart(int(row["id"]), row["name"], stock)
            st.rerun()


def render_marketing_countdown_bar():
    """Live ticking urgency countdown (Image 1 Music Experience Banner / Flash Drop Marketing Trick)."""
    components.html("""
    <div style="
        font-family: 'Plus Jakarta Sans', system-ui, sans-serif;
        background: linear-gradient(120deg, #0F172A 0%, #1E293B 55%, #312E81 100%);
        color: #FFFFFF;
        border-radius: 18px;
        padding: 16px 24px;
        display: flex;
        justify-content: space-between;
        align-items: center;
        flex-wrap: wrap;
        gap: 12px;
        box-shadow: 0 12px 26px rgba(15,23,42,0.18);
    ">
      <div>
        <div style="font-size:11px;font-weight:700;color:#FBBF24;letter-spacing:1px;text-transform:uppercase;">
          🔥 Limited-Time Flash Offer • Social Proof: <span id="viewers">47</span> shoppers viewing now
        </div>
        <div style="font-size:20px;font-weight:800;margin-top:3px;">
          Enhance Your Lifestyle — Up to 45% Off + Free Shipping Over $50
        </div>
      </div>
      <div style="display:flex;gap:10px;align-items:center;">
        <div style="background:rgba(255,255,255,0.14);border-radius:12px;padding:8px 13px;text-align:center;min-width:52px;">
          <div id="d" style="font-size:18px;font-weight:800;">15</div><div style="font-size:10px;opacity:0.8;">DAYS</div>
        </div>
        <div style="background:rgba(255,255,255,0.14);border-radius:12px;padding:8px 13px;text-align:center;min-width:52px;">
          <div id="h" style="font-size:18px;font-weight:800;">10</div><div style="font-size:10px;opacity:0.8;">HRS</div>
        </div>
        <div style="background:rgba(255,255,255,0.14);border-radius:12px;padding:8px 13px;text-align:center;min-width:52px;">
          <div id="m" style="font-size:18px;font-weight:800;">56</div><div style="font-size:10px;opacity:0.8;">MIN</div>
        </div>
        <div style="background:#EF4444;border-radius:12px;padding:8px 13px;text-align:center;min-width:52px;">
          <div id="s" style="font-size:18px;font-weight:800;">54</div><div style="font-size:10px;opacity:0.9;">SEC</div>
        </div>
      </div>
    </div>
    <script>
      let totalSec = (15*86400) + (10*3600) + (56*60) + 54;
      setInterval(() => {
        if (totalSec > 0) totalSec--;
        const d = Math.floor(totalSec / 86400);
        const h = Math.floor((totalSec % 86400) / 3600);
        const m = Math.floor((totalSec % 3600) / 60);
        const s = totalSec % 60;
        document.getElementById('d').textContent = String(d).padStart(2,'0');
        document.getElementById('h').textContent = String(h).padStart(2,'0');
        document.getElementById('m').textContent = String(m).padStart(2,'0');
        document.getElementById('s').textContent = String(s).padStart(2,'0');
      }, 1000);
    </script>
    """, height=96)


def render_slidable_carousel(df_items: pd.DataFrame):
    """Slidable Horizontal Showcase matching Image 4 (Recommendations) & Image 5/9 (Circled Cards)."""
    cards_html = ""
    for _, row in df_items.iterrows():
        uri = get_product_image_uri(row["art_key"], row["accent"])
        cards_html += f"""
        <div class="slide-card">
          <div class="slide-img">
            <img src="{uri}" alt="{html.escape(row['name'])}"/>
            <span class="slide-pill">{html.escape(row['department'])}</span>
          </div>
          <div class="slide-overlay">
            <div class="slide-title">{html.escape(row['name'])}</div>
            <div class="slide-meta">★ {row['rating']:.1f} • <b>${row['price']:,.2f}</b> <span style="opacity:0.7;text-decoration:line-through;font-size:11px;">${row['old_price']:,.2f}</span></div>
          </div>
        </div>
        """

    components.html(f"""
    <style>
      .carousel-shell {{
        font-family: 'Plus Jakarta Sans', system-ui, sans-serif;
        position: relative;
      }}
      .carousel-head {{
        display: flex;
        justify-content: space-between;
        align-items: center;
        margin-bottom: 10px;
      }}
      .carousel-track {{
        display: flex;
        gap: 16px;
        overflow-x: auto;
        scroll-behavior: smooth;
        scroll-snap-type: x mandatory;
        padding: 8px 4px 14px 4px;
      }}
      .carousel-track::-webkit-scrollbar {{ height: 6px; }}
      .carousel-track::-webkit-scrollbar-thumb {{ background: #CBD5E1; border-radius: 999px; }}
      .slide-card {{
        flex: 0 0 235px;
        scroll-snap-align: start;
        background: #FFFFFF;
        border-radius: 20px;
        overflow: hidden;
        box-shadow: 0 10px 24px rgba(15,23,42,0.09);
        border: 1px solid rgba(0,0,0,0.06);
        transition: transform 0.35s cubic-bezier(0.22,1,0.36,1), box-shadow 0.35s ease;
      }}
      .slide-card:hover {{
        transform: translateY(-8px) scale(1.03);
        box-shadow: 0 20px 36px rgba(15,23,42,0.18);
      }}
      .slide-img {{
        position: relative;
        height: 165px;
      }}
      .slide-img img {{
        width: 100%;
        height: 100%;
        object-fit: cover;
      }}
      .slide-pill {{
        position: absolute;
        top: 10px;
        left: 10px;
        background: rgba(17,24,39,0.85);
        color: #FFF;
        font-size: 10px;
        font-weight: 700;
        padding: 4px 9px;
        border-radius: 999px;
      }}
      .slide-overlay {{
        padding: 12px 14px;
      }}
      .slide-title {{
        font-weight: 700;
        font-size: 13px;
        color: #111827;
        white-space: nowrap;
        overflow: hidden;
        text-overflow: ellipsis;
      }}
      .slide-meta {{
        margin-top: 4px;
        font-size: 12px;
        color: #475569;
      }}
      .nav-btn {{
        background: #111827;
        color: #FFF;
        border: none;
        width: 34px;
        height: 34px;
        border-radius: 50%;
        cursor: pointer;
        font-weight: 800;
        font-size: 15px;
      }}
      .nav-btn:hover {{ background: #334155; }}
    </style>
    <div class="carousel-shell">
      <div class="carousel-head">
        <div>
          <span style="font-size:18px;font-weight:800;color:#111827;">Explore Featured Departments</span>
          <span style="font-size:12px;color:#64748B;margin-left:8px;">Swipe or click arrows to slide</span>
        </div>
        <div style="display:flex;gap:8px;">
          <button class="nav-btn" onclick="document.getElementById('trk').scrollBy({{left:-260,behavior:'smooth'}})">←</button>
          <button class="nav-btn" onclick="document.getElementById('trk').scrollBy({{left:260,behavior:'smooth'}})">→</button>
        </div>
      </div>
      <div id="trk" class="carousel-track">
        {cards_html}
      </div>
    </div>
    """, height=292)


def render_bottom_checkout_bar(all_products_df: pd.DataFrame):
    """Long Bottom Column: Total Price on the LEFT, Buy Column on the RIGHT."""
    cart = st.session_state.cart
    prod_map = {int(r["id"]): r for _, r in all_products_df.iterrows()}

    subtotal = 0.0
    total_items = 0
    total_savings = 0.0
    valid_lines = []
    for pid_s, qty in list(cart.items()):
        pid = int(pid_s)
        if pid in prod_map and qty > 0:
            r = prod_map[pid]
            subtotal += float(r["price"]) * qty
            total_savings += max(0.0, float(r["old_price"]) - float(r["price"])) * qty
            total_items += qty
            valid_lines.append((pid, r, qty))

    shipping = 0.0 if (subtotal >= 50.0 or subtotal == 0.0) else 7.50
    grand_total = subtotal + shipping

    st.markdown("""
    <div class="bottom-dock-header">
        <div>
            <span style="font-size:1.1rem;font-weight:800;">🛍️ Express Checkout Bar</span>
            <span style="font-size:0.82rem;color:#9CA3AF;margin-left:10px;">Instant stock deduction &amp; billing generation on Face 2</span>
        </div>
        <span style="background:#10B981;color:#FFF;font-size:0.75rem;font-weight:700;padding:4px 12px;border-radius:999px;">
            SSL Secured Checkout
        </span>
    </div>
    """, unsafe_allow_html=True)

    with st.container(border=True):
        left_col, right_col = st.columns([1.35, 1.0])

        # LEFT SIDE: TOTAL PRICE & CART REVIEW
        with left_col:
            st.markdown(f"""
            <div style="display:flex;align-items:baseline;gap:16px;flex-wrap:wrap;">
                <div>
                    <div style="font-size:0.78rem;font-weight:700;color:#64748B;text-transform:uppercase;">Total Payable Price</div>
                    <div style="font-size:2.1rem;font-weight:800;color:#111827;line-height:1.1;">${grand_total:,.2f}</div>
                </div>
                <div style="font-size:0.84rem;color:#475569;">
                    <div><b>{total_items}</b> item(s) • Subtotal: <b>${subtotal:,.2f}</b></div>
                    <div>Shipping: <b>{"FREE 🎉" if shipping == 0 else f"${shipping:,.2f}"}</b> • You Save: <b style="color:#16A34A;">${total_savings:,.2f}</b></div>
                </div>
            </div>
            """, unsafe_allow_html=True)

            if valid_lines:
                with st.expander(f"📦 Review / Edit Cart Items ({total_items})", expanded=False):
                    for pid, r, qty in valid_lines:
                        ic1, ic2, ic3, ic4 = st.columns([2.5, 1, 1, 0.8])
                        ic1.markdown(f"**{r['name']}**  \n`${r['price']:,.2f}` × `{qty}` = **${r['price']*qty:,.2f}**")
                        if ic2.button("➖", key=f"dock_dec_{pid}"):
                            if qty <= 1:
                                st.session_state.cart.pop(str(pid), None)
                            else:
                                st.session_state.cart[str(pid)] = qty - 1
                            st.rerun()
                        if ic3.button("➕", key=f"dock_inc_{pid}"):
                            if qty < int(r["stock"]):
                                st.session_state.cart[str(pid)] = qty + 1
                            else:
                                st.toast(f"Max available stock ({int(r['stock'])}) reached!", icon="⚠️")
                            st.rerun()
                        if ic4.button("🗑️", key=f"dock_del_{pid}"):
                            st.session_state.cart.pop(str(pid), None)
                            st.rerun()
            else:
                st.caption("Add any item above to unlock instant checkout.")

        # RIGHT SIDE: BUY PRODUCT COLUMN
        with right_col:
            c_name = st.text_input("Customer Name", value="Alex Morgan", key="checkout_name")
            c_sub1, c_sub2 = st.columns(2)
            with c_sub1:
                c_email = st.text_input("Email", value="alex@example.com", key="checkout_email")
            with c_sub2:
                c_addr = st.text_input("Delivery City", value="New York, NY", key="checkout_addr")

            b_buy, b_clear = st.columns([2.2, 1])
            with b_buy:
                if st.button(
                    f"💳 BUY NOW — ${grand_total:,.2f}",
                    key="bottom_buy_now_btn",
                    type="primary",
                    disabled=(total_items == 0),
                    use_container_width=True,
                ):
                    ok, msg, inv_no = place_order(st.session_state.cart, c_name, c_email, c_addr)
                    if ok:
                        st.session_state.cart = {}
                        st.session_state.last_invoice = inv_no
                        st.success(f"🎉 {msg}")
                        st.balloons()
                        st.rerun()
                    else:
                        st.error(msg)
            with b_clear:
                if st.button("Clear Cart", key="bottom_clear_cart", disabled=(total_items == 0), use_container_width=True):
                    st.session_state.cart = {}
                    st.rerun()

    if st.session_state.last_invoice:
        st.info(
            f"✅ Latest Receipt **{st.session_state.last_invoice}** is live! Switch to **Face 2: Inventory & Billing Management** in the sidebar to inspect remaining stock & print the invoice."
        )


# ==============================================================================
# 7. FACE 1: STOREFRONT PAGES
# ==============================================================================
def render_home_page(all_df: pd.DataFrame, filtered_df: pd.DataFrame):
    # 1) HERO SECTION (Image 4 & 5 & 2 Fusion: Giant Background Name + Aesthetic Product)
    hero_item = all_df[all_df["sku"] == "HD-03"].iloc[0] if (all_df["sku"] == "HD-03").any() else all_df.iloc[0]
    hero_img = get_product_image_uri(hero_item["art_key"], hero_item["accent"])

    st.markdown(f"""
    <div class="hero-stage">
        <div class="hero-giant-bg">SILVANA &amp; DARION</div>
        <div class="hero-content">
            <div>
                <span class="hero-badge">🔥 HOT DEAL THIS WEEK • LIMITED STOCK</span>
                <div class="hero-title">The Art of Modern Living &amp; Curated Essentials</div>
                <div class="hero-sub">
                    Discover sculptural furniture, flagship electronics, luxury fashion, organic groceries,
                    and botanical indoor plants—all engineered with 3D studio precision.
                </div>
                <div style="display:flex;align-items:center;gap:14px;flex-wrap:wrap;">
                    <span style="background:#18181B;color:#FFF;padding:10px 20px;border-radius:999px;font-weight:700;font-size:0.9rem;">
                        ★★★★★ 4.9 / 5.0 (2,480+ Verified Buyers)
                    </span>
                    <span style="background:rgba(255,255,255,0.8);padding:8px 14px;border-radius:999px;font-weight:700;font-size:0.82rem;color:#18181B;">
                        ✨ Free Express Delivery Over $50
                    </span>
                </div>
            </div>
            <div class="hero-float-card">
                <img src="{hero_img}" style="width:100%;max-height:200px;object-fit:contain;border-radius:14px;" />
                <div style="font-weight:800;font-size:1.05rem;color:#18181B;margin-top:8px;">{html.escape(hero_item['name'])}</div>
                <div style="font-size:0.78rem;color:#64748B;">Sculptural Bouclé &amp; Saddle Leather</div>
                <div class="price-bubble">From ${hero_item['price']:,.2f} <span style="text-decoration:line-through;opacity:0.65;font-size:0.76rem;">${hero_item['old_price']:,.2f}</span></div>
            </div>
        </div>
    </div>
    <div class="trust-strip">
        <div>🚚 Free Shipping Over $50</div>
        <div>🛡️ 100% Quality Assurance</div>
        <div>🔄 Easy 14-Day Returns</div>
        <div>💬 Live 24/7 Support</div>
    </div>
    """, unsafe_allow_html=True)

    # Quick Hero CTA + Search Overlap (Image 4 style "Give All You Need")
    sc1, sc2, sc3 = st.columns([1.2, 2.2, 1])
    with sc1:
        if st.button("🪑 Add Hero Chair to Cart", key="hero_quick_add", type="primary", use_container_width=True):
            add_to_cart(int(hero_item["id"]), hero_item["name"], int(hero_item["stock"]))
            st.rerun()
    with sc2:
        q = st.text_input("Give All You Need", value=st.session_state.search_query, placeholder="🔍 Search TVs, Gucci bags, Monstera, avocados, sofas...", label_visibility="collapsed")
        if q != st.session_state.search_query:
            st.session_state.search_query = q
            st.rerun()
    with sc3:
        if st.button("⚡ Explore Flash Deals", key="hero_goto_elec", use_container_width=True):
            navigate_to("Page 1: Electronics")
            st.rerun()

    # 2) URGENCY & DIGITAL MARKETING COUNTDOWN (Image 1)
    render_marketing_countdown_bar()

    # 3) SLIDABLE HORIZONTAL SHOWCASE (Image 4, 5 & 9 Circled Carousel)
    featured_picks = all_df.groupby("department", group_keys=False).head(2)
    render_slidable_carousel(featured_picks)

    # 4) BROWSE BY DEPARTMENT REDIRECT CARDS (Image 1 Category Strip + Redirects)
    st.markdown("### 🧭 Browse by Department")
    dept_cols = st.columns(5)
    dept_meta = [
        ("Page 1: Electronics", "⚡ Electronics", "TV, GPU, Audio", "#DBEAFE"),
        ("Page 2: Groceries", "🥑 Groceries", "Fruits, Veg, Food", "#DCFCE7"),
        ("Page 3: Home Decoration", "🛋️ Home Decor", "Sofa, Lights, Tile", "#EFE8DF"),
        ("Page 4: Dress & Fashion", "👗 Dress & Bags", "Gen-Z, Heels, Luxe", "#FCE7F3"),
        ("Page 5: Plants & Flowers", "🌿 Plants & Blooms", "Monstera, Roses", "#DCF3E2"),
    ]
    for col, (p_key, title, sub, bg_hex) in zip(dept_cols, dept_meta):
        with col:
            dept_name = dict((d[0], d[2]) for d in DEPARTMENTS)[p_key]
            cnt = len(all_df[all_df["department"] == dept_name])
            st.markdown(
                f"<div style='background:{bg_hex};border-radius:16px;padding:12px;text-align:center;margin-bottom:6px;'>"
                f"<div style='font-weight:800;font-size:0.95rem;'>{title}</div>"
                f"<div style='font-size:0.74rem;color:#475569;'>{sub} • {cnt} items</div></div>",
                unsafe_allow_html=True,
            )
            if st.button("Open Page →", key=f"home_redirect_{p_key}", use_container_width=True):
                navigate_to(p_key)
                st.rerun()

    # 5) SILVANA EDITORIAL VALUE CARDS (Image 2)
    st.markdown("### ✨ Why Shop With Aura & Co.")
    v1, v2, v3 = st.columns(3)
    with v1:
        st.markdown("""<div class="silvana-card"><div style="font-size:0.75rem;opacity:0.85;">/01 • CURATED QUALITY</div>
        <div style="font-size:1.35rem;font-weight:800;margin:8px 0;">Simple. Modern. Stylish.</div>
        <div style="font-size:0.82rem;opacity:0.92;">Hand-picked across 5 lifestyle departments with verified authenticity.</div></div>""", unsafe_allow_html=True)
    with v2:
        st.markdown("""<div class="silvana-card"><div style="font-size:0.75rem;opacity:0.85;">/02 • SMART BUNDLING</div>
        <div style="font-size:1.35rem;font-weight:800;margin:8px 0;">Creativity &amp; Value.</div>
        <div style="font-size:0.82rem;opacity:0.92;">Save up to 45% with instant markdown pricing &amp; zero shipping over $50.</div></div>""", unsafe_allow_html=True)
    with v3:
        st.markdown("""<div class="silvana-card"><div style="font-size:0.75rem;opacity:0.85;">/03 • REAL-TIME STOCK</div>
        <div style="font-size:1.35rem;font-weight:800;margin:8px 0;">Live Inventory Sync.</div>
        <div style="font-size:0.82rem;opacity:0.92;">Every purchase immediately updates warehouse stock &amp; billing invoices.</div></div>""", unsafe_allow_html=True)

    # 6) MIXED RANDOM DEPARTMENT PRODUCTS (Image 1, 2, 3 Redesigned Grid)
    st.markdown("### 🔥 Trending Across All Departments")
    display_df = filtered_df.copy()
    if st.session_state.search_query.strip():
        pat = st.session_state.search_query.strip().lower()
        display_df = display_df[
            display_df["name"].str.lower().str.contains(pat)
            | display_df["category"].str.lower().str.contains(pat)
            | display_df["department"].str.lower().str.contains(pat)
        ]

    if display_df.empty:
        st.warning("No matching products found. Try clearing your search or price filters.")
        return

    # Show up to 12 curated mixed items from all departments on Home
    mixed_df = display_df.sample(frac=1, random_state=42).head(12) if len(display_df) > 12 else display_df
    cols_per_row = 4
    rows = [mixed_df.iloc[i : i + cols_per_row] for i in range(0, len(mixed_df), cols_per_row)]
    for r_idx, chunk in enumerate(rows):
        cols = st.columns(cols_per_row)
        for c_idx, (_, prod) in enumerate(chunk.iterrows()):
            with cols[c_idx]:
                render_product_card_column(prod, key_prefix=f"home_r{r_idx}_c{c_idx}")


def render_department_page(page_key: str, dept_name: str, all_df: pd.DataFrame, price_range: tuple, in_stock_only: bool, sort_by: str):
    dept_df = all_df[all_df["department"] == dept_name].copy()

    banner_copy = {
        "Page 1: Electronics": ("⚡ Page 1: Electronics & PC Studio", "4K OLED TVs, Flagship Phones, ANC Headphones, RTX GPUs, DDR5 RAM & NVMe Storage"),
        "Page 2: Groceries": ("🥑 Page 2: Fresh Groceries & Organic Pantry", "Farm-fresh fruits, crisp hydroponic vegetables, and artisanal food staples"),
        "Page 3: Home Decoration": ("🛋️ Page 3: Home Decoration & Architectural Living", "Designer lighting, modular sofas, sculptural chairs, dining sets, fans & Carrara floor tiles"),
        "Page 4: Dress & Fashion": ("👗 Page 4: Dress, Gen-Z Streetwear & Luxury Bags", "Curated Male & Female fashion, baggy jeans, specs, jewelry, heels & designer-inspired bags"),
        "Page 5: Plants & Flowers": ("🌿 Page 5: Botanical Plants & Fresh Flowers", "Monstera, Areca Palm, Peace Lily, Bird of Paradise, Ferns & luxury floral arrangements"),
    }
    b_title, b_sub = banner_copy.get(page_key, (page_key, ""))

    st.markdown(f"""
    <div class="dept-banner">
        <div>
            <div style="font-size:0.78rem;text-transform:uppercase;letter-spacing:1.5px;opacity:0.85;">AURA &amp; CO. DEPARTMENT</div>
            <div style="font-size:1.85rem;font-weight:800;margin:4px 0;">{b_title}</div>
            <div style="font-size:0.9rem;opacity:0.9;">{b_sub}</div>
        </div>
        <div style="text-align:right;">
            <div style="font-size:1.6rem;font-weight:800;">{len(dept_df)}</div>
            <div style="font-size:0.76rem;opacity:0.85;">Curated Items</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # Department-specific Sub-Group Tabs (Male/Female on Page 4, Plants/Flowers on Page 5, etc.)
    sub_groups = ["All"] + sorted(dept_df["sub_group"].unique().tolist())
    categories = ["All"] + sorted(dept_df["category"].unique().tolist())

    f1, f2, f3 = st.columns([1.4, 1.4, 1.2])
    with f1:
        sel_sub = st.selectbox("Collection / Group", sub_groups, key=f"sub_{page_key}")
    with f2:
        sel_cat = st.selectbox("Product Category", categories, key=f"cat_{page_key}")
    with f3:
        local_search = st.text_input("Filter in Department", placeholder="Search item name...", key=f"srch_{page_key}")

    if sel_sub != "All":
        dept_df = dept_df[dept_df["sub_group"] == sel_sub]
    if sel_cat != "All":
        dept_df = dept_df[dept_df["category"] == sel_cat]
    if local_search.strip():
        dept_df = dept_df[dept_df["name"].str.lower().str.contains(local_search.strip().lower())]

    dept_df = dept_df[(dept_df["price"] >= price_range[0]) & (dept_df["price"] <= price_range[1])]
    if in_stock_only:
        dept_df = dept_df[dept_df["stock"] > 0]

    if sort_by == "Price: Low to High":
        dept_df = dept_df.sort_values("price", ascending=True)
    elif sort_by == "Price: High to Low":
        dept_df = dept_df.sort_values("price", ascending=False)
    elif sort_by == "Top Rated":
        dept_df = dept_df.sort_values("rating", ascending=False)

    # Special Sectioned Display for Page 5 (Separate Plants & Flowers clearly) or Page 4 (Male & Female)
    if dept_df.empty:
        st.warning("No items match your current filter settings in this department.")
        return

    if page_key == "Page 5: Plants & Flowers" and sel_sub == "All":
        for group_label, group_icon in [("Plants", "🪴 Aesthetic & Decorational Plants (From Tropical Corner & Garden Bed)"), ("Flowers", "💐 Fresh Cut Flowers & Luxury Bouquets")]:
            sub_df = dept_df[dept_df["sub_group"] == group_label]
            if not sub_df.empty:
                st.markdown(f"#### {group_icon}")
                rows = [sub_df.iloc[i : i + 3] for i in range(0, len(sub_df), 3)]
                for r_idx, chunk in enumerate(rows):
                    cols = st.columns(3)
                    for c_idx, (_, prod) in enumerate(chunk.iterrows()):
                        with cols[c_idx]:
                            render_product_card_column(prod, key_prefix=f"dept_{page_key}_{group_label}_r{r_idx}_c{c_idx}")
    elif page_key == "Page 4: Dress & Fashion" and sel_sub == "All":
        for group_label, group_icon in [("Male", "👔 Male Collection (Shirts, Pants, Oversized Tees, Baggy Jeans, Shoes)"), ("Female", "👜 Female Collection (Crop Tops, Baggy Jeans, Specs, Jewelry, Heels & Designer Bags)")]:
            sub_df = dept_df[dept_df["sub_group"] == group_label]
            if not sub_df.empty:
                st.markdown(f"#### {group_icon}")
                rows = [sub_df.iloc[i : i + 3] for i in range(0, len(sub_df), 3)]
                for r_idx, chunk in enumerate(rows):
                    cols = st.columns(3)
                    for c_idx, (_, prod) in enumerate(chunk.iterrows()):
                        with cols[c_idx]:
                            render_product_card_column(prod, key_prefix=f"dept_{page_key}_{group_label}_r{r_idx}_c{c_idx}")
    else:
        rows = [dept_df.iloc[i : i + 3] for i in range(0, len(dept_df), 3)]
        for r_idx, chunk in enumerate(rows):
            cols = st.columns(3)
            for c_idx, (_, prod) in enumerate(chunk.iterrows()):
                with cols[c_idx]:
                    render_product_card_column(prod, key_prefix=f"dept_{page_key}_r{r_idx}_c{c_idx}")


# ==============================================================================
# 8. FACE 2: INVENTORY & BILLING MANAGEMENT PAGE
# ==============================================================================
def render_face2_management():
    inject_theme_css("Face 2")

    st.markdown("""
    <div class="dept-banner">
        <div>
            <div style="font-size:0.78rem;text-transform:uppercase;letter-spacing:1.5px;opacity:0.85;">FACE 2 • BACK-OFFICE SUITE</div>
            <div style="font-size:1.9rem;font-weight:800;margin:4px 0;">📊 Inventory &amp; Billing Management</div>
            <div style="font-size:0.9rem;opacity:0.9;">Monitor remaining stock after Face 1 orders, restock SKUs, and generate customer invoices.</div>
        </div>
        <div style="text-align:right;">
            <span style="background:#10B981;color:#FFF;padding:6px 14px;border-radius:999px;font-weight:700;font-size:0.82rem;">LIVE SQLITE SYNC</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

    prod_df = fetch_products()
    orders_df = fetch_orders()

    total_revenue = float(orders_df["total_amount"].sum()) if not orders_df.empty else 0.0
    total_orders = len(orders_df)
    total_stock_units = int(prod_df["stock"].sum())
    total_sold_units = int((prod_df["initial_stock"] - prod_df["stock"]).clip(lower=0).sum())
    low_stock_count = int((prod_df["stock"] <= 6).sum())

    k1, k2, k3, k4, k5 = st.columns(5)
    k1.metric("💰 Total Revenue", f"${total_revenue:,.2f}")
    k2.metric("🧾 Total Orders", f"{total_orders}")
    k3.metric("📦 Remaining Stock", f"{total_stock_units:,} units")
    k4.metric("🛒 Units Sold", f"{total_sold_units:,} units")
    k5.metric("⚠️ Low Stock Alerts", f"{low_stock_count} SKUs", delta="-Needs Restock" if low_stock_count else "Healthy", delta_color="inverse")

    tab_stock, tab_billing, tab_analytics, tab_add = st.tabs([
        "📦 Remaining Stock & Set Stock",
        "🧾 Billing & Invoices",
        "📈 Revenue & Stock Analytics",
        "➕ Add New Product",
    ])

    # TAB 1: REMAINING STOCK & LIVE STOCK EDITOR
    with tab_stock:
        st.subheader("Live Remaining Stock After Orders")
        dept_filter = st.selectbox("Filter by Department", ["All"] + sorted(prod_df["department"].unique().tolist()), key="f2_dept_filter")
        view_df = prod_df if dept_filter == "All" else prod_df[prod_df["department"] == dept_filter]
        view_df = view_df.copy()
        view_df["sold_units"] = (view_df["initial_stock"] - view_df["stock"]).clip(lower=0)
        view_df["stock_status"] = view_df["stock"].apply(
            lambda s: "🔴 OUT OF STOCK" if s == 0 else ("🟡 LOW STOCK" if s <= 6 else "🟢 IN STOCK")
        )

        st.dataframe(
            view_df[["sku", "name", "department", "category", "price", "initial_stock", "sold_units", "stock", "stock_status"]].rename(
                columns={
                    "sku": "SKU",
                    "name": "Product Name",
                    "department": "Department",
                    "category": "Category",
                    "price": "Price ($)",
                    "initial_stock": "Opening Stock",
                    "sold_units": "Sold",
                    "stock": "Remaining Stock",
                    "stock_status": "Status",
                }
            ),
            use_container_width=True,
            hide_index=True,
        )

        st.markdown("#### 🛠️ Set Stock & Adjust Pricing")
        e1, e2, e3, e4, e5 = st.columns([2.2, 1, 1, 1, 1])
        prod_options = {f"{r['sku']} — {r['name']} (Rem: {r['stock']})": int(r["id"]) for _, r in prod_df.iterrows()}
        with e1:
            selected_label = st.selectbox("Select Product SKU", list(prod_options.keys()), key="f2_edit_sku")
            sel_id = prod_options[selected_label]
            sel_row = prod_df[prod_df["id"] == sel_id].iloc[0]
        with e2:
            new_stk = st.number_input("Set Stock Qty", min_value=0, max_value=5000, value=int(sel_row["stock"]), step=1, key="f2_new_stock")
        with e3:
            new_prc = st.number_input("Offer Price ($)", min_value=0.5, max_value=50000.0, value=float(sel_row["price"]), step=1.0, key="f2_new_price")
        with e4:
            new_old = st.number_input("MRP / Old ($)", min_value=0.5, max_value=50000.0, value=float(sel_row["old_price"]), step=1.0, key="f2_new_old")
        with e5:
            st.write("")
            st.write("")
            if st.button("💾 Save Changes", type="primary", use_container_width=True, key="f2_save_btn"):
                update_product_inventory(sel_id, new_stk, new_prc, new_old)
                st.success(f"Updated {sel_row['name']} → Stock: {new_stk}, Price: ${new_prc:,.2f}")
                st.rerun()

        qb1, qb2 = st.columns([1.2, 3])
        with qb1:
            if st.button("🔄 Restock All Low Items (+20)", use_container_width=True):
                conn = get_conn()
                conn.execute("UPDATE products SET stock = stock + 20 WHERE stock <= 6")
                conn.commit()
                conn.close()
                st.success("All low-stock items replenished by +20 units!")
                st.rerun()

    # TAB 2: BILLING & INVOICE MANAGEMENT
    with tab_billing:
        st.subheader("Customer Billing & Invoice Ledger")
        if orders_df.empty:
            st.info("No orders have been placed yet. Switch to **Face 1: Storefront** and complete an order via the bottom checkout bar!")
        else:
            st.dataframe(
                orders_df[["invoice_no", "created_at", "customer_name", "customer_email", "subtotal", "discount", "shipping_fee", "total_amount", "status"]].rename(
                    columns={
                        "invoice_no": "Invoice #",
                        "created_at": "Order Date",
                        "customer_name": "Customer",
                        "customer_email": "Email",
                        "subtotal": "Subtotal ($)",
                        "discount": "Saved ($)",
                        "shipping_fee": "Shipping ($)",
                        "total_amount": "Total Billed ($)",
                        "status": "Status",
                    }
                ),
                use_container_width=True,
                hide_index=True,
            )

            csv_buf = io.StringIO()
            orders_df.to_csv(csv_buf, index=False)
            st.download_button(
                "⬇️ Export All Billing Records (CSV)",
                data=csv_buf.getvalue(),
                file_name="aura_billing_ledger.csv",
                mime="text/csv",
            )

            st.markdown("#### 🖨️ Invoice Receipt Inspector")
            inv_sel = st.selectbox("Choose Invoice to Preview", orders_df["invoice_no"].tolist(), key="f2_inv_sel")
            inv_row = orders_df[orders_df["invoice_no"] == inv_sel].iloc[0]
            items = json.loads(inv_row["items_json"])

            rows_html = "".join(
                f"<tr><td style='padding:8px;border-bottom:1px solid #E2E8F0;'>{html.escape(it['sku'])}</td>"
                f"<td style='padding:8px;border-bottom:1px solid #E2E8F0;'><b>{html.escape(it['name'])}</b></td>"
                f"<td style='padding:8px;border-bottom:1px solid #E2E8F0;'>{it['qty']}</td>"
                f"<td style='padding:8px;border-bottom:1px solid #E2E8F0;'>${it['unit_price']:,.2f}</td>"
                f"<td style='padding:8px;border-bottom:1px solid #E2E8F0;text-align:right;'><b>${it['line_total']:,.2f}</b></td></tr>"
                for it in items
            )
            receipt_html = f"""
            <div style="background:#FFF;border:1px solid #CBD5E1;border-radius:16px;padding:24px;max-width:760px;">
              <div style="display:flex;justify-content:space-between;border-bottom:2px solid #0F172A;padding-bottom:12px;margin-bottom:16px;">
                <div>
                  <div style="font-size:1.3rem;font-weight:800;color:#0F172A;">AURA &amp; CO. OFFICIAL INVOICE</div>
                  <div style="font-size:0.82rem;color:#64748B;">Invoice #{html.escape(inv_row['invoice_no'])} • {html.escape(inv_row['created_at'])}</div>
                </div>
                <div style="text-align:right;">
                  <span style="background:#DCFCE7;color:#166534;padding:4px 12px;border-radius:999px;font-weight:800;font-size:0.8rem;">{html.escape(inv_row['status'])}</span>
                </div>
              </div>
              <div style="margin-bottom:14px;font-size:0.88rem;color:#334155;">
                <b>Billed To:</b> {html.escape(inv_row['customer_name'])} ({html.escape(inv_row['customer_email'])})<br/>
                <b>Delivery Location:</b> {html.escape(inv_row['shipping_address'])}
              </div>
              <table style="width:100%;border-collapse:collapse;font-size:0.86rem;">
                <thead>
                  <tr style="background:#F1F5F9;text-align:left;">
                    <th style="padding:8px;">SKU</th><th style="padding:8px;">Item</th><th style="padding:8px;">Qty</th>
                    <th style="padding:8px;">Unit</th><th style="padding:8px;text-align:right;">Amount</th>
                  </tr>
                </thead>
                <tbody>{rows_html}</tbody>
              </table>
              <div style="margin-top:16px;text-align:right;font-size:0.92rem;line-height:1.7;">
                <div>Subtotal: <b>${inv_row['subtotal']:,.2f}</b></div>
                <div>Discount Saved: <b style="color:#16A34A;">-${inv_row['discount']:,.2f}</b></div>
                <div>Shipping: <b>${inv_row['shipping_fee']:,.2f}</b></div>
                <div style="font-size:1.25rem;font-weight:800;color:#0F172A;border-top:1px solid #CBD5E1;padding-top:6px;margin-top:6px;">
                  Grand Total: ${inv_row['total_amount']:,.2f}
                </div>
              </div>
            </div>
            """
            st.markdown(receipt_html, unsafe_allow_html=True)

    # TAB 3: ALTAIR ANALYTICS
    with tab_analytics:
        st.subheader("Department Stock & Sales Performance")
        c_chart1, c_chart2 = st.columns(2)
        with c_chart1:
            dept_stock = prod_df.groupby("department", as_index=False).agg(
                remaining_stock=("stock", "sum"),
                opening_stock=("initial_stock", "sum"),
            )
            dept_stock["sold"] = (dept_stock["opening_stock"] - dept_stock["remaining_stock"]).clip(lower=0)
            chart_s = alt.Chart(dept_stock).mark_bar(cornerRadiusTopRight=6, cornerRadiusBottomRight=6).encode(
                y=alt.Y("department:N", sort="-x", title="Department"),
                x=alt.X("remaining_stock:Q", title="Remaining Stock Units"),
                color=alt.Color("department:N", legend=None),
                tooltip=["department", "remaining_stock", "sold"],
            ).properties(height=300, title="Remaining Warehouse Stock by Department")
            st.altair_chart(chart_s, use_container_width=True)

        with c_chart2:
            if orders_df.empty:
                st.info("Place at least one order on Face 1 to visualize live department revenue.")
            else:
                rev_rows = []
                for _, o in orders_df.iterrows():
                    for it in json.loads(o["items_json"]):
                        rev_rows.append({"department": it["department"], "revenue": it["line_total"]})
                rev_df = pd.DataFrame(rev_rows).groupby("department", as_index=False)["revenue"].sum()
                chart_r = alt.Chart(rev_df).mark_bar(cornerRadiusTopLeft=6, cornerRadiusTopRight=6).encode(
                    x=alt.X("department:N", title="Department"),
                    y=alt.Y("revenue:Q", title="Sales Revenue ($)"),
                    color=alt.Color("department:N", legend=None),
                    tooltip=["department", "revenue"],
                ).properties(height=300, title="Billed Revenue by Department")
                st.altair_chart(chart_r, use_container_width=True)

    # TAB 4: ADD NEW PRODUCT TO STOREFRONT
    with tab_add:
        st.subheader("Add New SKU to Catalog")
        with st.form("add_new_product_form"):
            a1, a2, a3 = st.columns(3)
            with a1:
                n_sku = st.text_input("SKU Code", value=f"NEW-{random.randint(100,999)}")
                n_name = st.text_input("Product Name", placeholder="e.g. Bose QuietComfort Ultra")
                n_dept = st.selectbox("Department", ["Electronics", "Groceries", "Home Decoration", "Dress & Fashion", "Plants & Flowers"])
            with a2:
                n_cat = st.text_input("Category", value="Featured")
                n_sub = st.text_input("Sub-Group (e.g., Male/Female/Plants/Audio)", value="General")
                n_art = st.selectbox("Artwork Icon", ["headphone", "tv", "phone", "fruits", "chair", "sofa", "shirt", "bag", "monstera", "rose"])
            with a3:
                n_price = st.number_input("Offer Price ($)", min_value=1.0, value=49.0)
                n_old = st.number_input("Original MRP ($)", min_value=1.0, value=69.0)
                n_stock = st.number_input("Initial Stock", min_value=1, value=25)
            n_desc = st.text_input("Short Description", value="Limited edition curated storefront release.")
            submitted = st.form_submit_button("➕ Add Product to Live Store", type="primary")
            if submitted:
                if not n_name.strip():
                    st.error("Please enter a valid product name.")
                else:
                    try:
                        conn = get_conn()
                        conn.execute("""
                            INSERT INTO products (
                                sku, name, department, category, sub_group, price, old_price,
                                stock, initial_stock, rating, reviews, badge, art_key, accent, color_dots, description
                            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                        """, (n_sku.strip(), n_name.strip(), n_dept, n_cat.strip(), n_sub.strip(), float(n_price), float(n_old),
                              int(n_stock), int(n_stock), 4.9, 18, "NEW ARRIVAL", n_art, "#0F172A", "#0F172A,#64748B", n_desc.strip()))
                        conn.commit()
                        conn.close()
                        st.success(f"Added {n_name} to {n_dept}!")
                        st.rerun()
                    except sqlite3.IntegrityError:
                        st.error("SKU already exists. Please use a unique SKU.")


# ==============================================================================
# 9. SIDEBAR (IMAGE 3 DREXEL-INSPIRED FILTERS + ORDERED DEPARTMENTS + FACE SWITCH)
# ==============================================================================
def render_sidebar(all_df: pd.DataFrame):
    with st.sidebar:
        st.markdown("## 🛍️ AURA & CO.")
        face_choice = st.radio(
            "Select Interface Mode",
            ["Face 1: Storefront", "Face 2: Inventory & Billing"],
            index=0 if st.session_state.face == "Face 1: Storefront" else 1,
        )
        if face_choice != st.session_state.face:
            st.session_state.face = face_choice
            st.rerun()

        st.divider()
        st.markdown("### 📂 Departments (Page 1 – Page 5)")
        for page_key, label, dept_name in DEPARTMENTS:
            if dept_name == "All":
                count_str = f"{len(all_df)} items"
            else:
                sub = all_df[all_df["department"] == dept_name]
                count_str = f"{int(sub['stock'].sum())} stk"
            is_active = (st.session_state.active_page == page_key) and (st.session_state.face == "Face 1: Storefront")
            if st.button(
                f"{label}  ({count_str})",
                key=f"sb_nav_{page_key}",
                use_container_width=True,
                type="primary" if is_active else "secondary",
            ):
                navigate_to(page_key)
                st.rerun()

        st.divider()
        st.markdown("### 🎛️ Shop By Filters")
        max_p = float(math.ceil(all_df["price"].max() / 50) * 50)
        price_range = st.slider("Price Range ($)", min_value=0.0, max_value=max_p, value=(0.0, max_p), step=5.0)
        sort_by = st.selectbox("Default Sorting", ["Featured", "Price: Low to High", "Price: High to Low", "Top Rated"])
        in_stock_only = st.checkbox("In Stock Only", value=False)

        # Quick Set-Stock Shortcut directly in Sidebar (reflects SQLite live)
        st.divider()
        with st.expander("📦 Quick Stock Setter (Admin)", expanded=False):
            sku_map = {f"{r['sku']} ({r['stock']})": int(r["id"]) for _, r in all_df.iterrows()}
            pick = st.selectbox("SKU", list(sku_map.keys()), key="sb_quick_sku")
            pid = sku_map[pick]
            cur_stk = int(all_df[all_df["id"] == pid].iloc[0]["stock"])
            new_s = st.number_input("Stock", min_value=0, max_value=1000, value=cur_stk, key="sb_quick_val")
            if st.button("Update Stock", key="sb_quick_save", use_container_width=True):
                row = all_df[all_df["id"] == pid].iloc[0]
                update_product_inventory(pid, new_s, float(row["price"]), float(row["old_price"]))
                st.toast("Stock updated!", icon="✅")
                st.rerun()

        return price_range, in_stock_only, sort_by


# ==============================================================================
# 10. MAIN APPLICATION ROUTER
# ==============================================================================
def main():
    all_df = fetch_products()
    price_range, in_stock_only, sort_by = render_sidebar(all_df)

    if st.session_state.face == "Face 2: Inventory & Billing":
        render_face2_management()
    else:
        active_page = st.session_state.active_page
        inject_theme_css(active_page)
        render_top_navbar()

        if active_page == "Home":
            filtered_df = all_df[(all_df["price"] >= price_range[0]) & (all_df["price"] <= price_range[1])].copy()
            if in_stock_only:
                filtered_df = filtered_df[filtered_df["stock"] > 0]
            if sort_by == "Price: Low to High":
                filtered_df = filtered_df.sort_values("price", ascending=True)
            elif sort_by == "Price: High to Low":
                filtered_df = filtered_df.sort_values("price", ascending=False)
            elif sort_by == "Top Rated":
                filtered_df = filtered_df.sort_values("rating", ascending=False)
            render_home_page(all_df, filtered_df)
        else:
            dept_lookup = {d[0]: d[2] for d in DEPARTMENTS}
            dept_name = dept_lookup.get(active_page, "Electronics")
            render_department_page(active_page, dept_name, all_df, price_range, in_stock_only, sort_by)

        # Long Bottom Column for Buying Product (Total Price Left | Buy Column Right)
        render_bottom_checkout_bar(all_df)


if __name__ == "__main__":
    # Verify module signature integrity via inspect cleanly
    _ = inspect.signature(place_order)
    main()