"""
Solar Vision AI — Main Application
Professional Streamlit UI for solar panel defect detection & diagnostics.
"""
import streamlit as st
from PIL import Image

from config import APP_TITLE, DEFECTIVE_CLASSES

# ── Page Config ────────────────────────────────────────────────────────────────
st.set_page_config(
    page_title=f"{APP_TITLE} — Solar Panel Diagnostics",
    page_icon="☀",
    layout="wide",
    initial_sidebar_state="collapsed",
)

from solutions import SOLUTIONS
from predictor import load_model, predict

# ── Design Tokens (fixed dark-green system palette) ────────────────────────────
BG          = "#0d1a14"        # deepest background
SURFACE     = "#122019"        # card / panel surfaces
SURFACE_2   = "#192e21"        # slightly elevated surface
BORDER      = "#1f3d2a"        # subtle borders
BORDER_ALT  = "#2a5c38"        # accent borders
GREEN_MID   = "#22c55e"        # primary accent (bright green)
GREEN_DIM   = "#16a34a"        # secondary green
GREEN_DARK  = "#166534"        # muted green for chips
TEXT        = "#e2f5ea"        # primary text
TEXT_MUTED  = "#78a88b"        # muted / label text
TEXT_DIM    = "#4a7a5c"        # very dim secondary

# ── Global CSS ─────────────────────────────────────────────────────────────────
st.html(f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');
@import url('https://fonts.googleapis.com/icon?family=Material+Icons+Round');

*, *::before, *::after {{ box-sizing: border-box; }}

html, body, [class*="css"] {{
    font-family: 'Inter', system-ui, sans-serif;
}}

/* ── App background ── */
.stApp {{
    background: {BG};
    color: {TEXT};
}}

/* ── Hide Streamlit chrome ── */
#MainMenu, footer, header {{ visibility: hidden; }}
.block-container {{
    padding: 1.5rem 2rem 3rem;
    max-width: 1280px;
}}

/* ── Top header bar ── */
.sys-header {{
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding: 0.9rem 1.5rem;
    background: {SURFACE};
    border: 1px solid {BORDER};
    border-radius: 10px;
    margin-bottom: 1.75rem;
}}
.sys-header-left {{
    display: flex;
    align-items: center;
    gap: 0.75rem;
}}
.sys-icon {{
    width: 34px;
    height: 34px;
    background: linear-gradient(135deg, {GREEN_DIM}, {GREEN_MID});
    border-radius: 8px;
    display: flex;
    align-items: center;
    justify-content: center;
}}
.sys-icon .material-icons-round {{
    font-size: 18px;
    color: #fff;
    line-height: 34px;
    width: 34px;
    text-align: center;
}}
.sys-title {{
    font-size: 0.95rem;
    font-weight: 700;
    color: {TEXT};
    letter-spacing: 0.01em;
}}
.sys-subtitle {{
    font-size: 0.75rem;
    color: {TEXT_MUTED};
    font-weight: 400;
    margin-top: 1px;
}}
.sys-badge {{
    display: flex;
    align-items: center;
    gap: 0.4rem;
    font-size: 0.72rem;
    color: {GREEN_MID};
    background: {GREEN_DARK}33;
    border: 1px solid {GREEN_DARK};
    border-radius: 6px;
    padding: 0.3rem 0.75rem;
    font-weight: 600;
    letter-spacing: 0.04em;
    text-transform: uppercase;
}}
.sys-badge .material-icons-round {{
    font-size: 14px;
}}

/* ── Model status bar ── */
.model-status {{
    display: flex;
    align-items: center;
    gap: 0.5rem;
    padding: 0.55rem 1rem;
    background: {SURFACE};
    border: 1px solid {BORDER};
    border-radius: 8px;
    margin-bottom: 1.5rem;
    font-size: 0.8rem;
    color: {TEXT_MUTED};
}}
.model-status .material-icons-round {{
    font-size: 16px;
    color: {GREEN_MID};
}}
.status-dot {{
    width: 7px;
    height: 7px;
    background: {GREEN_MID};
    border-radius: 50%;
    box-shadow: 0 0 6px {GREEN_MID};
}}

/* ── Section label ── */
.sec-label {{
    font-size: 0.7rem;
    font-weight: 700;
    letter-spacing: 0.12em;
    text-transform: uppercase;
    color: {TEXT_MUTED};
    margin-bottom: 0.75rem;
    display: flex;
    align-items: center;
    gap: 0.4rem;
}}
.sec-label .material-icons-round {{ font-size: 14px; color: {GREEN_DIM}; }}

/* ── File uploader ── */
[data-testid="stFileUploader"] {{
    background: {SURFACE} !important;
    border: 1.5px dashed {BORDER_ALT} !important;
    border-radius: 10px !important;
    padding: 1.5rem !important;
    transition: border-color 0.2s ease !important;
}}
[data-testid="stFileUploader"]:hover {{
    border-color: {GREEN_MID} !important;
}}
[data-testid="stFileUploader"] label, [data-testid="stFileUploader"] p {{
    color: {TEXT_MUTED} !important;
    font-size: 0.85rem !important;
}}

/* ── Empty state ── */
.empty-state {{
    border: 1.5px dashed {BORDER_ALT};
    border-radius: 10px;
    padding: 2.5rem 1rem;
    text-align: center;
    color: {TEXT_DIM};
    margin-top: 0.75rem;
}}
.empty-state .material-icons-round {{
    font-size: 36px;
    color: {TEXT_DIM};
    display: block;
    margin-bottom: 0.75rem;
}}
.empty-state p {{
    font-size: 0.85rem;
    margin: 0.3rem 0 0;
    color: {TEXT_DIM};
}}

/* ── Image info chips ── */
.info-chips {{
    display: flex;
    gap: 0.4rem;
    margin-top: 0.6rem;
    flex-wrap: wrap;
}}
.chip {{
    background: {SURFACE_2};
    border: 1px solid {BORDER};
    border-radius: 5px;
    padding: 0.2rem 0.55rem;
    font-size: 0.72rem;
    color: {TEXT_MUTED};
    display: flex;
    align-items: center;
    gap: 0.3rem;
}}
.chip .material-icons-round {{ font-size: 12px; }}

/* ── Class legend ── */
.legend-row {{
    display: flex;
    align-items: center;
    gap: 0.6rem;
    padding: 0.4rem 0.65rem;
    margin-bottom: 0.3rem;
    border-radius: 7px;
    background: {SURFACE};
    border: 1px solid {BORDER};
}}
.legend-row span.cls-name {{
    font-size: 0.82rem;
    color: {TEXT};
    flex: 1;
    font-weight: 500;
}}
.legend-row span.sev-badge {{
    font-size: 0.68rem;
    padding: 0.12rem 0.5rem;
    border-radius: 50px;
    font-weight: 700;
    letter-spacing: 0.05em;
    text-transform: uppercase;
}}

/* ── Prediction banner ── */
.pred-banner {{
    background: {SURFACE};
    border-radius: 10px;
    padding: 1.25rem 1.4rem;
    margin-bottom: 1rem;
    border-left: 3px solid;
}}
.pred-label-row {{
    display: flex;
    align-items: center;
    justify-content: space-between;
    flex-wrap: wrap;
    gap: 0.5rem;
}}
.pred-label {{
    font-size: 1.25rem;
    font-weight: 700;
    color: {TEXT};
    margin-bottom: 0.15rem;
}}
.pred-headline {{
    font-size: 0.8rem;
    color: {TEXT_MUTED};
}}
.sev-pill {{
    display: inline-block;
    padding: 0.3rem 0.9rem;
    border-radius: 50px;
    font-size: 0.72rem;
    font-weight: 700;
    letter-spacing: 0.06em;
    text-transform: uppercase;
}}
.panel-status {{
    font-size: 0.75rem;
    display: flex;
    align-items: center;
    gap: 0.3rem;
    margin-top: 0.4rem;
    justify-content: flex-end;
}}
.panel-status .material-icons-round {{ font-size: 14px; }}

/* ── Confidence bar ── */
.conf-wrap {{ margin-top: 1rem; }}
.conf-header {{
    display: flex;
    justify-content: space-between;
    font-size: 0.72rem;
    color: {TEXT_MUTED};
    margin-bottom: 0.3rem;
}}
.conf-header span.conf-val {{ font-weight: 700; }}
.conf-track {{
    background: {BORDER};
    border-radius: 50px;
    height: 8px;
    overflow: hidden;
}}
.conf-fill {{
    height: 100%;
    border-radius: 50px;
    transition: width 1s ease;
}}

/* ── Metric chips ── */
.metric-row {{
    display: flex;
    gap: 0.6rem;
    margin-bottom: 1rem;
}}
.metric-item {{
    flex: 1;
    background: {SURFACE};
    border: 1px solid {BORDER};
    border-radius: 9px;
    padding: 0.9rem 0.75rem;
    text-align: center;
}}
.metric-item .m-val {{
    font-size: 1.1rem;
    font-weight: 700;
    color: {GREEN_MID};
}}
.metric-item .m-lbl {{
    font-size: 0.65rem;
    color: {TEXT_MUTED};
    text-transform: uppercase;
    letter-spacing: 0.1em;
    margin-top: 3px;
    font-weight: 600;
}}

/* ── Tabs ── */
[data-testid="stTabs"] [role="tablist"] {{
    background: {SURFACE};
    border-radius: 9px;
    border: 1px solid {BORDER};
    padding: 3px;
    gap: 2px;
}}
[data-testid="stTabs"] button[role="tab"] {{
    border-radius: 7px !important;
    font-size: 0.8rem !important;
    font-weight: 600 !important;
    color: {TEXT_MUTED} !important;
    padding: 0.4rem 1rem !important;
    border: none !important;
    background: transparent !important;
    transition: all 0.2s ease !important;
}}
[data-testid="stTabs"] button[role="tab"][aria-selected="true"] {{
    background: {GREEN_DARK} !important;
    color: {GREEN_MID} !important;
}}
[data-testid="stTabs"] [data-testid="stTabsContent"] {{
    border: none !important;
    padding-top: 1rem !important;
}}

/* ── Info blocks (cause / impact / urgency) ── */
.info-block {{
    background: {SURFACE};
    border: 1px solid {BORDER};
    border-radius: 9px;
    padding: 0.9rem 1.1rem;
    margin-bottom: 0.75rem;
    display: flex;
    gap: 0.75rem;
    align-items: flex-start;
}}
.info-block .material-icons-round {{
    font-size: 18px;
    color: {GREEN_DIM};
    flex-shrink: 0;
    margin-top: 2px;
}}
.info-block-body .ib-label {{
    font-size: 0.67rem;
    font-weight: 700;
    letter-spacing: 0.1em;
    text-transform: uppercase;
    color: {TEXT_MUTED};
    margin-bottom: 0.25rem;
}}
.info-block-body .ib-val {{
    font-size: 0.88rem;
    color: {TEXT};
    line-height: 1.55;
}}

/* ── Action steps ── */
.action-step {{
    display: flex;
    align-items: flex-start;
    gap: 0.85rem;
    padding: 0.85rem 1rem;
    background: {SURFACE};
    border-left: 3px solid {GREEN_DIM};
    border-radius: 0 8px 8px 0;
    margin-bottom: 0.5rem;
    font-size: 0.88rem;
    color: {TEXT};
    line-height: 1.55;
    transition: border-color 0.2s ease;
}}
.action-step:hover {{ border-left-color: {GREEN_MID}; }}
.action-num {{
    min-width: 24px;
    height: 24px;
    background: {GREEN_DARK};
    color: {GREEN_MID};
    border-radius: 6px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 0.75rem;
    font-weight: 800;
    flex-shrink: 0;
}}

/* ── Pro tip ── */
.pro-tip {{
    background: {SURFACE_2};
    border: 1px solid {BORDER_ALT};
    border-radius: 9px;
    padding: 0.85rem 1.1rem;
    margin-top: 0.75rem;
    font-size: 0.85rem;
    color: {TEXT_MUTED};
    display: flex;
    align-items: flex-start;
    gap: 0.6rem;
    line-height: 1.5;
}}
.pro-tip .material-icons-round {{ font-size: 16px; color: {GREEN_MID}; flex-shrink: 0; margin-top: 1px; }}
.pro-tip strong {{ color: {GREEN_MID}; }}

/* ── Probability rows ── */
.prob-row {{
    display: flex;
    align-items: center;
    gap: 0.75rem;
    margin-bottom: 0.65rem;
}}
.prob-name {{ width: 150px; font-size: 0.82rem; color: {TEXT}; font-weight: 500; flex-shrink: 0; }}
.prob-track {{ flex: 1; background: {BORDER}; border-radius: 50px; height: 8px; overflow: hidden; }}
.prob-fill {{ height: 100%; border-radius: 50px; }}
.prob-pct {{ width: 46px; text-align: right; font-size: 0.8rem; color: {TEXT}; font-weight: 700; }}

/* ── Uncertainty banner ── */
.uncert-banner {{
    background: {SURFACE};
    border: 1px solid {BORDER};
    border-radius: 10px;
    padding: 2rem;
    text-align: center;
}}
.uncert-banner .material-icons-round {{
    font-size: 32px;
    color: {TEXT_MUTED};
    display: block;
    margin-bottom: 0.5rem;
}}
.uncert-title {{
    font-size: 1rem;
    font-weight: 700;
    color: {TEXT};
    margin-bottom: 0.4rem;
}}
.uncert-detail {{
    font-size: 0.83rem;
    color: {TEXT_MUTED};
    line-height: 1.55;
}}

/* ── Scrollbar ── */
::-webkit-scrollbar {{ width: 6px; }}
::-webkit-scrollbar-track {{ background: transparent; }}
::-webkit-scrollbar-thumb {{ background: {BORDER_ALT}; border-radius: 3px; }}

/* ── Spinner ── */
.stSpinner > div {{ border-color: {GREEN_MID} transparent transparent !important; border-width: 3px !important; }}

/* ── st.image caption ── */
[data-testid="stImage"] p {{ color: {TEXT_MUTED} !important; font-size: 0.78rem !important; }}

/* ── Divider ── */
hr {{ border-color: {BORDER} !important; border-width: 1px; margin: 1.5rem 0; }}

/* ── Footer ── */
.sys-footer {{
    text-align: center;
    font-size: 0.72rem;
    color: {TEXT_DIM};
    padding: 0.75rem 0;
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 0.75rem;
    flex-wrap: wrap;
}}
.footer-sep {{ color: {BORDER_ALT}; }}
</style>
""")


# ═══════════════════════════════════════════════════════════════════════════════
# SYSTEM HEADER
# ═══════════════════════════════════════════════════════════════════════════════
st.html("""
<div class="sys-header">
    <div class="sys-header-left">
        <div class="sys-icon">
            <span class="material-icons-round">wb_sunny</span>
        </div>
        <div>
            <div class="sys-title">Solar Vision AI</div>
            <div class="sys-subtitle">Solar Panel Defect Detection &amp; Diagnostics System</div>
        </div>
    </div>
    <div class="sys-badge">
        <span class="material-icons-round">memory</span>
        EfficientNetB0
    </div>
</div>
""")


# ═══════════════════════════════════════════════════════════════════════════════
# LOAD MODEL
# ═══════════════════════════════════════════════════════════════════════════════
with st.spinner("Initialising model — please wait..."):
    try:
        model = load_model()
        st.html(f"""
        <div class="model-status">
            <div class="status-dot"></div>
            <span class="material-icons-round">check_circle</span>
            <span>EfficientNetB0 model ready &nbsp;·&nbsp; 6-class classification enabled</span>
        </div>
        """)
    except FileNotFoundError as e:
        st.error(f"File Error: {e}")
        st.stop()
    except Exception as e:
        st.error(f"Unexpected error loading model: {e}")
        st.stop()


# ═══════════════════════════════════════════════════════════════════════════════
# LAYOUT — 2 columns: Upload | Results
# ═══════════════════════════════════════════════════════════════════════════════
col_upload, col_results = st.columns([1, 1.35], gap="large")

# ── LEFT COLUMN ────────────────────────────────────────────────────────────────
with col_upload:
    st.html("""
    <div class="sec-label">
        <span class="material-icons-round">upload_file</span>
        Image Input
    </div>
    """)
    uploaded_file = st.file_uploader(
        "Select or drop a solar panel image",
        type=["jpg", "jpeg", "png", "webp"],
        help="Supported formats: JPG, JPEG, PNG, WEBP — Max 200 MB.",
    )

    if uploaded_file is not None:
        image = Image.open(uploaded_file).convert("RGB")
        st.image(image, caption=f"{uploaded_file.name}", use_container_width=True)
        w, h = image.size
        st.html(f"""
        <div class="info-chips">
            <span class="chip">
                <span class="material-icons-round">photo_size_select_large</span>
                {w} x {h} px
            </span>
            <span class="chip">
                <span class="material-icons-round">image</span>
                {uploaded_file.name.split('.')[-1].upper()}
            </span>
            <span class="chip">
                <span class="material-icons-round">data_usage</span>
                {uploaded_file.size / 1024:.1f} KB
            </span>
        </div>
        """)
    else:
        st.html(f"""
        <div class="empty-state">
            <span class="material-icons-round">image_search</span>
            <p>No image loaded</p>
            <p style="font-size:0.75rem;margin-top:0.25rem;">JPG · PNG · WEBP supported</p>
        </div>
        """)

    # ── Detectable Conditions Legend ───────────────────────────────────────────
    st.markdown("<br>", unsafe_allow_html=True)
    st.html("""
    <div class="sec-label">
        <span class="material-icons-round">list_alt</span>
        Detectable Conditions
    </div>
    """)
    for cls, sol in SOLUTIONS.items():
        color = sol["severity_color"]
        st.html(f"""
        <div class="legend-row">
            <span class="cls-name">{cls}</span>
            <span class="sev-badge"
                  style="background:{color}22;color:{color};border:1px solid {color}44;">
                {sol['severity']}
            </span>
        </div>
        """)


# ── RIGHT COLUMN ───────────────────────────────────────────────────────────────
with col_results:
    st.html("""
    <div class="sec-label">
        <span class="material-icons-round">analytics</span>
        Diagnostic Report
    </div>
    """)

    if uploaded_file is None:
        st.html(f"""
        <div class="empty-state">
            <span class="material-icons-round">pending_actions</span>
            <p>Awaiting image input</p>
            <p style="font-size:0.75rem;margin-top:0.25rem;">Upload an image to generate analysis</p>
        </div>
        """)
    else:
        # ── Run Inference ──────────────────────────────────────────────────────
        with st.spinner("Running inference..."):
            result = predict(image, model)

        label      = result["label"]
        confidence = result["confidence"]
        uncertain  = result["is_uncertain"]
        all_probs  = result["all_probs"]
        sol        = SOLUTIONS.get(label, {})

        # ── Uncertainty Guard ──────────────────────────────────────────────────
        if uncertain:
            st.html(f"""
            <div class="uncert-banner">
                <span class="material-icons-round">help_outline</span>
                <div class="uncert-title">Low Confidence — Unable to Classify</div>
                <div class="uncert-detail">
                    Model confidence: <strong style="color:{GREEN_MID};">{confidence:.1%}</strong>
                    (threshold: 55%)<br>
                    The uploaded image may not be a solar panel, or the panel is not clearly visible.
                    Please upload a close-up, well-lit image of the panel surface.
                </div>
            </div>
            """)

        else:
            # ── Prediction Banner ──────────────────────────────────────────────
            severity_color = sol.get("severity_color", "#78a88b")
            working        = sol.get("working", True)

            status_icon  = "check_circle" if working else "cancel"
            status_color = "#22c55e" if working else "#ef4444"
            status_text  = "Panel Operational" if working else "Panel Non-functional"

            st.html(f"""
            <div class="pred-banner" style="border-left-color:{severity_color};">
                <div class="pred-label-row">
                    <div>
                        <div class="pred-label">{label}</div>
                        <div class="pred-headline">{sol.get('headline','')}</div>
                    </div>
                    <div style="text-align:right;">
                        <span class="sev-pill"
                              style="background:{severity_color}22;color:{severity_color};
                                     border:1px solid {severity_color}44;">
                            {sol.get('severity','–')} Severity
                        </span>
                        <div class="panel-status" style="color:{status_color};">
                            <span class="material-icons-round">{status_icon}</span>
                            {status_text}
                        </div>
                    </div>
                </div>
                <div class="conf-wrap">
                    <div class="conf-header">
                        <span>Model Confidence</span>
                        <span class="conf-val" style="color:{severity_color};">{confidence:.1%}</span>
                    </div>
                    <div class="conf-track">
                        <div class="conf-fill"
                             style="width:{confidence*100:.1f}%;
                                    background:linear-gradient(90deg,{severity_color},{severity_color}99);">
                        </div>
                    </div>
                </div>
            </div>
            """)

            # ── Metric Row ─────────────────────────────────────────────────────
            m1, m2, m3 = st.columns(3)
            with m1:
                st.html(f"""
                <div class="metric-item">
                    <div class="m-val">{confidence:.1%}</div>
                    <div class="m-lbl">Confidence</div>
                </div>
                """)
            with m2:
                op_color = "#22c55e" if working else "#ef4444"
                st.html(f"""
                <div class="metric-item">
                    <div class="m-val" style="color:{op_color};">
                        {'Active' if working else 'Offline'}
                    </div>
                    <div class="m-lbl">Panel Status</div>
                </div>
                """)
            with m3:
                st.html(f"""
                <div class="metric-item">
                    <div class="m-val" style="color:{severity_color};">{sol.get('severity','–')}</div>
                    <div class="m-lbl">Severity</div>
                </div>
                """)

            st.markdown("<br>", unsafe_allow_html=True)

            # ── Tabs ───────────────────────────────────────────────────────────
            tab_diag, tab_probs = st.tabs(["Diagnostics & Solution", "Confidence Breakdown"])

            with tab_diag:
                # Root cause
                st.html(f"""
                <div class="info-block">
                    <span class="material-icons-round">search</span>
                    <div class="info-block-body">
                        <div class="ib-label">Root Cause</div>
                        <div class="ib-val">{sol.get('cause','–')}</div>
                    </div>
                </div>
                """)

                # Performance impact
                st.html(f"""
                <div class="info-block">
                    <span class="material-icons-round">trending_down</span>
                    <div class="info-block-body">
                        <div class="ib-label">Performance Impact</div>
                        <div class="ib-val">{sol.get('performance_impact','–')}</div>
                    </div>
                </div>
                """)

                # Urgency
                st.html(f"""
                <div class="info-block">
                    <span class="material-icons-round">schedule</span>
                    <div class="info-block-body">
                        <div class="ib-label">Urgency</div>
                        <div class="ib-val">{sol.get('urgency','–')}</div>
                    </div>
                </div>
                """)

                # Action steps
                st.html("""
                <div class="sec-label" style="margin-top:0.5rem;">
                    <span class="material-icons-round">task_alt</span>
                    Recommended Actions
                </div>
                """)
                for i, action in enumerate(sol.get("actions", []), 1):
                    st.html(f"""
                    <div class="action-step">
                        <div class="action-num">{i}</div>
                        <div>{action}</div>
                    </div>
                    """)

                # Pro Tip
                if sol.get("pro_tip"):
                    st.html(f"""
                    <div class="pro-tip">
                        <span class="material-icons-round">lightbulb</span>
                        <div><strong>Tip:</strong> {sol['pro_tip']}</div>
                    </div>
                    """)

            with tab_probs:
                st.html("""
                <div class="sec-label">
                    <span class="material-icons-round">bar_chart</span>
                    Confidence across all classes
                </div>
                """)
                for cls_name, prob in all_probs:
                    is_top    = cls_name == label
                    bar_color = SOLUTIONS[cls_name]["severity_color"] if is_top else BORDER_ALT
                    st.html(f"""
                    <div class="prob-row">
                        <div class="prob-name">{cls_name}</div>
                        <div class="prob-track">
                            <div class="prob-fill" style="width:{prob*100:.1f}%;background:{bar_color};"></div>
                        </div>
                        <div class="prob-pct">{prob:.1%}</div>
                    </div>
                    """)


# ═══════════════════════════════════════════════════════════════════════════════
# FOOTER
# ═══════════════════════════════════════════════════════════════════════════════
st.html("""<hr>""")
st.html("""
<div class="sys-footer">
    <span>Solar Vision AI</span>
    <span class="footer-sep">·</span>
    <span>EfficientNetB0 Transfer Learning</span>
    <span class="footer-sep">·</span>
    <span>6-Class Defect Classification</span>
    <span class="footer-sep">·</span>
    <span>Industrial Solar Field Diagnostics</span>
</div>
""")