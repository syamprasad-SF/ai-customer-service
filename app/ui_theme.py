"""Shared look-and-feel for this platform-engineering fork (Streamlit apps)."""
import streamlit as st

PLATFORM_BRAND = "SF Platform Lab"
PRODUCT_LINE = "Intelligent service desk"
ACCENT = "#14B8A6"
ACCENT_DARK = "#0F766E"
SURFACE = "#0C1222"
MUTED = "#94A3B8"

CUSTOMER_ICON = "◆"
ASSISTANT_ICON = "✦"
DESK_ICON = "⬡"
KPI_ICON = "◎"


def inject_theme() -> None:
    st.markdown(
        f"""
<style>
  @import url('https://fonts.googleapis.com/css2?family=DM+Sans:ital,opsz,wght@0,9..40,400;0,9..40,600;0,9..40,700;1,9..40,400&display=swap');
  html, body, [class*="css"] {{ font-family: "DM Sans", -apple-system, BlinkMacSystemFont, sans-serif !important; }}
  .block-container {{ padding-top: 1.25rem; max-width: 1100px; }}
  [data-testid="stSidebar"] {{
    background: linear-gradient(180deg, {SURFACE} 0%, #111827 100%);
    border-right: 1px solid rgba(20, 184, 166, 0.35);
  }}
  [data-testid="stSidebar"] * {{ color: #E2E8F0 !important; }}
  [data-testid="stSidebar"] .stMarkdown h1, [data-testid="stSidebar"] .stMarkdown h2, [data-testid="stSidebar"] .stMarkdown h3 {{
    color: {ACCENT} !important; letter-spacing: 0.06em; text-transform: uppercase; font-size: 0.72rem !important;
  }}
  .sf-hero {{
    background: linear-gradient(135deg, {SURFACE} 0%, #134E4A 55%, {ACCENT_DARK} 100%);
    border-radius: 14px; padding: 1.1rem 1.35rem; margin-bottom: 1.1rem;
    border: 1px solid rgba(20, 184, 166, 0.4);
    box-shadow: 0 12px 32px rgba(15, 23, 42, 0.18);
  }}
  .sf-hero h1 {{ color: #F8FAFC !important; font-size: 1.55rem !important; margin: 0 0 0.35rem 0 !important; font-weight: 700 !important; }}
  .sf-hero p {{ color: {MUTED}; margin: 0; font-size: 0.92rem; }}
  .sf-pill {{
    display: inline-block; background: rgba(20, 184, 166, 0.15); color: {ACCENT};
    border: 1px solid rgba(20, 184, 166, 0.45); border-radius: 999px;
    padding: 0.2rem 0.65rem; font-size: 0.68rem; font-weight: 700; letter-spacing: 0.08em;
    text-transform: uppercase; margin-bottom: 0.55rem;
  }}
  div[data-testid="stMetric"] {{
    background: #F8FAFC; border: 1px solid #E2E8F0; border-radius: 12px; padding: 0.65rem 0.75rem;
  }}
  .stButton > button[kind="primary"] {{
    background: {ACCENT_DARK} !important; border-color: {ACCENT} !important;
  }}
</style>
""",
        unsafe_allow_html=True,
    )


def hero(title: str, subtitle: str, pill: str = "Platform demo") -> None:
    st.markdown(
        f'<div class="sf-hero"><span class="sf-pill">{pill}</span>'
        f"<h1>{title}</h1><p>{subtitle}</p></div>",
        unsafe_allow_html=True,
    )