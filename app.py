
import colorsys
import textwrap
from urllib.parse import quote_plus

import cv2
import numpy as np
import streamlit as st


# ============================================================
# 1. PAGE CONFIG
# ============================================================

st.set_page_config(
    page_title="StyleLens | منسّق إطلالتك",
    page_icon="✦",
    layout="wide",
    initial_sidebar_state="collapsed",
)


# ============================================================
# 2. HTML HELPER
# ============================================================

def html(markup):
    st.markdown(
        textwrap.dedent(markup).strip(),
        unsafe_allow_html=True
    )


# ============================================================
# 3. DESIGN & CSS
# ============================================================

html("""
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Tajawal:wght@400;500;600;700;800&display=swap" rel="stylesheet">

<style>
:root {
    --page: #F8F5F0;
    --surface: #FFFCF8;
    --surface-2: #F2EBE3;
    --ink: #342820;
    --muted: #817168;
    --line: #E7DACE;
    --wine: #784653;
    --wine-dark: #603542;
    --sage: #7B8874;
    --latte: #C8A98D;
    --cream: #F3EBDD;
}

html, body, [class*="css"], [data-testid="stAppViewContainer"] {
    font-family: 'Tajawal', sans-serif !important;
}

.stApp,
[data-testid="stAppViewContainer"] {
    background: var(--page) !important;
    color: var(--ink) !important;
}

[data-testid="stHeader"] {
    background: rgba(248,245,240,.94) !important;
}

[data-testid="stMainBlockContainer"] {
    max-width: 1380px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

h1, h2, h3, h4, h5, h6, p, label, span, div {
    font-family: 'Tajawal', sans-serif;
}

h1, h2, h3, h4, p, label {
    color: var(--ink);
}

[data-testid="stCaptionContainer"],
[data-testid="stCaptionContainer"] * {
    color: var(--muted) !important;
}

/* Header */
.hero {
    direction: rtl;
    position: relative;
    overflow: hidden;
    background: linear-gradient(115deg, #EFE3D7 0%, #F8F1E9 58%, #E9E5DA 100%);
    border: 1px solid #E5D6C7;
    border-radius: 25px;
    padding: 34px 38px;
    margin: 0 0 28px 0;
    box-shadow: 0 10px 30px rgba(65,43,31,.04);
}

.hero::after {
    content: "✦";
    position: absolute;
    left: 35px;
    top: 7px;
    font-size: 100px;
    line-height: 1;
    color: rgba(120,70,83,.10);
    pointer-events: none;
}

.hero-kicker {
    color: var(--wine);
    font-size: 12px;
    font-weight: 800;
    letter-spacing: 2px;
    margin-bottom: 8px;
}

.hero-title {
    color: var(--ink);
    font-size: clamp(32px, 4vw, 46px);
    font-weight: 800;
    line-height: 1.25;
    margin: 0;
}

.hero-copy {
    color: #705F54;
    font-size: 16px;
    line-height: 1.9;
    margin: 10px 0 0 0;
    max-width: 700px;
}

/* Section headings */
.section-title {
    direction: rtl;
    color: var(--ink);
    font-size: 22px;
    font-weight: 800;
    margin: 4px 0 3px 0;
}

.section-note {
    direction: rtl;
    color: var(--muted);
    font-size: 14px;
    margin: 0 0 17px 0;
}

/* Panels and cards */
div[data-testid="stVerticalBlockBorderWrapper"] {
    border-color: var(--line) !important;
    border-radius: 18px !important;
    background: var(--surface) !important;
}

.panel-card {
    direction: rtl;
    background: var(--surface);
    border: 1px solid var(--line);
    border-radius: 17px;
    padding: 16px 17px;
    margin: 9px 0;
}

.piece-card {
    direction: rtl;
    display: flex;
    align-items: center;
    gap: 12px;
    background: var(--surface);
    border: 1px solid var(--line);
    border-radius: 14px;
    padding: 11px 13px;
    margin: 8px 0;
}

.color-chip {
    width: 39px;
    height: 39px;
    min-width: 39px;
    border-radius: 11px;
    border: 1px solid rgba(52,40,32,.16);
    box-shadow: inset 0 0 0 1px rgba(255,255,255,.18);
}

.piece-name {
    color: var(--ink);
    font-size: 15px;
    font-weight: 700;
}

.piece-meta {
    color: var(--muted);
    font-size: 12px;
    margin-top: 3px;
}

.palette-card {
    direction: rtl;
    background: var(--surface);
    border: 1px solid var(--line);
    border-radius: 18px;
    padding: 19px;
    margin: 12px 0;
    box-shadow: 0 5px 18px rgba(65,43,31,.035);
}

.palette-title {
    color: var(--ink);
    font-size: 18px;
    font-weight: 800;
    margin-bottom: 5px;
}

.palette-description {
    color: var(--muted);
    font-size: 13px;
    line-height: 1.8;
}

.swatches {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(82px, 1fr));
    gap: 10px;
    margin-top: 15px;
}

.swatch-box {
    height: 62px;
    border-radius: 11px;
    border: 1px solid rgba(52,40,32,.12);
}

.swatch-code {
    color: var(--muted);
    font-family: monospace;
    font-size: 11px;
    text-align: center;
    margin-top: 6px;
}

.empty-state {
    direction: rtl;
    text-align: center;
    color: var(--muted);
    background: #F6F0E9;
    border: 1px dashed #D7C5B3;
    border-radius: 16px;
    padding: 26px 18px;
    line-height: 2;
}

/* Inputs */
[data-baseweb="select"] > div {
    background: #FFFCF8 !important;
    border-color: #DCCBBC !important;
    border-radius: 11px !important;
}

[data-baseweb="select"] input,
[data-baseweb="select"] span,
[data-baseweb="select"] div {
    font-family: 'Tajawal', sans-serif !important;
}

[data-baseweb="select"] input,
.stTextInput input,
.stNumberInput input {
    color: var(--ink) !important;
}

[data-testid="stFileUploaderDropzone"] {
    background: #FBF7F1 !important;
    border: 1.5px dashed #CDB8A5 !important;
    border-radius: 14px !important;
}

[data-testid="stFileUploaderDropzone"] * {
    color: var(--ink) !important;
    font-family: 'Tajawal', sans-serif !important;
}

[data-testid="stFileUploaderDropzone"] button {
    background: #F0E5DA !important;
    color: var(--wine-dark) !important;
    border: 1px solid #DDCABB !important;
    border-radius: 9px !important;
}

[data-testid="stRadio"] label,
[data-testid="stSelectbox"] label,
[data-testid="stColorPicker"] label,
[data-testid="stFileUploader"] label {
    color: var(--ink) !important;
    font-weight: 600 !important;
    font-family: 'Tajawal', sans-serif !important;
}

/* Buttons */
.stButton > button {
    background: var(--wine) !important;
    color: #FFFCF8 !important;
    border: 1px solid var(--wine) !important;
    border-radius: 12px !important;
    min-height: 43px;
    font-family: 'Tajawal', sans-serif !important;
    font-weight: 700 !important;
    transition: .18s ease;
}

.stButton > button:hover {
    background: var(--wine-dark) !important;
    border-color: var(--wine-dark) !important;
    color: white !important;
    transform: translateY(-1px);
}

.stButton > button[kind="secondary"] {
    background: #F5EEE7 !important;
    color: var(--wine) !important;
    border-color: #E4D5C8 !important;
}

.stButton > button[kind="secondary"]:hover {
    background: #EDE1D7 !important;
}

a {
    color: var(--wine) !important;
    font-weight: 700;
    text-decoration: none;
}

a:hover {
    color: var(--wine-dark) !important;
    text-decoration: underline;
}

hr {
    border-color: var(--line) !important;
}

@media (max-width: 700px) {
    [data-testid="stMainBlockContainer"] {
        padding: 1rem .8rem 2rem .8rem;
    }
    .hero {
        padding: 25px 21px;
        border-radius: 19px;
    }
    .hero::after {
        left: 12px;
        font-size: 65px;
    }
}
</style>
""")


# ============================================================
# 4. COLOR FUNCTIONS
# ============================================================

def rgb_to_hex(rgb):
    return "#{:02X}{:02X}{:02X}".format(
        *[int(np.clip(value, 0, 255)) for value in rgb]
    )


def hex_to_rgb(value):
    value = value.lstrip("#")
    return tuple(int(value[i:i + 2], 16) for i in (0, 2, 4))


def tone_name(rgb):
    r, g, b = [value / 255 for value in rgb]
    hue, saturation, brightness = colorsys.rgb_to_hsv(r, g, b)
    degrees = hue * 360

    if brightness < 0.16:
        return "أسود / فحمي"

    if saturation < 0.13:
        if brightness > 0.88:
            return "أوف وايت"
        if brightness > 0.72:
            return "كريمي"
        if brightness < 0.38:
            return "رمادي داكن"
        return "رمادي / بيج"

    if degrees < 18 or degrees >= 345:
        return "وردي / نبيتي" if brightness > 0.48 else "عنابي"
    if degrees < 42:
        return "جملي / بني فاتح"
    if degrees < 68:
        return "ذهبي / خردلي"
    if degrees < 165:
        return "زيتي / أخضر"
    if degrees < 255:
        return "أزرق / جينز"
    if degrees < 300:
        return "موف / بنفسجي"
    return "توتي"


# ============================================================
# 5. IMAGE COLOR EXTRACTION
# ============================================================

def dominant_from_bytes(image_bytes):
    array = np.frombuffer(image_bytes, dtype=np.uint8)
    bgr = cv2.imdecode(array, cv2.IMREAD_COLOR)

    if bgr is None:
        return None

    rgb = cv2.cvtColor(bgr, cv2.COLOR_BGR2RGB)
    height, width = rgb.shape[:2]

    y1, y2 = int(height * 0.12), max(int(height * 0.88), 1)
    x1, x2 = int(width * 0.12), max(int(width * 0.88), 1)

    cropped = rgb[y1:y2, x1:x2]
    if cropped.size == 0:
        cropped = rgb

    small = cv2.resize(cropped, (100, 100), interpolation=cv2.INTER_AREA)
    samples = small.reshape(-1, 3).astype(np.float32)

    criteria = (
        cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER,
        20,
        1.0,
    )

    _, labels, centers = cv2.kmeans(
        samples, 3, None, criteria, 5, cv2.KMEANS_PP_CENTERS
    )

    counts = np.bincount(labels.flatten(), minlength=3)
    center = centers[int(np.argmax(counts))]

    return tuple(int(v) for v in np.clip(np.rint(center), 0, 255))


# ============================================================
# 6. COLOR COMBINATIONS
# ============================================================

def unique_colors(colors):
    result = []
    seen = set()

    for color in colors:
        color = tuple(int(v) for v in color)
        if color not in seen:
            seen.add(color)
            result.append(color)

    return result


def shift_hue(rgb, offset, saturation=0.38, brightness=0.68):
    r, g, b = [value / 255 for value in rgb]
    hue, sat, val = colorsys.rgb_to_hsv(r, g, b)

    if sat < 0.12:
        hue = 25 / 360
    else:
        hue = (hue + offset / 360) % 1

    shifted = colorsys.hsv_to_rgb(hue, saturation, brightness)
    return tuple(int(round(value * 255)) for value in shifted)


def build_combinations(pieces):
    wardrobe_colors = unique_colors([piece["rgb"] for piece in pieces])
    base_color = wardrobe_colors[0]

    cream = (242, 235, 221)
    espresso = (75, 48, 43)
    sage = (145, 155, 132)

    analogous = shift_hue(base_color, 28, 0.34, 0.76)
    complementary = shift_hue(base_color, 180, 0.42, 0.64)

    return [
        {
            "title": "تنسيق هادئ وناعم",
            "description": "درجات قريبة من اللون الأساسي مع الكريمي لإطلالة هادئة ومتوازنة.",
            "colors": unique_colors(wardrobe_colors + [analogous, cream]),
        },
        {
            "title": "تنسيق بتباين أنيق",
            "description": "لون مقابل على عجلة الألوان يضيف لمسة حيوية، ويمكن استخدامه في إكسسوار أو قطعة صغيرة.",
            "colors": unique_colors(wardrobe_colors + [complementary, cream]),
        },
        {
            "title": "تنسيق كلاسيكي دافئ",
            "description": "درجات محايدة ودافئة تساعد على ربط القطع معًا من غير زحمة ألوان.",
            "colors": unique_colors(wardrobe_colors + [espresso, sage]),
        },
    ]


def palette_html(colors):
    swatches = []

    for color in colors:
        hex_color = rgb_to_hex(color)
        swatches.append(
            f"""
            <div>
                <div class="swatch-box" style="background:{hex_color};"></div>
                <div class="swatch-code">{hex_color}</div>
            </div>
            """
        )

    return '<div class="swatches">' + "".join(swatches) + "</div>"


# ============================================================
# 7. SESSION STATE
# ============================================================

if "wardrobe" not in st.session_state:
    st.session_state.wardrobe = []


# ============================================================
# 8. HEADER
# ============================================================

html("""
<div class="hero">
    <div class="hero-kicker">YOUR PERSONAL COLOR STYLIST</div>
    <h1 class="hero-title">StyleLens</h1>
    <p class="hero-copy">
        رتّبي دولابك، اكتشفي درجات الألوان المناسبة لقطعك،
        وجرّبي أفكار تنسيق جديدة قبل ما تختاري إطلالتك.
    </p>
</div>
""")


# ============================================================
# 9. MAIN LAYOUT
# ============================================================

left_column, right_column = st.columns([0.95, 1.35], gap="large")


# ============================================================
# 10. ADD CLOTHING ITEM
# ============================================================

with left_column:

    html("""
    <div class="section-title">إضافة قطعة جديدة</div>
    <div class="section-note">اختاري نوع القطعة وحددي لونها.</div>
    """)

    with st.container(border=True):

        item_type = st.selectbox(
            "نوع القطعة",
            [
                "بلوزة / توب",
                "جاكيت / بليزر",
                "بنطلون / جيبة",
                "فستان",
                "كارديجان",
                "سكارف / طرحة",
                "شنطة",
                "حذاء",
                "إكسسوار",
            ],
        )

        source_mode = st.radio(
            "طريقة تحديد اللون",
            ["اختيار اللون يدويًا", "استخراج اللون من صورة"],
        )

        selected_rgb = None

        if source_mode == "اختيار اللون يدويًا":
            selected_hex = st.color_picker("لون القطعة", "#C8A98D")
            selected_rgb = hex_to_rgb(selected_hex)

        else:
            uploaded_image = st.file_uploader(
                "ارفعي صورة واضحة للقطعة",
                type=["jpg", "jpeg", "png"],
                key="garment_upload",
            )

            if uploaded_image is not None:
                image_bytes = uploaded_image.getvalue()
                detected_color = dominant_from_bytes(image_bytes)

                if detected_color is not None:
                    selected_rgb = detected_color

                    st.image(
                        uploaded_image,
                        caption="الصورة المرفوعة",
                        width=220,
                    )

                    html(f"""
                    <div class="piece-card">
                        <span class="color-chip" style="background:{rgb_to_hex(selected_rgb)};"></span>
                        <div>
                            <div class="piece-name">اللون المستخرج: {tone_name(selected_rgb)}</div>
                            <div class="piece-meta">{rgb_to_hex(selected_rgb)}</div>
                        </div>
                    </div>
                    """)
                else:
                    st.error("مش قادرين نقرأ الصورة. جرّبي صورة JPG أو PNG.")

        if st.button("＋ إضافة القطعة للدولاب", use_container_width=True):
            if selected_rgb is None:
                st.warning("اختاري لونًا أو ارفعي صورة الأول.")
            else:
                st.session_state.wardrobe.append({
                    "type": item_type,
                    "rgb": selected_rgb,
                })
                st.rerun()


# ============================================================
# 11. CURRENT WARDROBE
# ============================================================

with left_column:

    html("""
    <div class="section-title" style="margin-top:24px;">دولابك الحالي</div>
    """)

    st.markdown(
        f'<div class="section-note" dir="rtl">عدد القطع المضافة: {len(st.session_state.wardrobe)}</div>',
        unsafe_allow_html=True,
    )

    if not st.session_state.wardrobe:
        html("""
        <div class="empty-state">
            لسه مفيش قطع مضافة.<br>
            ابدئي بإضافة أول قطعة من الاختيارات الموجودة فوق.
        </div>
        """)
    else:
        for index, piece in enumerate(st.session_state.wardrobe):
            hex_color = rgb_to_hex(piece["rgb"])
            info_column, delete_column = st.columns([5, 1])

            with info_column:
                html(f"""
                <div class="piece-card">
                    <span class="color-chip" style="background:{hex_color};"></span>
                    <div>
                        <div class="piece-name">{piece["type"]}</div>
                        <div class="piece-meta">{tone_name(piece["rgb"])} · {hex_color}</div>
                    </div>
                </div>
                """)

            with delete_column:
                st.write("")
                if st.button("حذف", key=f"remove_{index}", type="secondary"):
                    st.session_state.wardrobe.pop(index)
                    st.rerun()

        if st.button("مسح كل القطع", type="secondary", use_container_width=True):
            st.session_state.wardrobe = []
            st.rerun()


# ============================================================
# 12. COLOR SUGGESTIONS
# ============================================================

with right_column:

    html("""
    <div class="section-title">اقتراحات تنسيق الألوان</div>
    <div class="section-note">اقتراحات مبنية على ألوان القطع الموجودة في دولابك.</div>
    """)

    if not st.session_state.wardrobe:
        html("""
        <div class="empty-state">
            <strong>اقتراحاتك هتظهر هنا</strong><br>
            أضيفي قطعة واحدة على الأقل علشان StyleLens يبدأ يقترح تنسيقات ألوان.
        </div>
        """)
    else:
        combinations = build_combinations(st.session_state.wardrobe)

        for combination in combinations:
            html(f"""
            <div class="palette-card">
                <div class="palette-title">{combination["title"]}</div>
                <div class="palette-description">{combination["description"]}</div>
                {palette_html(combination["colors"])}
            </div>
            """)

            color_names = " ".join(
                tone_name(color) for color in combination["colors"]
            )

            pinterest_query = quote_plus(
                f"{color_names} outfit color combination"
            )

            pinterest_url = (
                "https://www.pinterest.com/search/pins/?q="
                + pinterest_query
            )

            st.markdown(
                f'<div dir="rtl" style="margin:-4px 0 18px 0;"><a href="{pinterest_url}" target="_blank">استكشفي أفكار مشابهة على Pinterest ↗</a></div>',
                unsafe_allow_html=True,
            )


# ============================================================
# 13. FOOTER
# ============================================================

st.divider()

html("""
<div style="direction:rtl; text-align:center; color:#8A7B70; font-size:12px; padding:8px 0;">
    StyleLens · نسّقي ألوانك بطريقتك
</div>
""")
