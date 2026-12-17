import streamlit as st
from urllib.parse import quote

# ------------------------------------------------------------
# NOR FAZLIN | GREAT EASTERN TAKAFUL
# Personal digital profile / landing page
# Run: streamlit run app.py
# ------------------------------------------------------------

st.set_page_config(
    page_title="Nor Fazlin | Takaful Advisor",
    page_icon="🌿",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Edit these details when needed
NAME = "Nor Fazlin"
ROLE = "Takaful Advisor"
COMPANY = "Great Eastern Takaful"
WHATSAPP_NUMBER = "60196557487"  # international format, digits only
INSTAGRAM_URL = "https://www.instagram.com/fzlinismail/"
FACEBOOK_URL = ""  # Add your Facebook profile/page URL here
WHATSAPP_MESSAGE = (
    "Hi Fazlin, saya berminat untuk mengetahui lebih lanjut mengenai "
    "pelan Takaful. Boleh bantu saya?"
)
WHATSAPP_URL = (
    f"https://wa.me/{WHATSAPP_NUMBER}?text={quote(WHATSAPP_MESSAGE)}"
)

# Add/update product names and descriptions only after confirming the
# exact product names and current brochures/benefit schedules with the company.
PRODUCTS = [
    {
        "name": "Medical & Health Protection",
        "description": "Terokai pilihan perlindungan perubatan dan kesihatan yang bersesuaian dengan keperluan anda.",
        "icon": "＋",
    },
    {
        "name": "Life & Family Protection",
        "description": "Rancang perlindungan kewangan untuk membantu menjaga insan tersayang.",
        "icon": "♡",
    },
    {
        "name": "Critical Illness Protection",
        "description": "Ketahui pilihan perlindungan berkaitan penyakit kritikal dan manfaat yang tersedia.",
        "icon": "✚",
    },
    {
        "name": "Child & Education Planning",
        "description": "Mulakan perancangan masa depan anak-anak dengan pilihan yang sesuai.",
        "icon": "☆",
    },
    {
        "name": "Savings & Investment-linked Plans",
        "description": "Bincangkan pilihan pelan berkaitan simpanan atau pelaburan, tertakluk pada terma produk.",
        "icon": "◇",
    },
    {
        "name": "Personalised Takaful Consultation",
        "description": "Dapatkan bantuan untuk memahami pilihan pelan berdasarkan keperluan dan bajet anda.",
        "icon": "☏",
    },
]

# Elegant, responsive styling
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Playfair+Display:wght@500;600;700&display=swap');

    :root {
        --ink: #26352f;
        --muted: #68736c;
        --cream: #f7f4ed;
        --sand: #e9dfcf;
        --gold: #b69a68;
        --red: #a51f35;
        --white: #fffefa;
    }
    .stApp {
        background: linear-gradient(180deg, #f7f4ed 0%, #fffefa 50%, #f4efe5 100%);
        color: var(--ink);
        font-family: 'DM Sans', sans-serif;
    }
    .block-container { max-width: 1120px; padding-top: 1.3rem; padding-bottom: 3rem; }
    h1, h2, h3 { font-family: 'Playfair Display', serif !important; color: var(--ink); }
    p, li, label { color: var(--muted); }
    .topline {
        display:flex; align-items:center; justify-content:space-between;
        gap:1rem; padding: .7rem 0 1.2rem; border-bottom:1px solid #e6ddcf;
    }
    .brand { display:flex; align-items:center; gap:.8rem; }
    .brandmark {
        width:48px;height:48px;border-radius:50%;display:flex;align-items:center;
        justify-content:center;background:#fffefa;border:1px solid #d8c7a7;
        color:#a51f35;font-family:'Playfair Display',serif;font-size:1.1rem;font-weight:700;
    }
    .brandname {font-weight:700;letter-spacing:.08em;color:#26352f;font-size:.88rem;}
    .branddesc {font-size:.68rem;letter-spacing:.13em;color:#8a795e;}
    .eyebrow { color:#987d4f; letter-spacing:.2em; text-transform:uppercase;
               font-size:.72rem; font-weight:700; }
    .hero {
        background:linear-gradient(120deg, rgba(38,53,47,.97), rgba(64,78,67,.94));
        border-radius:26px; padding:clamp(2rem,5vw,4.5rem);
        color:#fffefa; margin:1.7rem 0 2.2rem; position:relative; overflow:hidden;
    }
    .hero h1 {color:#fffefa !important;font-size:clamp(2.3rem,5vw,4.4rem);line-height:1.08;margin:.5rem 0 1rem;}
    .hero p {color:#e8e5dc;max-width:650px;font-size:1.05rem;line-height:1.8;}
    .hero .eyebrow {color:#e2c99c;}
    .hero-note {color:#e2c99c;font-size:.78rem;letter-spacing:.12em;text-transform:uppercase;margin-top:1.5rem;}
    .section-kicker {color:#a1875d;letter-spacing:.18em;text-transform:uppercase;font-size:.7rem;font-weight:700;}
    .section-title {font-family:'Playfair Display',serif;font-size:2rem;color:#26352f;margin:.2rem 0 .6rem;}
    .intro {max-width:760px;line-height:1.8;color:#68736c;}
    .product-card {
        height:100%; background:rgba(255,254,250,.9); border:1px solid #e7dfd1;
        border-radius:18px; padding:1.35rem; box-shadow:0 8px 25px rgba(50,45,35,.035);
    }
    .product-icon {width:42px;height:42px;border-radius:14px;background:#f1eadc;color:#9b8052;
                   display:flex;align-items:center;justify-content:center;font-size:1.35rem;margin-bottom:1rem;}
    .product-card h3 {font-family:'Playfair Display',serif;font-size:1.25rem;margin:0 0 .55rem;}
    .product-card p {font-size:.91rem;line-height:1.65;margin:0;}
    .soft-panel {background:#f1eadc;border:1px solid #e4d8c5;border-radius:20px;padding:1.5rem;}
    .contact-panel {background:#26352f;border-radius:22px;padding:2rem;color:#fffefa;}
    .contact-panel h2 {color:#fffefa !important;}
    .contact-panel p {color:#e6e5dc;}
    .fineprint {font-size:.74rem;color:#85877f;line-height:1.6;}
    a.cta {
        display:inline-block;background:#b69a68;color:#fffefa !important;text-decoration:none;
        padding:.85rem 1.25rem;border-radius:999px;font-weight:700;margin:.4rem .35rem .2rem 0;
    }
    a.cta:hover {background:#9f8353;}
    a.cta-light {background:#fffefa;color:#26352f !important;}
    .footer {border-top:1px solid #e6ddcf;padding-top:1.2rem;margin-top:2.5rem;color:#85877f;font-size:.8rem;}
    @media (max-width:640px) {
        .topline {align-items:flex-start; flex-direction:column;}
        .hero {border-radius:18px;}
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# Header
st.markdown(
    f"""
    <div class="topline">
      <div class="brand">
        <div class="brandmark">NF</div>
        <div>
          <div class="brandname">NOR FAZLIN</div>
          <div class="branddesc">TAKAFUL ADVISOR</div>
        </div>
      </div>
      <div style="font-size:.78rem;color:#8a795e;letter-spacing:.08em;">
        {COMPANY.upper()}
      </div>
    </div>
    """,
    unsafe_allow_html=True,
)

# Hero
st.markdown(
    f"""
    <section class="hero">
      <div class="eyebrow">Your trusted Takaful partner</div>
      <h1>Protect what<br>matters most.</h1>
      <p>
        Salam, saya <strong>Nor Fazlin</strong>, Takaful Advisor bersama
        {COMPANY}. Saya sedia membantu anda memahami pilihan perlindungan
        untuk diri sendiri dan keluarga dengan penerangan yang jelas dan mesra.
      </p>
      <div class="hero-note">Care · Protection · Peace of mind</div>
    </section>
    """,
    unsafe_allow_html=True,
)

# About
st.markdown('<div class="section-kicker">A little introduction</div>', unsafe_allow_html=True)
st.markdown('<div class="section-title">Hello, I’m Nor Fazlin.</div>', unsafe_allow_html=True)
st.markdown(
    """
    <p class="intro">
      Saya percaya perancangan perlindungan bermula dengan memahami keperluan
      setiap individu dan keluarga. Di sini, anda boleh mengenali pilihan
      Takaful, mendapatkan penerangan awal dan menghubungi saya untuk
      perbincangan secara peribadi.
    </p>
    """,
    unsafe_allow_html=True,
)

st.write("")
left, right = st.columns([1, 1], gap="large")
with left:
    st.markdown(
        """
        <div class="soft-panel">
          <div class="section-kicker">My approach</div>
          <h3 style="font-family:'Playfair Display',serif;margin:.35rem 0 .7rem;color:#26352f;">
            Clear guidance, personal service.
          </h3>
          <p style="line-height:1.75;margin:0;color:#68736c;">
            Saya akan membantu anda memahami manfaat, sumbangan, had,
            pengecualian dan terma sijil sebelum membuat keputusan.
          </p>
        </div>
        """,
        unsafe_allow_html=True,
    )
with right:
    st.markdown(
        """
        <div class="soft-panel">
          <div class="section-kicker">What you can do here</div>
          <h3 style="font-family:'Playfair Display',serif;margin:.35rem 0 .7rem;color:#26352f;">
            Explore at your own pace.
          </h3>
          <p style="line-height:1.75;margin:0;color:#68736c;">
            Lihat kategori perlindungan, baca soalan lazim dan hubungi saya
            apabila anda bersedia untuk mendapatkan penerangan atau quotation.
          </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

st.write("")
st.markdown('<div class="section-kicker">Explore the options</div>', unsafe_allow_html=True)
st.markdown('<div class="section-title">Takaful solutions</div>', unsafe_allow_html=True)
st.markdown(
    '<p class="intro">Antara kategori yang boleh kita bincangkan. Ketersediaan, manfaat dan kelayakan tertakluk pada produk serta terma rasmi Great Eastern Takaful.</p>',
    unsafe_allow_html=True,
)

cols = st.columns(3, gap="medium")
for index, product in enumerate(PRODUCTS):
    with cols[index % 3]:
        st.markdown(
            f"""
            <div class="product-card">
              <div class="product-icon">{product["icon"]}</div>
              <h3>{product["name"]}</h3>
              <p>{product["description"]}</p>
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.write("")

# Why work with me
st.markdown('<div class="section-kicker">The experience</div>', unsafe_allow_html=True)
st.markdown('<div class="section-title">Why speak with me?</div>', unsafe_allow_html=True)
c1, c2, c3 = st.columns(3)
with c1:
    st.markdown("**01 · Personal consultation**")
    st.caption("Perbincangan berdasarkan keperluan dan kemampuan anda.")
with c2:
    st.markdown("**02 · Clear explanation**")
    st.caption("Penerangan tentang manfaat, had, pengecualian dan terma.")
with c3:
    st.markdown("**03 · Application guidance**")
    st.caption("Bantuan sepanjang proses pertanyaan dan permohonan.")

# FAQ
st.markdown('<div class="section-kicker">Good to know</div>', unsafe_allow_html=True)
st.markdown('<div class="section-title">Frequently asked questions</div>', unsafe_allow_html=True)
with st.expander("Bagaimana saya boleh mendapatkan quotation?"):
    st.write("Klik butang WhatsApp dan kongsikan keperluan asas anda. Saya akan hubungi anda untuk mendapatkan maklumat yang diperlukan.")
with st.expander("Adakah semua permohonan akan diluluskan?"):
    st.write("Kelulusan tertakluk pada penilaian underwriting, maklumat permohonan, syarat kelayakan dan terma produk.")
with st.expander("Di mana saya boleh semak manfaat dan terma penuh?"):
    st.write("Saya boleh kongsikan Product Disclosure Sheet, ilustrasi manfaat dan dokumen rasmi yang berkaitan untuk produk yang dibincangkan.")
with st.expander("Adakah quotation bermaksud saya sudah dilindungi?"):
    st.write("Tidak. Perlindungan hanya bermula mengikut syarat pengeluaran dan tarikh kuat kuasa sijil yang disahkan oleh pengendali Takaful.")

# Contact section
st.markdown("")
st.markdown(
    f"""
    <div class="contact-panel">
      <div class="eyebrow">Let’s talk</div>
      <h2 style="font-size:2rem;margin:.4rem 0 .5rem;">Let’s plan your protection.</h2>
      <p>Hubungi saya untuk bertanya, mendapatkan penerangan atau meminta quotation.</p>
      <a class="cta" href="{WHATSAPP_URL}" target="_blank">☏ &nbsp; Contact me on WhatsApp</a>
      <a class="cta cta-light" href="{INSTAGRAM_URL}" target="_blank">◎ &nbsp; Instagram</a>
    </div>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    f"""
    <div class="footer">
      <strong>{NAME}</strong> · {ROLE} · {COMPANY}<br>
      WhatsApp: +60 19-655 7487 · Instagram: @fzlinismail<br><br>
      <span class="fineprint">
        Maklumat di halaman ini adalah untuk pengenalan dan penerangan umum sahaja,
        bukan tawaran atau kontrak Takaful. Manfaat, sumbangan, kelayakan,
        pengecualian dan terma adalah tertakluk pada dokumen rasmi produk serta
        kelulusan Great Eastern Takaful. Sila rujuk Product Disclosure Sheet dan
        dokumen sijil yang berkenaan. Logo rasmi syarikat boleh ditambah selepas
        mendapatkan fail logo yang diluluskan untuk kegunaan ejen.
      </span>
    </div>
    """,
    unsafe_allow_html=True,
)

# Small editable note in the app for the owner
with st.expander("Owner note — perkara yang boleh dikemaskini"):
    st.write(
        "Edit pembolehubah PRODUCTS, FACEBOOK_URL, nama kategori produk dan teks "
        "profil di bahagian atas fail app.py. Sebelum publish, semak semua nama "
        "produk, manfaat dan bahan pemasaran dengan dokumen rasmi Great Eastern Takaful."
    )
