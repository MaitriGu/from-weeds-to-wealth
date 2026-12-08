import streamlit as st
import pandas as pd
from pathlib import Path
import base64

ROOT = Path(__file__).parent
DATA = ROOT / "data"
ASSETS = ROOT / "assets"

st.set_page_config(
    page_title="From Weeds to Wealth | Research Portal",
    page_icon="🌿",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ---------- Visual system ----------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Playfair+Display:wght@500;600;700&display=swap');
:root { --forest:#153b2b; --leaf:#2f6848; --gold:#c59b48; --cream:#f7f4e9; --ink:#1f3027; }
html, body, [class*="css"] { font-family:'DM Sans',sans-serif; }
.stApp { background: linear-gradient(180deg,#f8f6ee 0%,#f4f5ed 100%); color:var(--ink); }
h1,h2,h3 { font-family:'Playfair Display',serif !important; color:var(--forest); }
.block-container { padding-top:1.7rem; max-width:1400px; }
[data-testid="stSidebar"] { background:linear-gradient(180deg,#153b2b,#204d37); }
[data-testid="stSidebar"] * { color:#f8f5e9 !important; }
[data-testid="stSidebar"] [data-testid="stRadio"] label { padding:.35rem .2rem; }
.hero {
 background:linear-gradient(115deg,rgba(14,48,32,.97),rgba(34,91,58,.91)),
 radial-gradient(circle at 90% 20%,#b9a15b,transparent 35%);
 color:#fffaf0; padding:3.2rem 3rem; border-radius:26px; border:1px solid #c5a85e;
 box-shadow:0 16px 45px rgba(25,55,36,.13); margin-bottom:1.4rem;
}
.hero h1 { color:#fff8e9 !important; font-size:3.15rem; line-height:1.08; margin:.35rem 0; }
.hero p { color:#e5eadc; font-size:1.08rem; max-width:780px; }
.eyebrow { letter-spacing:.18em; text-transform:uppercase; color:#e4c879; font-size:.72rem; font-weight:700; }
.pill { display:inline-block; border:1px solid rgba(231,211,151,.55); color:#f4df9c; border-radius:99px; padding:.35rem .75rem; margin:.25rem .3rem 0 0; font-size:.78rem; }
.section-kicker { color:#9b7832; letter-spacing:.14em; text-transform:uppercase; font-size:.72rem; font-weight:700; }
.soft-card { background:#fffdf7; border:1px solid #e7dfc9; border-radius:18px; padding:1.1rem 1.2rem; height:100%; box-shadow:0 5px 18px rgba(31,55,38,.045); }
.soft-card h3 { margin:.15rem 0 .45rem 0; font-size:1.2rem; }
.metric { font-size:1.8rem; font-weight:700; color:#1c5638; }
.small-muted { color:#68766b; font-size:.88rem; }
.process { background:#f1f5ec; border:1px solid #d9e4d5; border-radius:14px; padding:.85rem; text-align:center; min-height:105px; }
.process b { color:#1c5638; display:block; margin-bottom:.25rem; }
.warning { background:#fff5e8; border-left:4px solid #c58c38; padding:.85rem 1rem; border-radius:8px; color:#614b2b; }
.stButton>button, .stDownloadButton>button { border-radius:999px; border:1px solid #2f6848; background:#1d5135; color:white; }
.stButton>button:hover, .stDownloadButton>button:hover { background:#2f6848; color:white; border-color:#c59b48; }
div[data-testid="stExpander"] { background:#fffdf7; border:1px solid #e7dfc9; border-radius:14px; }
footer {visibility:hidden;}
</style>
""", unsafe_allow_html=True)

# ---------- Content ----------
TEXT = {
    "English": {
        "tagline":"A community-centred exploration of botanical resources, practical innovation and rural sustainability.",
        "home":"Home", "about":"Project Overview", "library":"Weed Research Library",
        "innovations":"Innovations & Products", "science":"Science Explained",
        "impact":"Environmental & Rural Impact", "documents":"Research Documents",
        "search":"Search by local or scientific name", "all":"All entries",
        "traditional":"Traditional uses recorded in the source", "safety":"Research & safety note",
        "source_note":"Content is organised from the two project PDFs supplied by the team. Traditional-use statements are not proof of clinical effectiveness.",
    },
    "ਪੰਜਾਬੀ": {
        "tagline":"ਬਨਸਪਤੀ ਸਰੋਤਾਂ, ਵਿਹਾਰਕ ਨਵੀਨਤਾ ਅਤੇ ਪੇਂਡੂ ਟਿਕਾਊ ਵਿਕਾਸ ਦੀ ਸਮੁਦਾਇ-ਕੇਂਦਰਿਤ ਖੋਜ।",
        "home":"ਮੁੱਖ ਪੰਨਾ", "about":"ਪ੍ਰੋਜੈਕਟ ਬਾਰੇ", "library":"ਜੰਗਲੀ ਬੂਟਿਆਂ ਦੀ ਖੋਜ ਲਾਇਬ੍ਰੇਰੀ",
        "innovations":"ਨਵੀਨਤਾਵਾਂ ਅਤੇ ਉਤਪਾਦ", "science":"ਵਿਗਿਆਨਕ ਵਿਆਖਿਆ",
        "impact":"ਵਾਤਾਵਰਣ ਅਤੇ ਪੇਂਡੂ ਪ੍ਰਭਾਵ", "documents":"ਖੋਜ ਦਸਤਾਵੇਜ਼",
        "search":"ਸਥਾਨਕ ਜਾਂ ਵਿਗਿਆਨਕ ਨਾਮ ਨਾਲ ਖੋਜੋ", "all":"ਸਾਰੀਆਂ ਐਂਟਰੀਆਂ",
        "traditional":"ਸਰੋਤ ਵਿੱਚ ਦਰਜ ਰਵਾਇਤੀ ਵਰਤੋਂ", "safety":"ਖੋਜ ਅਤੇ ਸੁਰੱਖਿਆ ਨੋਟ",
        "source_note":"ਸਮੱਗਰੀ ਟੀਮ ਵੱਲੋਂ ਦਿੱਤੀਆਂ ਦੋ ਪ੍ਰੋਜੈਕਟ PDF ਫਾਈਲਾਂ ਦੇ ਆਧਾਰ 'ਤੇ ਵਿਵਸਥਿਤ ਕੀਤੀ ਗਈ ਹੈ। ਰਵਾਇਤੀ ਵਰਤੋਂ ਦੇ ਵੇਰਵੇ ਕਲੀਨੀਕੀ ਪ੍ਰਭਾਵਸ਼ੀਲਤਾ ਦਾ ਸਬੂਤ ਨਹੀਂ ਹਨ।",
    }
}
PRODUCTS = [
    {"id":"water-hyacinth-paper","name":"Water Hyacinth to Handmade Paper","pa":"ਜਲ ਕੁੰਭੀ ਤੋਂ ਹੱਥ-ਨਿਰਮਿਤ ਕਾਗਜ਼","raw":"Water hyacinth (ਜਲ ਕੁੰਭੀ)","output":"Handmade paper / craft sheets","summary":"The project write-up presents water hyacinth fibres as a raw material for handmade paper and craft products.","steps":["Collect and clean the plant material","Cut or prepare the plant pieces","Boil the material as described in the project","Extract and wash the fibres","Blend and spread the pulp on a screen","Press, dry and finish the sheets"],"science":"The write-up discusses plant fibres, including cellulose, hemicellulose and lignin, and their role in forming paper-like sheets.","page":"Write-up PDF, page 7","caution":"The described process is a project demonstration. Product strength, hygiene and durability require testing before wider use."},
    {"id":"parali-dye","name":"Parali to Natural Dye","pa":"ਪਰਾਲੀ ਤੋਂ ਕੁਦਰਤੀ ਰੰਗ","raw":"Parali / paddy straw (ਪਰਾਲੀ)","output":"Naturally dyed fabric","summary":"A natural-dye exploration using paddy straw and the extraction of plant colour compounds for fabric colouring.","steps":["Collect and clean the straw","Boil the straw in water","Strain the coloured extract","Dip fabric into the extract","Allow the fabric to absorb the colour","Dry the fabric"],"science":"The source discusses natural pigments, including phenolic compounds, flavonoids and tannins, and their interaction with fibres.","page":"Write-up PDF, page 8","caution":"Colour fastness and wash durability should be tested; results may vary with material and process conditions."},
    {"id":"neem-biopesticide","name":"Neem-Based Botanical Preparation","pa":"ਨੀਮ ਤੋਂ ਕੁਦਰਤੀ ਕੀਟਨਾਸ਼ਕ","raw":"Neem leaves (ਨੀਮ)","output":"Neem leaf extract / spray","summary":"The project describes preparing a neem-leaf botanical spray and identifies azadirachtin as a key neem compound.","steps":["Collect and wash neem leaves","Chop or crush the leaves","Soak or boil in water as described","Allow the mixture to cool","Strain the liquid","Transfer to a labelled spray bottle"],"science":"The write-up highlights azadirachtin and its association with insect growth and feeding regulation.","page":"Write-up PDF, page 9","caution":"This is an educational preparation, not a validated pesticide formulation. Avoid claims of guaranteed pest control; test safely and follow local agricultural guidance."},
    {"id":"aloe-face-pack","name":"Aloe Vera Herbal Face Pack","pa":"ਐਲੋਵੇਰਾ ਹਰਬਲ ਫੇਸ ਪੈਕ","raw":"Aloe vera, turmeric and rose water","output":"Herbal face-pack demonstration","summary":"A topical preparation combining aloe vera gel, turmeric and rose water as described in the project.","steps":["Extract aloe vera gel","Mix turmeric with the gel","Add rose water gradually","Blend to a consistent texture","Prepare a fresh small batch"],"science":"The source mentions aloin and polysaccharides in aloe vera, curcumin in turmeric and antioxidant compounds in rose water.","page":"Write-up PDF, page 10","caution":"Not a medical treatment. Patch-test first; avoid use on irritated or broken skin and discontinue if irritation occurs."},
    {"id":"gulkand","name":"Rose Petal Gulkand","pa":"ਗੁਲਕੰਦ","raw":"Rose petals and sugar","output":"Rose-petal preserve","summary":"The write-up demonstrates layering rose petals and sugar in a clean jar and allowing the mixture to mature.","steps":["Clean and dry the rose petals","Layer petals and sugar in a clean jar","Close the jar securely","Keep it in sunlight as described","Allow the mixture to mature","Inspect before use"],"science":"The source explains moisture movement by osmosis and the preservation role of a high-sugar environment.","page":"Write-up PDF, page 11","caution":"Food safety depends on clean handling, suitable storage and absence of spoilage. The source does not provide validated shelf-life testing."},
    {"id":"biofuel-briquettes","name":"Parthenium & Cow-Dung Biofuel Briquettes","pa":"ਗਾਜਰ ਘਾਹ ਅਤੇ ਗੋਬਰ ਤੋਂ ਬਾਇਓਫਿਊਲ ਬ੍ਰਿਕੇਟ","raw":"Parthenium biomass, cow dung and other plant residues","output":"Compressed biomass briquettes","summary":"The project proposes converting selected biomass residues into compact fuel briquettes.","steps":["Collect and prepare the biomass safely","Mix the biomass with cow dung and other stated materials","Add water to form a workable mixture","Shape or press into briquettes","Dry thoroughly before evaluation"],"science":"The source discusses cellulose, hemicellulose, lignin and calorific value, and includes a comparison with other fuels.","page":"Write-up PDF, page 12","caution":"Parthenium can cause allergic reactions. Do not handle flowering material without appropriate protection. Briquettes must be fully dried and tested in a safe, ventilated setting."},
    {"id":"aak-herbal-oil","name":"Aak Herbal Oil Demonstration","pa":"ਅੱਕ ਤੋਂ ਹਰਬਲ ਤੇਲ","raw":"Aak (Calotropis gigantea) leaves and oil","output":"Herbal oil demonstration","summary":"The write-up describes a leaf-infused oil preparation and lists additional ingredients used in its demonstration.","steps":["Select and clean the leaves","Crush the leaves","Warm the plant material in oil with the listed ingredients","Allow the mixture to cool","Filter and store in a labelled container"],"science":"The source refers to flavonoids, terpenoids and other compounds in the plant as part of its proposed rationale.","page":"Write-up PDF, page 13","caution":"Calotropis latex and plant parts can be toxic and irritating. This preparation must not be used as a treatment or applied to skin without qualified safety review."},
    {"id":"chhoti-dudhi","name":"Chhoti Dudhi Herbal Preparation","pa":"ਛੋਟੀ ਦੁੱਧੀ ਦੀ ਹਰਬਲ ਤਿਆਰੀ","raw":"Chhoti Dudhi (Euphorbia thymifolia)","output":"Herbal infusion demonstration","summary":"The project describes a traditional preparation using the plant, followed by straining and serving as an educational demonstration.","steps":["Identify the plant correctly","Wash the plant material","Boil in water as described","Strain the liquid","Document the preparation and observations"],"science":"The source discusses flavonoids, tannins and antimicrobial compounds as background research.","page":"Write-up PDF, page 13","caution":"Euphorbia species may contain irritating latex. Do not ingest or use medicinally based on this project demonstration; confirm identification and safety with a qualified expert."},
]

# ---------- Sidebar ----------
with st.sidebar:
    st.markdown("## 🌿 FROM WEEDS\n### TO WEALTH")
    st.caption("BOTANICAL RESEARCH • 2026")
    lang = st.radio("Language / ਭਾਸ਼ਾ", ["English", "ਪੰਜਾਬੀ"], horizontal=True)
    t = TEXT[lang]
    page = st.radio("Explore / ਪੜਚੋਲ ਕਰੋ", [
        t["home"], t["about"], t["library"], t["innovations"],
        t["science"], t["impact"], t["documents"]
    ])
    st.markdown("---")
    st.caption("A student-led exploration of sustainable resource use.")
    st.caption("ਵਿਕਾਸ, ਵਿਗਿਆਨ ਅਤੇ ਟਿਕਾਊ ਭਵਿੱਖ ਵੱਲ ਇੱਕ ਕਦਮ।")

# ---------- Helpers ----------
def heading(kicker, title, subtitle=None):
    st.markdown(f'<div class="section-kicker">{kicker}</div>', unsafe_allow_html=True)
    st.title(title)
    if subtitle: st.write(subtitle)

def card(title, body, icon="🌱"):
    st.markdown(f'<div class="soft-card"><div style="font-size:1.55rem">{icon}</div><h3>{title}</h3><div>{body}</div></div>', unsafe_allow_html=True)

def show_pdf_download(filename, label):
    p = ASSETS / "research" / filename
    if p.exists():
        with open(p, "rb") as f:
            st.download_button(label, f, file_name=filename, mime="application/pdf", use_container_width=True)
    else:
        st.info(f"{filename} will appear here after you add the original PDF to assets/research/.")

# ---------- Pages ----------
if page == t["home"]:
    st.markdown(f"""
    <div class="hero">
      <div class="eyebrow">BOTANICAL RESEARCH • SUSTAINABLE INNOVATION • 2026</div>
      <h1>From Weeds<br>to Wealth</h1>
      <p>{t["tagline"]}</p>
      <span class="pill">Plant research</span><span class="pill">Circular innovation</span><span class="pill">Rural sustainability</span>
    </div>""", unsafe_allow_html=True)
    st.markdown("### Discover the potential hidden in overlooked plants")
    st.write("A bilingual digital project portal documenting local weed research and exploring how selected plant and agricultural resources can be transformed into useful products.")
    c1,c2,c3,c4 = st.columns(4)
    for col, value, label in [(c1,"40+","Plant research entries"),(c2,"8","Innovation concepts"),(c3,"2","Project source documents"),(c4,"2","Languages")]:
        with col: st.markdown(f'<div class="soft-card"><div class="metric">{value}</div><div class="small-muted">{label}</div></div>',unsafe_allow_html=True)
    st.write("")
    st.markdown("### Explore the portal")
    cols=st.columns(3)
    with cols[0]: card("Weed Research Library","Search local names, botanical names and source-recorded traditional uses.","🔎")
    with cols[1]: card("Innovation Showcase","Explore eight product concepts, their materials, processes and scientific context.","🧪")
    with cols[2]: card("Impact & Sustainability","Understand the project's circular-economy and rural-development themes.","🌾")
    st.markdown("---")
    st.markdown("### Project at a glance")
    st.write("The project connects botanical observation with practical demonstrations: handmade paper from water hyacinth, natural dye exploration using paddy straw, neem-based preparation, herbal and food demonstrations, and biomass briquettes.")
    st.markdown('<div class="warning"><b>Important:</b> This portal documents educational research and traditional-use references. It does not provide medical advice, validated treatment claims, or certified product instructions.</div>',unsafe_allow_html=True)

elif page == t["about"]:
    heading("THE PROJECT", "Project Overview" if lang=="English" else "ਪ੍ਰੋਜੈਕਟ ਬਾਰੇ",
            "From local plant knowledge to practical sustainability demonstrations.")
    st.markdown("### Vision")
    st.write("To explore overlooked plant resources and agricultural residues, document local botanical knowledge, and demonstrate ideas that connect science, sustainability and community-level innovation.")
    a,b=st.columns(2)
    with a: card("Problem context","Some plants and biomass resources are often treated as unwanted growth or waste. The project explores whether selected materials can be studied and repurposed responsibly.","🌿")
    with b: card("Project approach","Observe and document plants, review traditional references, select practical concepts, demonstrate processes and communicate scientific context and limitations.","🔬")
    st.markdown("### Objectives")
    for x in ["Document local and scientific plant names with source photographs and recorded uses.","Explore selected plant-based product and biomass-conversion concepts.","Explain the scientific ideas referenced in the project write-up.","Highlight safety, evidence limitations and responsible resource use.","Present the work in an accessible English–Punjabi digital format."]:
        st.markdown(f"- {x}")
    st.markdown("### Methodology")
    st.info("Observation & documentation → literature / traditional-use review → material selection → demonstration process → documentation of outcomes → reflection on safety and sustainability.")

elif page == t["library"]:
    heading("BOTANICAL INDEX", "Weed Research Library" if lang=="English" else "ਜੰਗਲੀ ਬੂਟਿਆਂ ਦੀ ਖੋਜ ਲਾਇਬ੍ਰੇਰੀ",
            "A searchable catalogue based on the supplied weed-research document.")
    csv_path=DATA/"weeds.csv"
    df=pd.read_csv(csv_path) if csv_path.exists() else pd.DataFrame()
    if not df.empty:
        q=st.text_input(t["search"], placeholder="e.g. Bathua, Chenopodium, Rumex…")
        categories=["All entries"]+sorted(df["Category"].dropna().unique().tolist())
        cat=st.selectbox("Filter by category",categories)
        view=df.copy()
        if q: view=view[view.astype(str).apply(lambda col: col.str.contains(q,case=False,na=False)).any(axis=1)]
        if cat!="All entries": view=view[view["Category"]==cat]
        st.caption(f"{len(view)} entries")
        for _,r in view.iterrows():
            local = r.get("Local name","")
            scientific = r.get("Scientific name","")
            with st.expander(f"🌱 {local}  ·  {scientific}"):
                st.markdown(f"**Local name / ਸਥਾਨਕ ਨਾਮ:** {local}")
                st.markdown(f"**Scientific name / ਵਿਗਿਆਨਕ ਨਾਮ:** *{scientific}*")
                st.markdown(f"**{t['traditional']}:**")
                st.write(r.get("Traditional uses (source wording)",""))
                if r.get("Research note","") and str(r.get("Research note",""))!="nan":
                    st.markdown(f"**Research note:** {r.get('Research note')}")
                st.caption("Source: Weeds research PDF. Traditional use is reported as source material, not a verified medical claim.")
        st.download_button("Download research table (CSV)", df.to_csv(index=False).encode("utf-8-sig"), "weeds_research.csv", "text/csv")
    else:
        st.warning("Add data/weeds.csv to populate the research library.")

elif page == t["innovations"]:
    heading("FROM RESOURCE TO PRODUCT", "Innovations & Products" if lang=="English" else "ਨਵੀਨਤਾਵਾਂ ਅਤੇ ਉਤਪਾਦ",
            "Select an innovation to explore its source material, process and scientific context.")
    chosen=st.selectbox("Choose an innovation", [p["name"] for p in PRODUCTS])
    p=next(x for x in PRODUCTS if x["name"]==chosen)
    st.markdown(f"## {p['name']}")
    st.markdown(f"**{p['pa']}**")
    m1,m2=st.columns(2)
    with m1: card("Raw material",p["raw"],"🍃")
    with m2: card("Proposed output",p["output"],"✨")
    st.write(p["summary"])
    st.markdown("### Process journey")
    cols=st.columns(min(3,len(p["steps"])))
    for i,step in enumerate(p["steps"]):
        with cols[i%len(cols)]:
            st.markdown(f'<div class="process"><b>STEP {i+1}</b>{step}</div>',unsafe_allow_html=True)
    st.markdown("### Science behind the concept")
    st.info(p["science"])
    st.markdown("### Safety, testing & limitations")
    st.markdown(f'<div class="warning">{p["caution"]}</div>',unsafe_allow_html=True)
    st.caption(f"Source location: {p['page']}")
    st.markdown("---")
    st.write("**Project documentation checklist**")
    st.checkbox("Photograph the raw material")
    st.checkbox("Photograph each major process stage")
    st.checkbox("Record quantities, time and conditions")
    st.checkbox("Document the final output and observations")

elif page == t["science"]:
    heading("UNDERSTANDING THE PROCESS", "Science Explained" if lang=="English" else "ਵਿਗਿਆਨਕ ਵਿਆਖਿਆ",
            "A plain-language guide to scientific ideas mentioned in the project write-up.")
    topics=[
        ("Plant fibres & paper formation","Cellulose and other plant-wall components are discussed in the water-hyacinth paper section. Fibre preparation, pulp formation, sheet formation and drying are key stages in the demonstration."),
        ("Natural pigments & dyeing","The paddy-straw section discusses natural pigment groups and the extraction of coloured compounds into water before fabric dyeing."),
        ("Azadirachtin in neem","The neem section identifies azadirachtin as a notable neem compound and discusses its relationship to insect feeding and development."),
        ("Osmosis & preservation","The gulkand section describes moisture movement from rose petals in a high-sugar mixture and the role of sugar concentration in preservation."),
        ("Biomass & calorific value","The briquette section discusses plant biomass components and compares the energy value of different fuel types."),
        ("Plant compounds","The project refers to compound groups such as flavonoids, tannins, terpenoids and phenolic compounds in different plant sections.")
    ]
    for title,desc in topics:
        with st.expander(title):
            st.write(desc)
    st.markdown('<div class="warning">These summaries explain concepts as presented in the project material. They are not independent laboratory validation of the products or their effectiveness.</div>',unsafe_allow_html=True)

elif page == t["impact"]:
    heading("BEYOND THE PRODUCT", "Environmental & Rural Impact" if lang=="English" else "ਵਾਤਾਵਰਣ ਅਤੇ ਪੇਂਡੂ ਪ੍ਰਭਾਵ",
            "The project's wider themes: resource recovery, local skills and responsible innovation.")
    cols=st.columns(3)
    with cols[0]: card("Resource recovery","Explore ways to give selected plant biomass and agricultural residues a potential second use.","♻️")
    with cols[1]: card("Local entrepreneurship","Small-scale product concepts may offer learning opportunities around making, packaging and local enterprise.","🏡")
    with cols[2]: card("Environmental awareness","The project encourages observation of invasive or overlooked plants and discussion of responsible management.","🌍")
    st.markdown("### Potential impact pathways")
    st.markdown("""
    - **Circular use of resources:** investigate whether locally available biomass can become a useful input.
    - **Skills and learning:** practise plant identification, safe processing, documentation and product design.
    - **Community engagement:** communicate local knowledge alongside scientific questions and evidence gaps.
    - **Responsible innovation:** assess safety, ecological impact, feasibility and product quality before scaling.
    """)
    st.markdown('<div class="warning"><b>Measure, do not assume:</b> Avoid publishing numerical claims about waste reduced, income generated, emissions avoided or jobs created unless the team has measured and documented them.</div>',unsafe_allow_html=True)

elif page == t["documents"]:
    heading("SOURCE MATERIAL", "Research Documents" if lang=="English" else "ਖੋਜ ਦਸਤਾਵੇਜ਼",
            "Original project documents and traceability for the information presented on this portal.")
    st.markdown("### Original documents")
    show_pdf_download("Write up.pdf","Download project write-up (PDF)")
    show_pdf_download("weeds research.pdf","Download weed research (PDF)")
    st.markdown("### Source and interpretation notes")
    st.write("The innovation descriptions are organised from the 13-page project write-up. The weed catalogue is organised from the 5-page weed-research table.")
    st.write("Some source entries contain traditional-use statements, duplicate or variant plant names, and safety qualifications. The portal retains a cautious framing and does not treat traditional-use references as clinical proof.")
    st.markdown("### Suggested additions before final exhibition")
    for item in ["Team members and guide / mentor details","School / institution name and logo","Photographs of your actual experiments and final products","Bibliography with full source details","Measured results, observations and limitations","Credits for photographs and illustrations"]:
        st.markdown(f"- {item}")

st.markdown("---")
st.markdown("<div style='text-align:center;color:#718074;font-size:.8rem'>FROM WEEDS TO WEALTH · BOTANICAL RESEARCH & SUSTAINABLE INNOVATION · 2026<br>Educational project portal · English / ਪੰਜਾਬੀ</div>",unsafe_allow_html=True)
