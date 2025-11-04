import streamlit as st
from PIL import Image

# ===== إعداد الصفحة =====
st.set_page_config(
    page_title="Shawrma King 🌯",
    page_icon="🌯",
    layout="wide",
)

# ===== حالة المود =====
if "theme" not in st.session_state:
    st.session_state["theme"] = "dark"

def switch_theme():
    st.session_state["theme"] = "light" if st.session_state["theme"] == "dark" else "dark"

theme = st.session_state["theme"]

# ===== ألوان المظهر =====
if theme == "dark":
    bg_color = "#0e0e0e"
    text_color = "#f5f5f5"
    gold = "#d4af37"
    gray = "#c0c0c0"
    bg_image = "https://i.imgur.com/tz5tZbE.png"
else:
    bg_color = "#ffffff"
    text_color = "#202020"
    gold = "#d4af37"
    gray = "#555555"
    bg_image = "https://i.imgur.com/pbnmnRz.png"

# ===== CSS شامل (مع تأثير اللمعان الذهبي) =====
st.markdown(f"""
<style>
body {{
    background-color: {bg_color};
    color: {text_color};
    font-family: 'Poppins', sans-serif;
    background-image: url("{bg_image}");
    background-attachment: fixed;
    background-size: cover;
    background-repeat: no-repeat;
    background-blend-mode: multiply;
    animation: fadeIn 0.8s ease-in-out;
}}
@keyframes fadeIn {{
    from {{ opacity: 0; }}
    to {{ opacity: 1; }}
}}
@keyframes glow {{
    0% {{ text-shadow: 0 0 5px {gold}, 0 0 10px {gold}, 0 0 20px {gold}; }}
    50% {{ text-shadow: 0 0 10px {gold}, 0 0 25px {gold}, 0 0 50px {gold}; }}
    100% {{ text-shadow: 0 0 5px {gold}, 0 0 10px {gold}, 0 0 20px {gold}; }}
}}
@keyframes shine {{
    0% {{ box-shadow: 0 0 5px rgba(212, 175, 55, 0.1); }}
    50% {{ box-shadow: 0 0 20px rgba(212, 175, 55, 0.6); }}
    100% {{ box-shadow: 0 0 5px rgba(212, 175, 55, 0.1); }}
}}
.main-title {{
    color: {gold};
    text-align: center;
    font-size: 64px;
    font-weight: 700;
    letter-spacing: 1px;
    margin-top: 20px;
    animation: fadeIn 1s ease-in-out, glow 2.5s ease-in-out infinite alternate;
}}
.subtitle {{
    text-align: center;
    color: {gray};
    font-size: 22px;
    margin-bottom: 20px;
}}
.menu-box {{
    border: 1px solid {gold};
    border-radius: 12px;
    padding: 15px 20px;
    margin-bottom: 12px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    background: rgba(0, 0, 0, 0.25);
    transition: 0.3s;
}}
.menu-box:hover {{
    background: rgba(255, 215, 0, 0.1);
    transform: scale(1.02);
}}
.price-box {{
    border: 1px solid {gold};
    background-color: rgba(255, 215, 0, 0.1);
    color: {gold};
    font-weight: bold;
    padding: 4px 12px;
    border-radius: 8px;
    min-width: 60px;
    text-align: center;
    animation: shine 3s infinite ease-in-out;
}}
.contact-box {{
    border: 1px solid {gray};
    border-radius: 12px;
    padding: 15px;
    background: rgba(0, 0, 0, 0.25);
}}
.button {{
    background-color: {gold};
    color: black;
    padding: 8px 16px;
    border-radius: 8px;
    font-weight: bold;
    text-decoration: none;
}}
.button:hover {{
    background-color: #f7d86a;
}}
hr {{
    border: none;
    height: 1px;
    background-color: {gold};
    margin: 30px 0;
}}
</style>
""", unsafe_allow_html=True)

# ===== رأس الصفحة =====
st.markdown("<h1 class='main-title'>🌯 Shawrma King</h1>", unsafe_allow_html=True)

# ✅ شعار المطعم أونلاين (من PostImages)
logo_url = "https://i.postimg.cc/SxzXV9xc/1759811709742.png"
st.markdown(
    f"<div style='text-align:center; margin-top:-10px; margin-bottom:10px;'><img src='{logo_url}' width='220'></div>",
    unsafe_allow_html=True
)

st.markdown("<p class='subtitle'>ألذ ساندويشات الشاورما والأكلات السريعة لجميع الأذواق!</p>", unsafe_allow_html=True)

# ===== عرض المود الحالي (Dark/Light) =====
if theme == "dark":
    st.markdown("<p style='text-align:center;color:white;'>الوضع الليلي مفعل</p>", unsafe_allow_html=True)
else:
    st.markdown("<p style='text-align:center;color:black;'>الوضع النهاري مفعل</p>", unsafe_allow_html=True)

# ===== زر تبديل المود =====
col_btn = st.columns([3, 1, 3])[1]
with col_btn:
    if st.button("🌓 تبديل المود", key="theme_button"):
        switch_theme()

# ===== الأعمدة =====
col1, col2 = st.columns([2, 1], gap="large")

with col1:
    st.markdown("<h3>🍽️ قائمة الطعام</h3>", unsafe_allow_html=True)
    menu = {
        "شاورما دجاج": "4.0",
        "شاورما لحم": "5.0",
        "بطاطا مقلية": "2.0",
        "وجبة شاورما دجاج (مع بطاطا ومشروب)": "6.5",
        "وجبة شاورما لحم (مع بطاطا ومشروب)": "7.0",
        "برغر لحم": "4.5",
        "برغر دجاج": "4.0",
        "مشروبات غازية": "1.0"
    }

    for item, price in menu.items():
        st.markdown(
            f"""
            <div class='menu-box'>
                <span><b>{item}</b></span>
                <div class='price-box'>{price} $</div>
            </div>
            """,
            unsafe_allow_html=True
        )

with col2:
    st.markdown("<h3>📍 معلومات التواصل والموقع</h3>", unsafe_allow_html=True)
    st.markdown(f"""
    <div class='contact-box'>
        <p><b>📞 واتساب:</b> <a href='https://wa.me/096464747' target='_blank' class='button'>096464747</a></p>
        <p><b>📍 العنوان:</b> شارع الملك فيصل، وسط المدينة</p>
        <p><b>⏰ ساعات العمل:</b> من 10 صباحًا إلى 12 منتصف الليل</p>
        <p><b>💳 العملات المقبولة:</b> الدولار الأمريكي ($)</p>
        <p><b>🚚 خدمة التوصيل متوفرة</b></p>
    </div>
    """, unsafe_allow_html=True)

# ===== التذييل =====
st.markdown("<hr>", unsafe_allow_html=True)
st.markdown(
    f"<p style='text-align:center;color:{gray};'>© 2025 Shawrma King | جميع الحقوق محفوظة</p>",
    unsafe_allow_html=True
)
