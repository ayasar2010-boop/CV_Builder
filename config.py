# ═══════════════════════════════════════════════════════════════════
#  COLOR THEMES
#  Aktif temayı CONFIG['theme'] ile seç.
# ═══════════════════════════════════════════════════════════════════
THEMES = {

    # ── 1. Navy Cyan (varsayılan) ────────────────────────────────
    # Derin lacivert zemin, elektrik mavisi accent — teknolojik, serin
    'navy_cyan': {
        'sidebar_bg'  : '#0d1b2a',
        'sidebar_mid' : '#1e3a5f',
        'accent'      : '#00b4d8',
        'accent_dark' : '#0077b6',
        'light_text'  : '#cfd8dc',
        'mid_text'    : '#78909c',
    },

    # ── 2. Midnight Green ────────────────────────────────────────
    # Karanlık orman yeşili zemin, neon yeşil accent — PCB/terminal hissi
    'midnight_green': {
        'sidebar_bg'  : '#0a1f14',
        'sidebar_mid' : '#1a3d25',
        'accent'      : '#00e676',
        'accent_dark' : '#00a152',
        'light_text'  : '#c8e6c9',
        'mid_text'    : '#4caf7d',
    },

    # ── 3. Obsidian Gold ─────────────────────────────────────────
    # Koyu grafit zemin, altın accent — lüks, premium his
    'obsidian_gold': {
        'sidebar_bg'  : '#181818',
        'sidebar_mid' : '#2e2e2e',
        'accent'      : '#ffd54f',
        'accent_dark' : '#e65100',
        'light_text'  : '#eeeeee',
        'mid_text'    : '#9e9e9e',
    },

    # ── 4. Deep Purple ───────────────────────────────────────────
    # Derin mor/indigo zemin, lavanta accent — özgün, dikkat çekici
    'deep_purple': {
        'sidebar_bg'  : '#160d2e',
        'sidebar_mid' : '#2d1b5e',
        'accent'      : '#b39ddb',
        'accent_dark' : '#7c4dff',
        'light_text'  : '#e8eaf6',
        'mid_text'    : '#9575cd',
    },

    # ── 5. Carbon Red ────────────────────────────────────────────
    # Neredeyse siyah zemin, keskin kırmızı accent — güçlü, agresif
    'carbon_red': {
        'sidebar_bg'  : '#1a0a0a',
        'sidebar_mid' : '#3d1515',
        'accent'      : '#ef5350',
        'accent_dark' : '#b71c1c',
        'light_text'  : '#ffcdd2',
        'mid_text'    : '#e57373',
    },
}

# ═══════════════════════════════════════════════════════════════════
#  CONFIG  ← buradan ayarla
# ═══════════════════════════════════════════════════════════════════
CONFIG = {
    # İçerik dili: 'en' | 'tr' | 'demo'
    #   'demo' → kişisel bilgiler yerine John Doe + placeholder foto
    'language'         : 'en',

    # Aktif tema: 'navy_cyan' | 'midnight_green' | 'obsidian_gold'
    #             'deep_purple' | 'carbon_red'
    'theme'            : 'navy_cyan',

    # Photo frame style:
    #   'circle'     — plain circular clip
    #   'hexagon'    — hexagonal clip with PCB traces radiating from edges
    #   'ic_package' — QFN-style IC chip with pins on all 4 sides
    'photo_style'      : 'circle',

    # Show PCB traces (hex mode: from edge outward | ic mode: from pins outward)
    'pcb_traces'       : False,

    # Diagonal right edge on sidebar (True = slash effect, False = straight)
    'diagonal_sidebar' : False,

    # Decorative rings around photo — applies to 'circle' and 'hexagon' modes
    'photo_rings'      : True,
}
