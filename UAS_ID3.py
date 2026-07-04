# ==============================================================
# DECISION TREE ID3 - STREAMLIT WEB APPLICATION
# ==============================================================
# Cara menjalankan:
#   pip install streamlit pandas graphviz
#   streamlit run decision_tree_id3.py
# ==============================================================

import streamlit as st
import pandas as pd
import math
import io
import base64
import os
from collections import Counter

# ─── PAGE CONFIG ──────────────────────────────────────────────
st.set_page_config(
    page_title="Decision Tree ID3",
    page_icon="🌳",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─── CUSTOM CSS ───────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;600&family=Sora:wght@300;400;600;700&display=swap');

/* ── Root variables (Tema Warna Hijau Muda & Putih Bersih) ── */
:root {
    --bg:        #f8fafc; /* Putih Terang Kebiruan / Slate Light */
    --surface:   #ffffff; /* Putih Bersih Murni */
    --card:      #ffffff; /* Putih untuk Kartu */
    --border:    #e2e8f0; /* Batas Elemen Abu-abu Lembut */
    --accent:    #10b981; /* Hijau Emerald Utama */
    --accent2:   #34d399; /* Hijau Muda Segar */
    --accent3:   #f43f5e; /* Warna alternatif/aksen minor (Merah) */
    --text:      #0f172a; /* Teks Utama Gelap (Slate 900) */
    --muted:     #64748b; /* Teks Redup / Abu-abu (Slate 500) */
    --mono:      'JetBrains Mono', monospace;
    --sans:      'Sora', sans-serif;
}

/* ── Global reset ── */
html, body, [class*="css"] {
    font-family: var(--sans) !important;
    color: var(--text) !important;
    background: var(--bg) !important;
}

/* ── Main background ── */
.stApp {
    background: var(--bg) !important;
}

/* ── Sidebar ── */
[data-testid="stSidebar"] {
    background: var(--surface) !important;
    border-right: 1px solid var(--border) !important;
}
[data-testid="stSidebar"] * { color: var(--text) !important; }

/* ── Section header ── */
.section-header {
    display: flex;
    align-items: center;
    gap: 10px;
    padding: 10px 0 6px;
    border-bottom: 1px solid var(--border);
    margin-bottom: 18px;
}
.section-header h3 {
    font-size: 1rem;
    font-weight: 600;
    letter-spacing: .04em;
    text-transform: uppercase;
    color: var(--accent) !important;
    margin: 0 !important;
}
.section-num {
    background: var(--accent);
    color: #ffffff !important;
    font-family: var(--mono);
    font-size: .7rem;
    font-weight: 700;
    padding: 2px 7px;
    border-radius: 4px;
}

/* ── Metric cards ── */
.metric-row { display: flex; gap: 14px; flex-wrap: wrap; margin-bottom: 18px; }
.metric-card {
    flex: 1;
    min-width: 130px;
    background: var(--card);
    border: 1px solid var(--border);
    border-radius: 10px;
    padding: 16px 18px;
    position: relative;
    overflow: hidden;
    box-shadow: 0 1px 3px rgba(0,0,0,0.05);
}
.metric-card::before {
    content: '';
    position: absolute;
    top: 0; left: 0; right: 0;
    height: 4px;
    background: linear-gradient(90deg, var(--accent), var(--accent2));
    border-radius: 10px 10px 0 0;
}
.metric-label {
    font-size: .72rem;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: .06em;
    color: var(--muted) !important;
    margin-bottom: 6px;
}
.metric-value {
    font-family: var(--mono);
    font-size: 1.45rem;
    font-weight: 600;
    color: var(--text) !important;
}
.metric-sub {
    font-size: .72rem;
    color: var(--muted) !important;
    margin-top: 3px;
}

/* ── Info badge ── */
.badge {
    display: inline-block;
    padding: 2px 10px;
    border-radius: 20px;
    font-size: .75rem;
    font-weight: 600;
    font-family: var(--mono);
    background: rgba(16,185,129,.1);
    color: var(--accent) !important;
    border: 1px solid rgba(16,185,129,.2);
    margin: 2px 3px;
}
.badge-green {
    background: rgba(52,211,153,.15);
    color: #059669 !important;
    border-color: rgba(52,211,153,.3);
}
.badge-red {
    background: rgba(244,63,94,.1);
    color: var(--accent3) !important;
    border-color: rgba(244,63,94,.2);
}

/* ── Gain table ── */
.gain-row {
    display: flex;
    align-items: center;
    gap: 12px;
    padding: 10px 14px;
    background: var(--card);
    border: 1px solid var(--border);
    border-radius: 8px;
    margin-bottom: 8px;
    transition: border-color .2s;
}
.gain-row.best { border-color: var(--accent2); background: rgba(52,211,153,.08); }
.gain-row:hover { border-color: var(--accent); }
.gain-label { font-weight: 600; flex: 1; font-size: .9rem; }
.gain-bar-wrap { flex: 2; background: #f1f5f9; border-radius: 4px; height: 8px; }
.gain-bar { height: 8px; border-radius: 4px; background: linear-gradient(90deg, var(--accent), var(--accent2)); }
.gain-val { font-family: var(--mono); font-size: .85rem; color: var(--accent) !important; width: 70px; text-align: right; }
.best-tag { font-size: .65rem; background: var(--accent); color: #ffffff !important; padding: 1px 7px; border-radius: 10px; font-weight: 700; }

/* ── Rule box ── */
.rule-box {
    background: var(--card);
    border: 1px solid var(--border);
    border-left: 4px solid var(--accent);
    border-radius: 8px;
    padding: 12px 16px;
    font-family: var(--mono);
    font-size: .82rem;
    margin-bottom: 8px;
    line-height: 1.7;
    color: var(--text) !important;
    box-shadow: 0 1px 2px rgba(0,0,0,0.02);
}
.rule-box .kw { color: var(--accent3) !important; font-weight: 600; }
.rule-box .val { color: #047857 !important; font-weight: 600; }
.rule-box .then { color: var(--accent) !important; font-weight: 600; }

/* ── Result card ── */
.result-card {
    background: linear-gradient(135deg, rgba(52,211,153,.15), rgba(16,185,129,.05));
    border: 1px solid rgba(52,211,153,.4);
    border-radius: 12px;
    padding: 22px 28px;
    text-align: center;
    margin: 16px 0;
}
.result-label { font-size: .8rem; text-transform: uppercase; letter-spacing: .1em; color: var(--muted) !important; margin-bottom: 8px; }
.result-value { font-size: 2rem; font-weight: 700; color: #047857 !important; font-family: var(--mono); }

/* ── Step trace ── */
.trace-step {
    display: flex;
    align-items: flex-start;
    gap: 12px;
    padding: 10px 14px;
    background: var(--card);
    border: 1px solid var(--border);
    border-radius: 8px;
    margin-bottom: 6px;
    font-size: .85rem;
}
.step-num {
    background: var(--accent);
    color: #ffffff !important;
    font-family: var(--mono);
    font-size: .7rem;
    font-weight: 700;
    min-width: 22px;
    height: 22px;
    border-radius: 50%;
    display: flex;
    align-items: center;
    justify-content: center;
    margin-top: 1px;
}
.step-leaf .step-num { background: var(--accent2); }
.step-text { flex: 1; }

/* ── Dataframe override ── */
[data-testid="stDataFrame"] { border-radius: 10px; overflow: hidden; border: 1px solid var(--border); }

/* ── Upload zone ── */
[data-testid="stFileUploader"] {
    background: var(--card) !important;
    border: 1px dashed var(--border) !important;
    border-radius: 10px !important;
    padding: 8px !important;
}

/* ── Buttons ── */
.stButton > button {
    background: var(--accent) !important;
    color: #ffffff !important;
    font-family: var(--sans) !important;
    font-weight: 600 !important;
    border: none !important;
    border-radius: 8px !important;
    padding: 10px 22px !important;
    font-size: .9rem !important;
    letter-spacing: .02em !important;
    transition: background 0.2s, opacity .2s !important;
    box-shadow: 0 2px 4px rgba(16,185,129,0.2);
}
.stButton > button:hover { opacity: .9 !important; background: #059669 !important; }

/* ── Download button ── */
.stDownloadButton > button {
    background: var(--surface) !important;
    color: var(--accent) !important;
    font-weight: 600 !important;
    border: 1px solid var(--accent) !important;
    border-radius: 8px !important;
}
.stDownloadButton > button:hover {
    background: var(--accent) !important;
    color: #ffffff !important;
}

/* ── Tabs ── */
[data-testid="stTabs"] [data-baseweb="tab-list"] {
    background: transparent !important;
    border-bottom: 1px solid var(--border) !important;
    gap: 0 !important;
}
[data-testid="stTabs"] [data-baseweb="tab"] {
    background: transparent !important;
    color: var(--muted) !important;
    font-weight: 600 !important;
    font-size: .85rem !important;
    padding: 10px 20px !important;
    border-bottom: 2px solid transparent !important;
    border-radius: 0 !important;
}
[data-testid="stTabs"] [aria-selected="true"] {
    color: var(--accent) !important;
    border-bottom-color: var(--accent) !important;
    background: transparent !important;
}

/* ── Selectbox / Input ── */
[data-testid="stSelectbox"], [data-testid="stTextInput"] {
    background: var(--card) !important;
}

/* ── Expander ── */
[data-testid="stExpander"] {
    background: var(--card) !important;
    border: 1px solid var(--border) !important;
    border-radius: 10px !important;
    box-shadow: 0 1px 2px rgba(0,0,0,0.02);
}

/* ── Divider ── */
hr { border-color: var(--border) !important; }

/* ── Success / Error banners ── */
.stSuccess { background: rgba(52,211,153,.12) !important; border: 1px solid rgba(52,211,153,.4) !important; border-radius: 8px !important; color: #047857 !important;}
.stError   { background: rgba(244,63,94,.1) !important; border: 1px solid rgba(244,63,94,.3) !important; border-radius: 8px !important; color: #b91c1c !important;}
.stWarning { background: rgba(210,153,34,.1) !important; border: 1px solid rgba(210,153,34,.3) !important; border-radius: 8px !important; }
.stInfo    { background: rgba(16,185,129,.08) !important; border: 1px solid rgba(16,185,129,.2) !important; border-radius: 8px !important; color: #065f46 !important;}

/* ── Entropy badge ── */
.entropy-display {
    font-family: var(--mono);
    font-size: 2.2rem;
    font-weight: 700;
    color: var(--accent) !important;
    text-align: center;
    padding: 20px;
    background: var(--card);
    border: 1px solid var(--border);
    border-radius: 12px;
    letter-spacing: .05em;
    box-shadow: 0 1px 3px rgba(0,0,0,0.02);
}
.entropy-label {
    font-size: .75rem;
    text-transform: uppercase;
    letter-spacing: .1em;
    color: var(--muted) !important;
    text-align: center;
    margin-top: 6px;
    margin-bottom: 16px;
}

/* ── Logo / title ── */
.app-title {
    font-size: 1.5rem;
    font-weight: 700;
    letter-spacing: -.01em;
    color: var(--text) !important;
    margin-bottom: 2px;
}
.app-subtitle {
    font-size: .78rem;
    color: var(--muted) !important;
    font-family: var(--mono);
    letter-spacing: .04em;
}

/* ── Viz image ── */
.viz-container {
    background: var(--card);
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 20px;
    text-align: center;
    overflow-x: auto;
}
</style>
""", unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════
# LOGIKA ID3 (terpisah dari UI)
# ══════════════════════════════════════════════════════════════

class Node:
    """Node pohon keputusan."""
    def __init__(self, feature=None, result=None):
        self.feature  = feature
        self.result   = result
        self.children = {}


def hitung_entropy(data):
    """Hitung entropy dari kolom target."""
    if len(data) == 0:
        return 0.0
    counter = Counter(data)
    total   = len(data)
    return -sum((c / total) * math.log2(c / total) for c in counter.values() if c > 0)


def hitung_gain(df, fitur, target):
    """Hitung information gain sebuah fitur."""
    entropy_total    = hitung_entropy(df[target])
    total_data       = len(df)
    entropy_timbang  = sum(
        (len(df[df[fitur] == v]) / total_data) * hitung_entropy(df[df[fitur] == v][target])
        for v in df[fitur].unique()
    )
    return entropy_total - entropy_timbang


def build_tree(df, features, target):
    """Bangun pohon keputusan ID3 secara rekursif."""
    target_values = df[target]

    # Semua kelas sama → leaf
    if len(target_values.unique()) == 1:
        return Node(result=target_values.iloc[0])

    # Tidak ada fitur → mayoritas
    if len(features) == 0:
        return Node(result=target_values.mode()[0])

    gains       = {f: hitung_gain(df, f, target) for f in features}
    best_feat   = max(gains, key=gains.get)
    node        = Node(feature=best_feat)

    for nilai in df[best_feat].unique():
        subset = df[df[best_feat] == nilai].drop(columns=[best_feat])
        rem    = [f for f in features if f != best_feat]
        node.children[nilai] = (
            Node(result=target_values.mode()[0])
            if len(subset) == 0
            else build_tree(subset, rem, target)
        )
    return node


def ekstrak_rules(node, target, kondisi=""):
    """Kembalikan list rule IF-THEN sebagai string."""
    if node.result is not None:
        return [f"{kondisi}→ {target} = {node.result}"]
    rules = []
    for nilai, child in node.children.items():
        k = kondisi + f"[{node.feature} = {nilai}]  "
        rules.extend(ekstrak_rules(child, target, k))
    return rules


def normalisasi_input(nilai_input, nilai_valid):
    """Cocokkan input user ke nilai valid (case-insensitive)."""
    s = str(nilai_input).strip()
    for v in nilai_valid:
        if str(v).strip().lower() == s.lower():
            return v
    return nilai_input


def collect_leaves(node):
    """Kumpulkan semua nilai leaf dari subtree."""
    if node.result is not None:
        return [node.result]
    hasil = []
    for child in node.children.values():
        hasil.extend(collect_leaves(child))
    return hasil


def prediksi(node, data_baru):
    """Prediksi kelas untuk satu baris data."""
    if node.result is not None:
        return node.result
    fitur_node  = node.feature
    nilai_input = str(data_baru.get(fitur_node, ""))
    nilai_valid = list(node.children.keys())
    nilai_norm  = normalisasi_input(nilai_input, nilai_valid)
    if nilai_norm in node.children:
        return prediksi(node.children[nilai_norm], data_baru)
    # Fallback mayoritas dari subtree
    semua = []
    for child in node.children.values():
        semua.extend(collect_leaves(child))
    return Counter(semua).most_common(1)[0][0] if semua else "Tidak Diketahui"


def alur_prediksi(node, data_baru):
    """Kembalikan list langkah tracing keputusan."""
    steps = []
    def _trace(n, step=1):
        if n.result is not None:
            steps.append({"step": step, "type": "leaf", "text": f"Hasil → {n.result}"})
            return
        fitur_node  = n.feature
        nilai_input = str(data_baru.get(fitur_node, ""))
        nilai_valid = list(n.children.keys())
        nilai_norm  = normalisasi_input(nilai_input, nilai_valid)
        steps.append({"step": step, "type": "node", "text": f"Cek  {fitur_node}  =  {nilai_norm}"})
        if nilai_norm in n.children:
            _trace(n.children[nilai_norm], step + 1)
        else:
            steps.append({"step": step+1, "type": "warn",
                          "text": f"⚠ Nilai '{nilai_input}' tidak dikenal → fallback mayoritas"})
    _trace(node)
    return steps


def render_tree_dot(node):
    """Kembalikan string DOT untuk pohon keputusan (disesuaikan dengan warna Light Mode)."""
    lines = [
        'digraph DecisionTree {',
        '  graph [rankdir=TB bgcolor="#ffffff" fontname="JetBrains Mono"]',
        '  node  [fontname="Sora" fontsize=12 penwidth=1.5]',
        '  edge  [fontname="JetBrains Mono" fontsize=10 color="#64748b" fontcolor="#64748b"]',
    ]
    def _add(n):
        nid = str(id(n))
        if n.result is not None:
            lines.append(
                f'  "{nid}" [label="{n.result}" shape=box style="filled,rounded" '
                f'fillcolor="#ecfdf5" color="#10b981" fontcolor="#047857"];'
            )
        else:
            lines.append(
                f'  "{nid}" [label="{n.feature}" shape=ellipse style=filled '
                f'fillcolor="#f8fafc" color="#34d399" fontcolor="#0f172a"];'
            )
            for val, child in n.children.items():
                cid = str(id(child))
                _add(child)
                lines.append(f'  "{nid}" -> "{cid}" [label=" {val} "];')
    _add(node)
    lines.append("}")
    return "\n".join(lines)


# ══════════════════════════════════════════════════════════════
# HELPERS UI
# ══════════════════════════════════════════════════════════════

def section(num, title):
    st.markdown(
        f'<div class="section-header">'
        f'<span class="section-num">{num:02d}</span>'
        f'<h3>{title}</h3>'
        f'</div>',
        unsafe_allow_html=True,
    )


def metric_cards(items):
    """items = list of (label, value, sub)"""
    cols = st.columns(len(items))
    for col, (label, value, sub) in zip(cols, items):
        with col:
            st.markdown(
                f'<div class="metric-card">'
                f'<div class="metric-label">{label}</div>'
                f'<div class="metric-value">{value}</div>'
                f'<div class="metric-sub">{sub}</div>'
                f'</div>',
                unsafe_allow_html=True,
            )


def read_csv_from_source(source, filename="Dataset"):
    """Baca file upload atau path lokal dengan coba beberapa separator."""
    for sep in [";", ","]:
        try:
            if isinstance(source, str):
                df = pd.read_csv(source, sep=sep)
            else:
                df = pd.read_csv(source, sep=sep)
                source.seek(0)
            if len(df.columns) > 1:
                return df, sep
        except Exception:
            if not isinstance(source, str):
                source.seek(0)
    return None, None


# ══════════════════════════════════════════════════════════════
# SESSION STATE INIT
# ══════════════════════════════════════════════════════════════

for key in ("df", "tree", "fitur", "target", "gain_dict", "entropy_total", "rules"):
    if key not in st.session_state:
        st.session_state[key] = None


# ══════════════════════════════════════════════════════════════
# SIDEBAR
# ══════════════════════════════════════════════════════════════

with st.sidebar:
    st.markdown(
        '<div class="app-title">🌳 Decision Tree</div>'
        '<div class="app-subtitle">ID3 Algorithm · Manual Implementation</div>',
        unsafe_allow_html=True,
    )
    st.markdown("---")

    st.markdown("#### 📂 Dataset Training")
    
    # Cek apakah file bawaan tersedia secara lokal
    default_file = "3. Data Asli - Stunting - Oelolok.csv"
    df_raw = None
    sep_used = None
    
    if os.path.exists(default_file):
        df_raw, sep_used = read_csv_from_source(default_file)
        if df_raw is not None:
            st.info(f"Otomatis memuat file lokal: `{default_file}`")

    # Tetap menyediakan Uploader jika user ingin mengganti file lain
    uploaded_train = st.file_uploader(
        "Atau pilih file CSV training lain",
        type=["csv"],
        key="upload_train",
        help="Format CSV dengan separator koma (,) atau titik-koma (;)",
    )

    if uploaded_train:
        df_uploaded, sep_uploaded = read_csv_from_source(uploaded_train)
        if df_uploaded is not None:
            df_raw = df_uploaded
            sep_used = sep_uploaded
            st.success(f"File upload dibaca · sep='{sep_used}'")

    if df_raw is not None:
        df_raw = df_raw.apply(lambda x: x.str.strip() if x.dtype == "object" else x)

        # Pilih kolom target
        cols = list(df_raw.columns)
        default_target_idx = len(cols) - 1
        target_sel = st.selectbox(
            "Kolom Target",
            options=cols,
            index=default_target_idx,
            help="Kolom yang ingin diprediksi",
        )

        fitur_sel = [c for c in cols if c != target_sel]

        st.markdown("---")
        st.markdown("**Info Dataset**")
        st.markdown(
            f'<span class="badge">{len(df_raw)} baris</span>'
            f'<span class="badge">{len(fitur_sel)} fitur</span>'
            f'<span class="badge badge-green">target: {target_sel}</span>',
            unsafe_allow_html=True,
        )

        st.markdown("---")
        if st.button("⚡ Proses Model ID3", use_container_width=True):
            with st.spinner("Membangun pohon keputusan..."):
                entropy_total = hitung_entropy(df_raw[target_sel])
                gain_dict     = {f: hitung_gain(df_raw, f, target_sel) for f in fitur_sel}
                tree          = build_tree(df_raw.copy(), fitur_sel, target_sel)
                rules         = ekstrak_rules(tree, target_sel)

                st.session_state.df            = df_raw
                st.session_state.tree          = tree
                st.session_state.fitur         = fitur_sel
                st.session_state.target        = target_sel
                st.session_state.gain_dict     = gain_dict
                st.session_state.entropy_total = entropy_total
                st.session_state.rules         = rules

            st.success("Model berhasil dibangun!")

    else:
        st.info("Silakan letakkan file '3. Data Asli - Stunting - Oelolok.csv' di folder aplikasi atau upload file secara manual.")

    st.markdown("---")
    st.markdown(
        '<div style="font-size:.72rem;color:#64748b;font-family:JetBrains Mono,monospace;">'
        'Algoritma ID3 · Pure Python<br>Tanpa sklearn<br><br>'
        '<code>streamlit run decision_tree_id3.py</code>'
        '</div>',
        unsafe_allow_html=True,
    )


# ══════════════════════════════════════════════════════════════
# MAIN CONTENT
# ══════════════════════════════════════════════════════════════

if st.session_state.tree is None:
    # ── Landing state ────────────────────────────────________
    st.markdown(
        """
        <div style="text-align:center;padding:80px 20px;">
          <div style="font-size:4rem;margin-bottom:16px;">🌳</div>
          <div style="font-size:1.6rem;font-weight:700;margin-bottom:8px;color:#0f172a;">Decision Tree ID3</div>
          <div style="color:#64748b;font-size:.95rem;max-width:480px;margin:0 auto;line-height:1.8;">
            Klik tombol <strong style="color:#10b981;">Proses Model ID3</strong> di sidebar untuk memulai analisis data.
          </div>
          <div style="margin-top:32px;display:flex;justify-content:center;gap:12px;flex-wrap:wrap;">
            <span class="badge">Entropy & Gain</span>
            <span class="badge">Pohon ID3</span>
            <span class="badge">Rule IF-THEN</span>
            <span class="badge badge-green">Prediksi Manual</span>
            <span class="badge badge-green">Prediksi CSV</span>
          </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.stop()


# ── Ambil state ──────────────────────────────────────────────
df            = st.session_state.df
tree          = st.session_state.tree
fitur         = st.session_state.fitur
target        = st.session_state.target
gain_dict     = st.session_state.gain_dict
entropy_total = st.session_state.entropy_total
rules         = st.session_state.rules

# ── Tabs utama ───────────────────────────────────────────────
tabs = st.tabs([
    "📊 Dataset",
    "🔢 Perhitungan ID3",
    "🌳 Visualisasi Pohon",
    "📋 Rule IF-THEN",
    "🔍 Prediksi Manual",
    "📁 Prediksi CSV",
])


# ══════════════════════════════════════════════════════════════
# TAB 1 — DATASET
# ══════════════════════════════════════════════════════════════
with tabs[0]:
    section(1, "Ringkasan Dataset")

    metric_cards([
        ("Total Baris",  len(df),    "records"),
        ("Jumlah Fitur", len(fitur), "atribut"),
        ("Kolom Target", target,     "variabel output"),
        ("Nilai Target", len(df[target].unique()), "kelas unik"),
    ])

    col_prev, col_info = st.columns([3, 2], gap="large")

    with col_prev:
        st.markdown("**Preview Data (5 baris pertama)**")
        st.dataframe(df.head(), use_container_width=True, height=220)

    with col_info:
        st.markdown("**Distribusi Target**")
        dist = df[target].value_counts().reset_index()
        dist.columns = [target, "Jumlah"]
        dist["%"] = (dist["Jumlah"] / len(df) * 100).round(1).astype(str) + "%"
        st.dataframe(dist, use_container_width=True, hide_index=True, height=220)

    st.markdown("**Nilai Unik Tiap Fitur**")
    cols_feat = st.columns(min(len(fitur), 4))
    for i, f in enumerate(fitur):
        with cols_feat[i % 4]:
            unique_vals = df[f].unique().tolist()
            badges = " ".join(f'<span class="badge">{v}</span>' for v in unique_vals)
            st.markdown(
                f'<div style="margin-bottom:14px;">'
                f'<div style="font-weight:600;font-size:.85rem;margin-bottom:6px;">{f}</div>'
                f'{badges}</div>',
                unsafe_allow_html=True,
            )


# ══════════════════════════════════════════════════════════════
# TAB 2 — PERHITUNGAN ID3
# ══════════════════════════════════════════════════════════════
with tabs[1]:
    section(2, "Perhitungan ID3")

    col_ent, col_gain = st.columns([1, 2], gap="large")

    with col_ent:
        st.markdown("**Entropy Total Dataset**")
        st.markdown(
            f'<div class="entropy-display">{entropy_total:.4f}</div>'
            f'<div class="entropy-label">H(S) — Entropy Keseluruhan</div>',
            unsafe_allow_html=True,
        )
        st.markdown("**Formula Entropy**")
        st.latex(r"H(S) = -\sum_{i} p_i \log_2(p_i)")

        st.markdown("**Detail per Kelas**")
        counter = Counter(df[target])
        total   = len(df)
        for cls, cnt in counter.items():
            p = cnt / total
            st.markdown(
                f'<div class="gain-row">'
                f'<span class="gain-label">{cls}</span>'
                f'<span class="gain-val">{cnt}/{total} = {p:.3f}</span>'
                f'</div>',
                unsafe_allow_html=True,
            )

    with col_gain:
        st.markdown("**Information Gain Tiap Atribut**")
        st.latex(r"Gain(S,A) = H(S) - \sum_{v} \frac{|S_v|}{|S|} H(S_v)")

        max_gain  = max(gain_dict.values())
        root_node = max(gain_dict, key=gain_dict.get)

        for feat, gain in sorted(gain_dict.items(), key=lambda x: -x[1]):
            pct    = (gain / max_gain * 100) if max_gain > 0 else 0
            is_best = feat == root_node
            tag     = '<span class="best-tag">ROOT</span>' if is_best else ""
            cls     = "gain-row best" if is_best else "gain-row"
            st.markdown(
                f'<div class="{cls}">'
                f'<span class="gain-label">{feat} {tag}</span>'
                f'<span class="gain-bar-wrap"><span class="gain-bar" style="width:{pct:.0f}%"></span></span>'
                f'<span class="gain-val">{gain:.4f}</span>'
                f'</div>',
                unsafe_allow_html=True,
            )

        st.markdown(
            f'<div style="margin-top:20px;padding:14px 18px;background:rgba(52,211,153,.1);'
            f'border:1px solid rgba(52,211,153,.3);border-radius:10px;">'
            f'<span style="font-size:.8rem;color:#64748b;text-transform:uppercase;letter-spacing:.06em;">Root Node Terpilih</span><br>'
            f'<span style="font-size:1.3rem;font-weight:700;color:#047857;font-family:var(--mono);">'
            f'{root_node}</span>'
            f'<span style="font-size:.85rem;color:#64748b;margin-left:10px;">Gain = {gain_dict[root_node]:.4f}</span>'
            f'</div>',
            unsafe_allow_html=True,
        )

    # Detail gain per fitur (expander)
    st.markdown("---")
    st.markdown("**Detail Perhitungan Gain per Fitur**")
    for f in fitur:
        with st.expander(f"📐 Gain({f})  =  {gain_dict[f]:.4f}"):
            total = len(df)
            rows  = []
            for v in df[f].unique():
                sub    = df[df[f] == v]
                p      = len(sub) / total
                ent    = hitung_entropy(sub[target])
                rows.append({
                    "Nilai": v,
                    "|Sv|": len(sub),
                    "P(v)": round(p, 4),
                    "H(Sv)": round(ent, 4),
                    "P(v)×H(Sv)": round(p * ent, 4),
                })
            detail_df = pd.DataFrame(rows)
            st.dataframe(detail_df, use_container_width=True, hide_index=True)
            entropy_timbang = sum(r["P(v)×H(Sv)"] for r in rows)
            st.markdown(
                f"**Entropy Tertimbang** = {entropy_timbang:.4f}  →  "
                f"**Gain** = {entropy_total:.4f} − {entropy_timbang:.4f} = "
                f"**{gain_dict[f]:.4f}**"
            )


# ══════════════════════════════════════════════════════════════
# TAB 3 — VISUALISASI POHON
# ══════════════════════════════════════════════════════════════
with tabs[2]:
    section(3, "Visualisasi Pohon Keputusan")

    dot_src = render_tree_dot(tree)

    # Coba render dengan graphviz
    try:
        import graphviz
        gv = graphviz.Source(dot_src)
        st.graphviz_chart(dot_src, use_container_width=True)
    except ImportError:
        st.warning(
            "Library `graphviz` belum terinstall. "
            "Install dengan: `pip install graphviz`  "
            "dan pastikan Graphviz binary tersedia di sistem."
        )

    # Selalu sediakan DOT source
    with st.expander("📄 Lihat DOT Source (untuk Graphviz / Gephi)"):
        st.code(dot_src, language="dot")

    st.download_button(
        label="⬇ Download DOT File",
        data=dot_src,
        file_name="pohon_keputusan.dot",
        mime="text/plain",
    )


# ══════════════════════════════════════════════════════════════
# TAB 4 — RULE IF-THEN
# ══════════════════════════════════════════════════════════════
with tabs[3]:
    section(4, "Aturan Keputusan IF-THEN")

    st.markdown(
        f'<div style="margin-bottom:16px;">'
        f'<span class="badge badge-green">{len(rules)} rule diekstrak</span>'
        f'</div>',
        unsafe_allow_html=True,
    )

    for i, rule in enumerate(rules, 1):
        # Pisahkan kondisi dan hasil
        parts  = rule.split("→")
        cond   = parts[0].strip() if len(parts) > 1 else ""
        result = parts[1].strip() if len(parts) > 1 else rule

        # Highlight token
        import re
        cond_html = re.sub(
            r'\[([^\]]+)\]',
            lambda m: (
                '<span class="kw">IF </span>'
                f'<span class="val">{m.group(1)}</span>  '
            ),
            cond,
        )
        result_html = f'<span class="then">THEN</span> <span class="val">{result}</span>'

        st.markdown(
            f'<div class="rule-box">'
            f'<span style="color:#64748b;font-size:.7rem;">R{i:02d}</span>  '
            f'{cond_html}{result_html}'
            f'</div>',
            unsafe_allow_html=True,
        )

    # Download rules sebagai teks
    rules_text = "\n".join(f"R{i:02d}: {r}" for i, r in enumerate(rules, 1))
    st.download_button(
        label="⬇ Download Rules (.txt)",
        data=rules_text,
        file_name="decision_rules.txt",
        mime="text/plain",
    )


# ══════════════════════════════════════════════════════════════
# TAB 5 — PREDIKSI MANUAL
# ══════════════════════════════════════════════════════════════
with tabs[4]:
    section(5, "Prediksi Data Baru")

    st.markdown("Isi nilai setiap fitur sesuai dataset training, lalu klik **Prediksi**.")

    with st.form("form_prediksi"):
        data_input = {}
        cols_form  = st.columns(min(len(fitur), 3))
        for i, f in enumerate(fitur):
            with cols_form[i % 3]:
                pilihan = sorted(df[f].unique().tolist())
                data_input[f] = st.selectbox(f, options=pilihan, key=f"sel_{f}")

        submitted = st.form_submit_button("🔍 Prediksi", use_container_width=True)

    if submitted:
        hasil = prediksi(tree, data_input)
        steps = alur_prediksi(tree, data_input)

        st.markdown(
            f'<div class="result-card">'
            f'<div class="result-label">Hasil Prediksi  ·  {target}</div>'
            f'<div class="result-value">{hasil}</div>'
            f'</div>',
            unsafe_allow_html=True,
        )

        st.markdown("**📋 Alur Pengambilan Keputusan**")
        for s in steps:
            is_leaf = s["type"] == "leaf"
            cls     = "trace-step step-leaf" if is_leaf else "trace-step"
            icon    = "🍃" if is_leaf else ("⚠" if s["type"] == "warn" else "→")
            st.markdown(
                f'<div class="{cls}">'
                f'<span class="step-num">{s["step"]}</span>'
                f'<span class="step-text">{icon}  {s["text"]}</span>'
                f'</div>',
                unsafe_allow_html=True,
            )


# ══════════════════════════════════════════════════════════════
# TAB 6 — PREDIKSI CSV
# ══════════════════════════════════════════════════════════════
with tabs[5]:
    section(6, "Prediksi dari File CSV")

    st.markdown(
        "Upload file CSV baru yang berisi data yang ingin diprediksi. "
        "Kolom fitur harus sama seperti data training."
    )

    uploaded_pred = st.file_uploader(
        "Upload CSV untuk diprediksi",
        type=["csv"],
        key="upload_pred",
    )

    if uploaded_pred:
        df_pred, sep_pred = read_csv_from_source(uploaded_pred)

        if df_pred is None:
            st.error("Gagal membaca file CSV.")
        else:
            df_pred = df_pred.apply(lambda x: x.str.strip() if x.dtype == "object" else x)

            # Cek fitur
            fitur_kurang = [f for f in fitur if f not in df_pred.columns]

            if fitur_kurang:
                st.error(f"Fitur tidak lengkap: **{fitur_kurang}**")
                st.info(f"Fitur yang dibutuhkan: {fitur}")
            else:
                st.success(f"File terbaca  ·  {len(df_pred)} baris  ·  sep='{sep_pred}'")
                st.dataframe(df_pred.head(), use_container_width=True)

                if st.button("▶ Jalankan Prediksi Massal", use_container_width=True):
                    with st.spinner("Memproses prediksi..."):
                        hasil_list = [
                            prediksi(tree, {f: row[f] for f in fitur})
                            for _, row in df_pred.iterrows()
                        ]
                        df_hasil = df_pred.copy()
                        df_hasil[f"Prediksi_{target}"] = hasil_list

                    st.success(f"Prediksi selesai untuk {len(df_hasil)} baris.")

                    # Ringkasan distribusi
                    dist_pred = df_hasil[f"Prediksi_{target}"].value_counts().reset_index()
                    dist_pred.columns = ["Kelas", "Jumlah"]

                    col_tbl, col_dist = st.columns([3, 2], gap="large")
                    with col_tbl:
                        st.markdown("**Tabel Hasil Prediksi**")
                        st.dataframe(df_hasil, use_container_width=True)
                    with col_dist:
                        st.markdown("**Distribusi Prediksi**")
                        st.dataframe(dist_pred, use_container_width=True, hide_index=True)

                    # Download
                    csv_bytes = df_hasil.to_csv(index=False, sep=";").encode("utf-8")
                    st.download_button(
                        label="⬇ Download Hasil Prediksi (CSV)",
                        data=csv_bytes,
                        file_name="hasil_prediksi.csv",
                        mime="text/csv",
                    )
    else:
        st.info("Belum ada file yang diupload.")
        st.markdown(
            f"**Fitur yang dibutuhkan:**  "
            + "  ".join(f'`{f}`' for f in fitur)
        )