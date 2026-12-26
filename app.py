import streamlit as st
from plant_code import search_plant_name

st.set_page_config(
    page_title="Smart Plant Toxicity Analyzer",
    page_icon="🌿",
    layout="wide",
    initial_sidebar_state="expanded",
)

PLANTS = [
    ("Nerium oleander", "الدفلى"),
    ("Castor Bean", "الخروع"),
    ("Colocynth", "الحنظل"),
    ("Datura", "الداتورة"),
    ("Mint", "النعناع"),
    ("Myrtus communis", "الآس"),
]

st.markdown("""
<style>
:root { color-scheme: dark; }
.stApp {
    background: radial-gradient(circle at 10% 0%, #173c35 0, #101923 38%, #0b1220 100%);
    color: #f4f7f6;
}
.block-container { max-width: 1120px; padding-top: 2rem; padding-bottom: 3rem; }
.hero {
    padding: 2.2rem 1.5rem;
    border: 1px solid rgba(134, 239, 172, .25);
    border-radius: 22px;
    background: linear-gradient(125deg, rgba(17, 76, 58, .95), rgba(20, 54, 75, .95));
    text-align: center;
    box-shadow: 0 16px 45px rgba(0,0,0,.18);
}
.hero h1 { color: #f0fdf4 !important; font-size: clamp(1.8rem, 4vw, 2.7rem); }
.hero p { color: #d1fae5 !important; font-size: 1.05rem; }
.section-title { color: #bbf7d0; font-weight: 700; margin: 1.5rem 0 .7rem; }
.plant-card {
    background: rgba(24, 39, 52, .92);
    border: 1px solid rgba(148, 163, 184, .22);
    border-radius: 15px;
    padding: 1rem 1.1rem;
    min-height: 92px;
    margin-bottom: .6rem;
}
.plant-card h3 { color: #ecfdf5 !important; font-size: 1.05rem; margin: 0 0 .35rem; }
.plant-card p { color: #a7f3d0 !important; margin: 0; direction: rtl; text-align: right; }
.info-panel {
    background: rgba(20, 36, 48, .92);
    border: 1px solid rgba(134, 239, 172, .25);
    border-radius: 16px;
    padding: 1.2rem;
    margin: .7rem 0;
}
.info-label { color: #86efac; font-size: .9rem; margin-bottom: .25rem; }
.info-value { color: #f8fafc; font-size: 1rem; }
div[data-testid="stTextInput"] label, div[data-testid="stSelectbox"] label { color: #e2e8f0 !important; }
.stButton button[kind="primary"] {
    background: #15803d; border: 0; color: white; border-radius: 10px;
}
footer { visibility: hidden; }
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="hero">
  <h1>🌿 Smart Plant Toxicity Analyzer</h1>
  <p>نظام تعليمي للتعرّف على النباتات وعرض معلومات عامة عن سميّتها والأعراض المرتبطة بها</p>
  <p>Python&nbsp; • &nbsp;Streamlit&nbsp; • &nbsp;Plant Information</p>
</div>
""", unsafe_allow_html=True)

st.markdown('<div class="section-title">عن المشروع | About the Project</div>', unsafe_allow_html=True)
st.markdown("""
يقدّم هذا المشروع واجهة تفاعلية للبحث عن مجموعة من النباتات المذكورة في قاعدة بيانات المشروع،
وعرض مستوى السميّة والأعراض ومناطق وجود النبات ومعلومات تعريفية عنه.
""")

st.markdown('<div class="section-title">النباتات المتوفرة | Available Plants</div>', unsafe_allow_html=True)
columns = st.columns(3)
for index, (english_name, arabic_name) in enumerate(PLANTS):
    with columns[index % 3]:
        st.markdown(
            f'<div class="plant-card"><h3>{english_name}</h3>'
            f'<p>{arabic_name}</p></div>',
            unsafe_allow_html=True,
        )

st.markdown('<div class="section-title">ابحث عن نبات | Search for a Plant</div>', unsafe_allow_html=True)
with st.form("plant_search_form"):
    query = st.text_input(
        "اسم النبات بالإنجليزية",
        placeholder="مثال: Datura أو Mint أو Nerium oleander",
    )
    submitted = st.form_submit_button("بحث عن النبات  🔎", type="primary", use_container_width=True)

if submitted:
    if not query.strip():
        st.info("يرجى كتابة اسم النبات أولاً.")
    else:
        result = search_plant_name(query)
        if result == "Plant not found!":
            st.warning("لم يتم العثور على النبات. جرّب أحد الأسماء الظاهرة في قائمة النباتات أعلاه.")
        else:
            fields = {}
            for line in result.splitlines():
                if ": " in line:
                    key, value = line.split(": ", 1)
                    fields[key.strip()] = value.strip()

            st.markdown('<div class="section-title">نتيجة البحث | Search Result</div>', unsafe_allow_html=True)
            st.markdown(f"### 🌱 {fields.get('Plant Name', query)}")
            display_fields = [
                ("Toxicity", "مستوى السميّة"),
                ("Symptoms", "الأعراض المذكورة"),
                ("Sources", "أماكن الوجود المذكورة"),
                ("Plant Information", "معلومات عن النبات"),
            ]
            for key, arabic_label in display_fields:
                value = fields.get(key, "لا توجد معلومات متاحة.")
                st.markdown(
                    f'<div class="info-panel">'
                    f'<div class="info-label">{arabic_label} | {key}</div>'
                    f'<div class="info-value">{value}</div></div>',
                    unsafe_allow_html=True,
                )

st.divider()
st.markdown("### تنويه مهم | Important Notice")
st.warning(
    "المعلومات المعروضة لأغراض تعليمية فقط، وقد لا تكون شاملة أو كافية لاتخاذ قرارات صحية. "
    "لا تتناول أي نبات مجهول. عند الاشتباه بالتعرّض لنبات سام، اطلب المساعدة الطبية الطارئة "
    "أو تواصل مع جهة مختصة بالسموم."
)
st.caption("Smart Plant Toxicity Analyzer — Educational University Project")
