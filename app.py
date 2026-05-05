# =============================================================
#  Cryptography & Network Security — Algorithm Playground
#  A Streamlit app to encrypt / decrypt .txt files using
#  Caesar Cipher and RSA (educational implementation).
#
#  Run with:  streamlit run app.py
# =============================================================

import io
import streamlit as st

from algorithms import caesar, rsa_cipher

# ------------------------------------------------------------------
# PAGE CONFIG  (must be first Streamlit call)
# ------------------------------------------------------------------
st.set_page_config(
    page_title="CryptoPlayground",
    page_icon="🔐",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ------------------------------------------------------------------
# CUSTOM CSS  — dark terminal / matrix aesthetic
# ------------------------------------------------------------------
st.markdown("""
<style>
    /* ── Google Fonts ── */
    @import url('https://fonts.googleapis.com/css2?family=Share+Tech+Mono&family=Orbitron:wght@700&display=swap');

    /* ── Root palette ── */
    :root {
        --bg:       #0d0f14;
        --surface:  #141720;
        --card:     #1a1e2e;
        --border:   #2a3050;
        --green:    #00ff9d;
        --cyan:     #00cfff;
        --red:      #ff4f6d;
        --text:     #c8d0e8;
        --muted:    #5a6480;
        --mono:     'Share Tech Mono', monospace;
        --display:  'Orbitron', sans-serif;
    }

    /* ── Global ── */
    html, body, [class*="css"] {
        background-color: var(--bg) !important;
        color: var(--text) !important;
        font-family: var(--mono) !important;
    }

    /* ── Sidebar ── */
    section[data-testid="stSidebar"] {
        background-color: var(--surface) !important;
        border-right: 1px solid var(--border);
    }

    /* ── Sidebar headings ── */
    .sidebar-title {
        font-family: var(--display);
        font-size: 1.3rem;
        color: var(--green);
        letter-spacing: 2px;
        text-align: center;
        padding: 1rem 0 0.5rem;
        text-shadow: 0 0 12px #00ff9d88;
    }

    /* ── Main heading ── */
    .main-title {
        font-family: var(--display);
        font-size: 2rem;
        color: var(--cyan);
        letter-spacing: 3px;
        text-shadow: 0 0 20px #00cfff66;
        margin-bottom: 0.25rem;
    }
    .main-sub {
        color: var(--muted);
        font-size: 0.85rem;
        margin-bottom: 2rem;
        letter-spacing: 1px;
    }

    /* ── Cards ── */
    .info-card {
        background: var(--card);
        border: 1px solid var(--border);
        border-left: 3px solid var(--green);
        border-radius: 6px;
        padding: 1rem 1.25rem;
        margin-bottom: 1.25rem;
    }
    .info-card h4 {
        color: var(--green);
        margin: 0 0 0.5rem;
        font-family: var(--display);
        font-size: 0.85rem;
        letter-spacing: 1px;
    }
    .info-card p, .info-card li {
        color: var(--text);
        font-size: 0.82rem;
        line-height: 1.6;
        margin: 0;
    }

    /* ── Key display box ── */
    .key-box {
        background: #0a0c10;
        border: 1px solid var(--border);
        border-left: 3px solid var(--cyan);
        border-radius: 4px;
        padding: 0.75rem 1rem;
        font-size: 0.78rem;
        color: var(--cyan);
        word-break: break-all;
        margin: 0.5rem 0;
    }

    /* ── Output textarea ── */
    .output-box {
        background: #0a0c10;
        border: 1px solid var(--border);
        border-radius: 6px;
        padding: 1rem;
        font-family: var(--mono);
        font-size: 0.8rem;
        color: var(--green);
        min-height: 160px;
        white-space: pre-wrap;
        word-break: break-all;
        overflow-y: auto;
        max-height: 320px;
    }

    /* ── Streamlit widgets overrides ── */
    .stTextInput > div > div > input,
    .stNumberInput > div > div > input,
    .stTextArea > div > div > textarea {
        background-color: #0a0c10 !important;
        color: var(--green) !important;
        border: 1px solid var(--border) !important;
        font-family: var(--mono) !important;
    }
    .stButton > button {
        background: transparent !important;
        border: 1px solid var(--green) !important;
        color: var(--green) !important;
        font-family: var(--mono) !important;
        letter-spacing: 1px;
        transition: all 0.2s;
    }
    .stButton > button:hover {
        background: var(--green) !important;
        color: #000 !important;
    }
    .stDownloadButton > button {
        background: var(--green) !important;
        color: #000 !important;
        font-family: var(--display) !important;
        font-weight: bold;
        letter-spacing: 1px;
        border: none !important;
    }
    .stRadio > label { color: var(--text) !important; }
    .stNumberInput label,
    .stTextInput label,
    .stFileUploader label { color: var(--muted) !important; font-size: 0.8rem !important; }

    /* ── Dividers ── */
    hr { border-color: var(--border) !important; }

    /* ── Alerts ── */
    .stAlert { background: var(--card) !important; border: 1px solid var(--border) !important; }

    /* ── Badge ── */
    .badge {
        display: inline-block;
        padding: 2px 10px;
        border-radius: 20px;
        font-size: 0.7rem;
        letter-spacing: 1px;
        font-family: var(--mono);
        margin-left: 6px;
    }
    .badge-green { background: #00ff9d22; border: 1px solid var(--green); color: var(--green); }
    .badge-cyan  { background: #00cfff22; border: 1px solid var(--cyan);  color: var(--cyan);  }
    .badge-red   { background: #ff4f6d22; border: 1px solid var(--red);   color: var(--red);   }

    /* ── Section label ── */
    .section-label {
        color: var(--muted);
        font-size: 0.72rem;
        letter-spacing: 2px;
        text-transform: uppercase;
        margin-bottom: 0.5rem;
    }
</style>
""", unsafe_allow_html=True)


# ------------------------------------------------------------------
# SIDEBAR
# ------------------------------------------------------------------
with st.sidebar:
    st.markdown('<div class="sidebar-title">🔐 CRYPTO<br>PLAYGROUND</div>', unsafe_allow_html=True)
    st.markdown("---")

    st.markdown('<p class="section-label">① Select Algorithm</p>', unsafe_allow_html=True)
    algorithm = st.radio(
        label="algorithm",
        options=["Caesar Cipher", "RSA"],
        label_visibility="collapsed",
    )

    st.markdown("---")

    # ── Algorithm info cards ──
    if algorithm == "Caesar Cipher":
        st.markdown("""
        <div class="info-card">
            <h4>CAESAR CIPHER</h4>
            <p>
                A substitution cipher where each letter is shifted
                by a fixed number of positions in the alphabet.<br><br>
                <b>Type:</b> Symmetric (same key to encrypt & decrypt)<br>
                <b>Key:</b> Shift value (0–25)<br>
                <b>Security:</b> Very weak — only 26 possible keys
            </p>
        </div>
        """, unsafe_allow_html=True)

        st.markdown('<p class="section-label">② Configure Key</p>', unsafe_allow_html=True)
        shift = st.number_input(
            "Shift Value (0–25)",
            min_value=0, max_value=25,
            value=13,                 # ROT-13 is the default — classic!
            step=1,
        )

    else:  # RSA
        st.markdown("""
        <div class="info-card">
            <h4>RSA</h4>
            <p>
                An asymmetric cipher using a public/private key pair
                based on the difficulty of factoring large numbers.<br><br>
                <b>Type:</b> Asymmetric<br>
                <b>Public key:</b> (e, n) — share freely<br>
                <b>Private key:</b> (d, n) — keep secret<br>
                <b>This demo:</b> Educational small primes
            </p>
        </div>
        """, unsafe_allow_html=True)

        st.markdown('<p class="section-label">② Key Generation</p>', unsafe_allow_html=True)
        use_seed = st.checkbox("Use fixed seed (reproducible keys)", value=False)
        seed_val = None
        if use_seed:
            seed_val = st.number_input("Seed", value=42, step=1)

        if st.button("🔑  Generate New Keys"):
            # Store keys in session state so they persist across reruns
            keys = rsa_cipher.generate_keys(seed=int(seed_val) if use_seed else None)
            st.session_state["rsa_keys"] = keys

        # Auto-generate keys on first load
        if "rsa_keys" not in st.session_state:
            st.session_state["rsa_keys"] = rsa_cipher.generate_keys(
                seed=int(seed_val) if use_seed else None
            )

        keys = st.session_state["rsa_keys"]
        e, n = keys["public_key"]
        d, _  = keys["private_key"]

        st.markdown(f'<div class="key-box">🔓 PUBLIC  KEY<br>e = {e}<br>n = {n}</div>', unsafe_allow_html=True)
        st.markdown(f'<div class="key-box">🔒 PRIVATE KEY<br>d = {d}<br>n = {n}</div>', unsafe_allow_html=True)
        st.markdown(f"""
        <div class="key-box" style="font-size:0.72rem; color: var(--muted);">
            p = {keys['p']} &nbsp;|&nbsp; q = {keys['q']}<br>
            φ(n) = {keys['phi']}
        </div>
        """, unsafe_allow_html=True)

    st.markdown("---")
    st.markdown('<p class="section-label">③ Mode</p>', unsafe_allow_html=True)
    mode = st.radio(
        label="mode",
        options=["Encrypt", "Decrypt"],
        label_visibility="collapsed",
    )


# ------------------------------------------------------------------
# MAIN PANEL
# ------------------------------------------------------------------
st.markdown(f'<div class="main-title">CRYPTO PLAYGROUND</div>', unsafe_allow_html=True)
st.markdown(
    f'<div class="main-sub">'
    f'Algorithm: <span style="color:#00ff9d">{algorithm}</span>'
    f'&nbsp;&nbsp;|&nbsp;&nbsp;'
    f'Mode: <span style="color:#00cfff">{mode}</span>'
    f'</div>',
    unsafe_allow_html=True,
)

col_upload, col_output = st.columns([1, 1], gap="large")

# ── LEFT: Upload ──
with col_upload:
    st.markdown('<p class="section-label">Upload .txt File</p>', unsafe_allow_html=True)
    uploaded_file = st.file_uploader(
        label="txt upload",
        type=["txt"],
        label_visibility="collapsed",
        help="Only plain-text (.txt) files are supported.",
    )

    input_text = ""
    if uploaded_file is not None:
        try:
            input_text = uploaded_file.read().decode("utf-8")
        except UnicodeDecodeError:
            st.error("❌ Could not decode file. Please upload a UTF-8 encoded .txt file.")
            input_text = ""

        if input_text:
            st.markdown('<p class="section-label">Input Preview</p>', unsafe_allow_html=True)
            preview = input_text[:500] + ("…" if len(input_text) > 500 else "")
            st.markdown(f'<div class="output-box">{preview}</div>', unsafe_allow_html=True)
            st.caption(f"📄 {len(input_text)} characters  |  {uploaded_file.name}")


# ── RIGHT: Output ──
with col_output:
    st.markdown('<p class="section-label">Output</p>', unsafe_allow_html=True)

    output_text = ""
    error_msg   = ""

    if input_text:
        try:
            # ── CAESAR ──
            if algorithm == "Caesar Cipher":
                if mode == "Encrypt":
                    output_text = caesar.encrypt(input_text, shift)
                else:
                    output_text = caesar.decrypt(input_text, shift)

            # ── RSA ──
            else:
                keys = st.session_state["rsa_keys"]
                if mode == "Encrypt":
                    output_text = rsa_cipher.encrypt(input_text, keys["public_key"])
                else:
                    output_text = rsa_cipher.decrypt(input_text, keys["private_key"])

        except ValueError as ve:
            error_msg = str(ve)
        except Exception as ex:
            error_msg = f"Unexpected error: {ex}"

    # Display result or placeholder
    if error_msg:
        st.error(f"❌ {error_msg}")
    elif output_text:
        preview_out = output_text[:800] + ("…" if len(output_text) > 800 else "")
        st.markdown(f'<div class="output-box">{preview_out}</div>', unsafe_allow_html=True)
        st.caption(f"📄 {len(output_text)} characters")

        # ── Download button ──
        st.markdown("<br>", unsafe_allow_html=True)
        algo_tag   = "caesar" if algorithm == "Caesar Cipher" else "rsa"
        mode_tag   = "enc" if mode == "Encrypt" else "dec"
        output_name = f"{uploaded_file.name.replace('.txt','')}_{algo_tag}_{mode_tag}.txt"

        st.download_button(
            label=f"⬇  Download  {output_name}",
            data=output_text.encode("utf-8"),
            file_name=output_name,
            mime="text/plain",
        )
    else:
        st.markdown(
            '<div class="output-box" style="color:var(--muted); display:flex; '
            'align-items:center; justify-content:center; font-size:0.85rem;">'
            'Upload a file to see output here…</div>',
            unsafe_allow_html=True,
        )


# ------------------------------------------------------------------
# BOTTOM: How-it-works explainer (educational)
# ------------------------------------------------------------------
st.markdown("---")
st.markdown('<p class="section-label">How It Works</p>', unsafe_allow_html=True)

if algorithm == "Caesar Cipher":
    c1, c2, c3 = st.columns(3)
    with c1:
        st.markdown(f"""
        <div class="info-card">
            <h4>STEP 1 — INPUT</h4>
            <p>Read each character in the plaintext.</p>
        </div>""", unsafe_allow_html=True)
    with c2:
        st.markdown(f"""
        <div class="info-card">
            <h4>STEP 2 — SHIFT</h4>
            <p>For each letter, apply:<br>
            <code>C = (M + key) mod 26</code><br>
            Non-letters are unchanged.</p>
        </div>""", unsafe_allow_html=True)
    with c3:
        st.markdown(f"""
        <div class="info-card">
            <h4>STEP 3 — OUTPUT</h4>
            <p>Reassemble the shifted characters into the ciphertext string.</p>
        </div>""", unsafe_allow_html=True)
else:
    c1, c2, c3, c4 = st.columns(4)
    with c1:
        st.markdown("""
        <div class="info-card">
            <h4>STEP 1 — KEY GEN</h4>
            <p>Pick primes <b>p</b>, <b>q</b>.<br>
            n = p×q<br>
            φ(n) = (p−1)(q−1)</p>
        </div>""", unsafe_allow_html=True)
    with c2:
        st.markdown("""
        <div class="info-card">
            <h4>STEP 2 — PUBLIC KEY</h4>
            <p>Choose <b>e</b> where<br>
            gcd(e, φ(n)) = 1<br>
            Public key = (e, n)</p>
        </div>""", unsafe_allow_html=True)
    with c3:
        st.markdown("""
        <div class="info-card">
            <h4>STEP 3 — PRIVATE KEY</h4>
            <p>Compute <b>d</b> such that<br>
            (e × d) mod φ(n) = 1<br>
            Private key = (d, n)</p>
        </div>""", unsafe_allow_html=True)
    with c4:
        st.markdown("""
        <div class="info-card">
            <h4>STEP 4 — ENCRYPT</h4>
            <p>For each char ASCII <b>M</b>:<br>
            C = M<sup>e</sup> mod n<br>
            Decrypt: M = C<sup>d</sup> mod n</p>
        </div>""", unsafe_allow_html=True)

st.markdown(
    '<p style="color: var(--muted); font-size:0.72rem; text-align:center; margin-top:2rem;">'
    'Cryptography & Network Security — Educational Prototype &nbsp;·&nbsp; Built with Streamlit'
    '</p>',
    unsafe_allow_html=True,
)