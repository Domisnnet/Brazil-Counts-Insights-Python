import sys
import json
import urllib.request
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st
from data_model import load_data, resumo_por_regiao, kpis

C = {
    "bg": "#0d1117", "card": "#161b22", "accent": "#00A8FF",
    "text": "#c9d1d9", "border": "#30363d",
    "danger": "#ff5555", "success": "#22c55e", "warning": "#fbbf24",
}

REGION_COLORS = {
    "Norte": "#00A8FF", "Nordeste": "#fbbf24",
    "Centro-Oeste": "#a78bfa", "Sudeste": "#ff5555", "Sul": "#22c55e",
}

PLOTLY_THEME = dict(
    paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
    font=dict(family="Inter, system-ui, sans-serif", color="#c9d1d9", size=12),
    margin=dict(l=20, r=20, t=50, b=20),
    hoverlabel=dict(bgcolor="#161b22", bordercolor="#00A8FF", font_color="#fff"),
)

GEOJSON_PATH = Path(__file__).resolve().parents[2] / "data" / "raw" / "br_states.geojson"
GEOJSON_URL = "https://raw.githubusercontent.com/giuliano-macedo/geodata-br-states/main/geojson/br_states.json"

st.set_page_config(
    page_title="Brazil Counts", page_icon="🇧🇷",
    layout="wide", initial_sidebar_state="collapsed",
)


# ─── CSS com responsividade ───
def render_css():
    st.html("""
    <style>
      header[data-testid="stHeader"], [data-testid="stToolbar"],
      [data-testid="stDecoration"], [data-testid="stStatusWidget"]
      { display: none !important; height: 0 !important; }
      .stApp > header { display: none !important; }
      html, body {
        margin: 0 !important; padding: 0 !important;
        overflow-x: hidden !important; max-width: 100vw !important;
      }
      .stApp {
        margin-top: 0 !important;
        background: linear-gradient(135deg, #0d1117 50%, #1e293b 100%);
        overflow-x: hidden !important; max-width: 100vw !important;
      }
      .block-container {
        padding-top: 0 !important; padding-bottom: 0 !important;
        margin-top: 0 !important;
      }
      .custom-header {
        display: flex; align-items: center; justify-content: space-between;
        width: 100vw; height: 88px; padding: 0 40px;
        margin-left: calc(-50vw + 50%); margin-bottom: 28px;
        background: rgba(10, 15, 30, 0.95);
        border-bottom: 2px solid rgba(0, 168, 255, 0.5);
        box-sizing: border-box; backdrop-filter: blur(8px); z-index: 999;
      }
      .header-left { display: flex; align-items: center; gap: 18px; }
      .epic-logo {
        display: flex; align-items: center; justify-content: center;
        width: 56px; height: 56px; border-radius: 16px;
        background: linear-gradient(135deg, rgba(0,168,255,0.2), rgba(34,197,94,0.2));
        border: 2px solid rgba(0, 168, 255, 0.8);
        box-shadow: 0 0 24px rgba(0, 168, 255, 0.4);
        animation: pulse 2.6s infinite; flex-shrink: 0; font-size: 30px;
      }
      .header-title {
        font-size: 22px; font-weight: 900; letter-spacing: 0.5px;
        background: linear-gradient(90deg, #fff 0%, #00A8FF 100%);
        -webkit-background-clip: text; -webkit-text-fill-color: transparent;
      }
      .header-sub {
        font-size: 11px; color: #94a3b8; letter-spacing: 1.5px;
        text-transform: uppercase; margin-top: 2px;
      }
      .pill {
        font-size: 11px; font-weight: 700; padding: 8px 16px;
        border-radius: 999px; border: 1px solid rgba(255,255,255,0.2);
        background: rgba(255,255,255,0.06); color: #cbd5e1;
      }
      .pill-gold { color: #fbbf24; border-color: rgba(245,158,11,0.35); background: rgba(245,158,11,0.18); }
      .pill-green { color: #4ade80; border-color: rgba(34,197,94,0.35); background: rgba(34,197,94,0.18); }
      .hero {
        padding: 22px 24px; border-radius: 18px;
        background: linear-gradient(90deg, rgba(0,168,255,0.18), rgba(34,197,94,0.12));
        border: 1px solid rgba(0,168,255,0.3);
        margin-bottom: 1.5rem; animation: fadeIn .5s ease-out;
      }
      .hero h2 { margin: 0; font-size: 26px; color: #fff; }
      .hero p  { margin: 6px 0 0 0; color: #cbd5e1; font-size: 14px; }
      .kpi-card {
        display: flex; align-items: center; gap: 16px;
        padding: 18px 20px; border-radius: 14px;
        background: #161b22; border: 1px solid #30363d;
        border-left: 4px solid var(--accent, #00A8FF);
        transition: transform .2s, box-shadow .2s;
        animation: fadeIn .5s ease-out;
      }
      .kpi-card:hover { transform: translateY(-3px); box-shadow: 0 10px 28px rgba(0,168,255,0.2); }
      .kpi-icon {
        display: flex; align-items: center; justify-content: center;
        width: 46px; height: 46px; border-radius: 12px;
        background: rgba(255,255,255,0.05); font-size: 22px;
      }
      .kpi-label {
        font-size: 11px; letter-spacing: 1.1px; text-transform: uppercase;
        color: #94a3b8; font-weight: 700;
      }
      .kpi-value { font-size: 24px; font-weight: 900; color: #fff; line-height: 1.1; }
      .kpi-delta { font-size: 12px; font-weight: 600; color: #4ade80; }

      div[class*="st-key-card_bi_"] {
        padding: 22px 24px !important; border-radius: 18px !important;
        background: linear-gradient(90deg, rgba(0,168,255,0.18), rgba(34,197,94,0.12)) !important;
        border: 1px solid rgba(0,168,255,0.3) !important;
        box-shadow: 0 0 40px rgba(0,168,255,0.1) !important;
        overflow: hidden !important;
      }
      div[class*="st-key-card_bi_"] div[data-testid="stVerticalBlockBorderWrapper"],
      div[class*="st-key-card_bi_"] div[data-testid="stVerticalBlock"]
      { background: transparent !important; border: none !important; }

      div[data-testid="stPlotlyChart"] { background: transparent !important; padding: 0 !important; }

      .insight-box {
        display: flex; align-items: flex-start; gap: 12px;
        padding: 14px 18px; margin-top: 12px; border-radius: 12px;
        background: rgba(0,168,255,0.08); border: 1px solid rgba(0,168,255,0.3);
        color: #cbd5e1; font-size: 13px;
      }
      .insight-box strong { color: #00A8FF; }

      .custom-footer {
        display: flex; align-items: center; justify-content: flex-start;
        width: 100%; height: 88px; padding: 0 40px; margin-top: 40px;
        background: rgba(10, 15, 30, 0.95);
        border-top: 2px solid rgba(0,168,255,0.5);
        box-sizing: border-box;
      }
      .footer-left { display: flex; align-items: center; gap: 18px; }
      .footer-logo {
        display: flex; align-items: center; justify-content: center;
        width: 56px; height: 56px; border-radius: 16px;
        background: linear-gradient(135deg, rgba(0,168,255,0.2), rgba(34,197,94,0.2));
        box-shadow: 0 0 24px rgba(0,168,255,0.4);
        animation: pulse 2.6s infinite; font-size: 30px;
      }
      .footer-title {
        font-size: 22px; font-weight: 900;
        background: linear-gradient(90deg, #fff 0%, #00A8FF 100%);
        -webkit-background-clip: text; -webkit-text-fill-color: transparent;
      }
      .footer-sub { font-size: 11px; color: #94a3b8; letter-spacing: 1.5px; margin-top: 2px; }

      /* Radio de visualização (Gráficos vs Mapa) */
      div[role="radiogroup"] {
        display: flex !important;
        gap: 8px !important;
        flex-wrap: nowrap !important;
      }
      div[role="radiogroup"] label {
        background: rgba(255,255,255,0.05) !important;
        border: 1px solid rgba(255,255,255,0.15) !important;
        border-radius: 999px !important;
        padding: 8px 16px !important;
        font-size: 13px !important;
        font-weight: 600 !important;
        transition: all .2s ease !important;
      }
      div[role="radiogroup"] label:hover {
        background: rgba(0,168,255,0.1) !important;
        border-color: rgba(0,168,255,0.4) !important;
      }

      /* Responsividade */
      @media (max-width: 1024px) {
        .custom-header { padding: 0 24px; }
        .header-title { font-size: 18px; }
        .kpi-value { font-size: 20px; }
      }
      @media (max-width: 768px) {
        .custom-header {
          height: auto; min-height: 72px;
          padding: 12px 16px; flex-wrap: wrap; gap: 10px;
        }
        .header-sub { display: none; }
        .header-title { font-size: 16px; }
        .epic-logo { width: 44px; height: 44px; font-size: 22px; }
        .pill { padding: 6px 12px; font-size: 10px; }
        .kpi-card { padding: 14px 16px; gap: 12px; }
        .kpi-icon { width: 38px; height: 38px; font-size: 18px; }
        .kpi-value { font-size: 18px; }
        .kpi-label { font-size: 10px; letter-spacing: .8px; }
        .hero { padding: 16px; }
        .hero h2 { font-size: 20px; }
        .hero p { font-size: 12px; }
        div[class*="st-key-card_bi_"] { padding: 16px !important; }
        div[data-testid="stPlotlyChart"] { min-height: 280px; }
        .custom-footer { height: auto; padding: 16px; margin-top: 24px; }
        .footer-title { font-size: 16px; }
        .footer-sub { font-size: 10px; }
        .footer-logo { width: 44px; height: 44px; font-size: 22px; }
        div[role="radiogroup"] label {
          padding: 6px 12px !important; font-size: 12px !important;
        }
      }
      @media (max-width: 480px) {
        .custom-header { padding: 10px 12px; }
        .header-title { font-size: 14px; }
        .kpi-card { flex-direction: column; align-items: flex-start; padding: 12px; }
        .kpi-value { font-size: 16px; }
        .pill { display: none; }
      }

      @keyframes pulse {
        0%   { box-shadow: 0 0 12px rgba(0,168,255,0.3); }
        50%  { box-shadow: 0 0 28px rgba(0,168,255,0.7); }
        100% { box-shadow: 0 0 12px rgba(0,168,255,0.3); }
      }
      @keyframes fadeIn {
        from { opacity: 0; transform: translateY(6px); }
        to   { opacity: 1; transform: translateY(0); }
      }
    </style>"""
  )


# ─── GeoJSON ───
@st.cache_data(show_spinner=False)
def load_geojson():
    if not GEOJSON_PATH.exists():
        st.warning(
            "⚠️ GeoJSON não encontrado em `data/raw/br_states.geojson`. "
            "Rode `python download_geojson.py` na raiz do projeto "
            "(ou adicione o script ao buildCommand no Render)."
        )
        return None
    with open(GEOJSON_PATH, "r", encoding="utf-8") as f:
        return json.load(f)


# ─── Componentes visuais ───
def render_header():
    st.html("""
    <div class="custom-header">
      <div class="header-left">
        <div class="epic-logo">🇧🇷</div>
        <div>
          <div class="header-title">Brazil Counts</div>
          <div class="header-sub">População dos Estados • IBGE 2024</div>
        </div>
      </div>
      <div style="display:flex; gap:8px;">
        <div class="pill pill-gold">Streamlit</div>
        <div class="pill">Plotly</div>
        <div class="pill pill-green">Python 3</div>
      </div>
    </div>""")


def render_hero():
    st.html("""
    <div class="hero">
      <h2>Panorama Demográfico 🇧🇷</h2>
      <p>Explore a distribuição populacional por estado e região — filtre, compare e descubra padrões em tempo real.</p>
    </div>""")


def render_footer():
    st.html("""
    <div class="custom-footer">
      <div class="footer-left">
        <div class="footer-logo">🇧🇷</div>
        <div>
          <div class="footer-title">Brazil Counts</div>
          <div class="footer-sub">© 2026 — Fonte: IBGE Estimativas 2024</div>
        </div>
      </div>
    </div>""")


def render_kpis(df):
    k = kpis(df)
    cols = st.columns(4)
    dados = [
        ("👥", "População Total", f"{k['total_mi']:.1f} mi", f"{k['num_estados']} estados", C["accent"]),
        ("🏆", "Maior Estado", k["maior_estado"], f"{k['maior_pop']/1e6:.1f} mi hab.", C["danger"]),
        ("🌱", "Menor Estado", k["menor_estado"], f"{k['menor_pop']/1e6:.1f} mi hab.", C["warning"]),
        ("🗺️", "Região Top", k["regiao_top"], f"{k['regiao_top_pop']/1e6:.1f} mi hab.", C["success"]),
    ]
    for col, (icon, label, value, sub, cor) in zip(cols, dados):
        with col:
            st.html(f"""
            <div class="kpi-card" style="--accent:{cor};">
              <div class="kpi-icon">{icon}</div>
              <div>
                <div class="kpi-label">{label}</div>
                <div class="kpi-value">{value}</div>
                <div class="kpi-delta">{sub}</div>
              </div>
            </div>""")


# ─── Gráficos ───
def build_bar(df, top_n=10):
    top = df.nlargest(top_n, "populacao").sort_values("populacao")
    fig = go.Figure(go.Bar(
        x=top["populacao_mi"], y=top["estado"], orientation="h",
        marker=dict(
            color=top["populacao_mi"],
            colorscale=[[0, "#22c55e"], [0.5, "#00A8FF"], [1, "#a78bfa"]],
            line=dict(color="rgba(255,255,255,0.1)", width=0.5),
        ),
        hovertemplate="<b>%{y}</b><br>%{x:.2f} mi hab.<extra></extra>",
    ))
    fig.update_layout(**PLOTLY_THEME)
    fig.update_layout(
        title=dict(text=f"Top {top_n} Estados mais Populosos", font=dict(size=15, color="#fff"), x=0),
        height=420, showlegend=False,
    )
    fig.update_xaxes(title="População (milhões)", gridcolor="rgba(255,255,255,0.1)")
    fig.update_yaxes(gridcolor="rgba(255,255,255,0.05)")
    return fig


def build_bubble(df):
    res = resumo_por_regiao(df)
    fig = go.Figure()
    for _, row in res.iterrows():
        fig.add_trace(go.Scatter(
            x=[row["populacao"] / 1e6],
            y=[row["regiao"]],
            mode="markers+text",
            marker=dict(
                size=[row["populacao"] / 1e5],
                color=REGION_COLORS.get(row["regiao"], "#00A8FF"),
                line=dict(color="rgba(255,255,255,0.5)", width=1.5),
                opacity=0.85,
            ),
            text=[f"{row['populacao']/1e6:.1f} mi"],
            textposition="middle center",
            textfont=dict(color="white", size=11, weight="bold"),
            hovertemplate=f"<b>{row['regiao']}</b><br>{row['populacao']/1e6:.1f} mi hab.<extra></extra>",
            showlegend=False,
        ))
    fig.update_layout(**PLOTLY_THEME)
    fig.update_layout(
        title=dict(text="Regiões — Bolhas por População", font=dict(size=15, color="#fff"), x=0),
        height=420,
        xaxis=dict(title="População (milhões)", showgrid=True, gridcolor="rgba(255,255,255,0.1)"),
        yaxis=dict(title="", showgrid=False),
    )
    return fig


def build_choropleth(df, geojson):
    fig = px.choropleth(
        df,
        geojson=geojson,
        locations="sigla",
        featureidkey="properties.sigla",
        color="populacao_mi",
        color_continuous_scale=[
            [0.0, "rgba(0,168,255,0.15)"],
            [0.5, "#00A8FF"],
            [1.0, "#22c55e"],
        ],
        hover_name="estado",
        hover_data={"populacao_mi": ":.2f", "regiao": True, "sigla": False},
        labels={"populacao_mi": "População (mi)", "regiao": "Região"},
    )
    fig.update_geos(
        fitbounds="locations",
        visible=False,
        bgcolor="rgba(0,0,0,0)",
        showcountries=False,
        showcoastlines=False,
        showland=False,
    )
    fig.update_layout(**PLOTLY_THEME)
    fig.update_layout(
        title=dict(text="Mapa de Calor — População por Estado", font=dict(size=15, color="#fff"), x=0),
        height=520,
        coloraxis_colorbar=dict(
            title="Milhões",
            tickfont=dict(color="#c9d1d9"),
            titlefont=dict(color="#c9d1d9"),
        ),
    )
    return fig


def build_treemap(df):
    res = resumo_por_regiao(df)
    fig = px.treemap(
        res, path=["regiao"], values="populacao",
        color="regiao", color_discrete_map=REGION_COLORS,
    )
    fig.update_traces(
        textinfo="label+percent entry",
        textfont=dict(color="#fff", size=13),
        hovertemplate="<b>%{label}</b><br>%{value:,.0f} hab.<extra></extra>",
    )
    fig.update_layout(**PLOTLY_THEME)
    fig.update_layout(
        title=dict(text="Treemap — Regiões por População", font=dict(size=15, color="#fff"), x=0),
        height=400,
    )
    return fig


def gerar_insight(df, k):
    top = df.nlargest(3, "populacao")
    return (
        f"Os 3 estados mais populosos (<strong>{', '.join(top['estado'])}</strong>) "
        f"concentram <strong>{top['populacao'].sum()/df['populacao'].sum()*100:.1f}%</strong> "
        f"da população brasileira. A região <strong>{k['regiao_top']}</strong> lidera com "
        f"<strong>{k['regiao_top_pop']/1e6:.1f} milhões</strong> de habitantes."
    )


# ─── Dashboard ───
def render_dashboard(df, geojson):
    st.markdown(
        '<div style="display:flex;justify-content:space-between;padding-bottom:12px;'
        'margin-bottom:8px;border-bottom:1px solid rgba(255,255,255,0.18);">'
        '<div><h3 style="margin:0;font-size:18px;color:#fff;">🎛 Brazil Counts Command Center</h3>'
        '<span style="font-size:11px;letter-spacing:1.2px;color:#cbd5e1;text-transform:uppercase;">'
        'Dashboard • Distribuição Populacional</span></div>'
        '<div class="pill pill-gold">LIVE</div></div>',
        unsafe_allow_html=True,
    )

    col_filtro, col_btn = st.columns([3, 1])
    with col_filtro:
        regioes = ["Todas"] + sorted(df["regiao"].unique().tolist())
        regiao_sel = st.selectbox("Filtrar por Região", regioes, index=0)
    with col_btn:
        st.markdown('<div style="height: 28px;"></div>', unsafe_allow_html=True)
        st.button("🔥 ATUALIZAR")

    if regiao_sel != "Todas":
        df_view = df[df["regiao"] == regiao_sel].copy()
    else:
        df_view = df.copy()

    k = kpis(df_view)
    if k:
        render_kpis(df_view)

    # Seletor de visualização (mobile-first)
    modo_visual = st.radio(
        "Visualização",
        ["📊 Gráficos", "🗺️ Mapa"],
        horizontal=True,
        label_visibility="collapsed",
        key="modo_visual"
    )

    if modo_visual == "🗺️ Mapa" and geojson is not None:
        with st.container(border=True, key="card_bi_map"):
            st.html(f"""
            <div style="padding:0 0 12px 0;margin-bottom:8px;border-bottom:1px solid rgba(255,255,255,0.2);">
              <h3 style="margin:0 0 5px 0;color:#fff;font-size:20px;">🗺️ Mapa de Calor: <span style="color:#00A8FF;">{regiao_sel}</span></h3>
              <p style="color:#cbd5e1;font-size:13px;margin:0;">{len(df_view)} estados • Hover para detalhes</p>
            </div>""")
            st.plotly_chart(build_choropleth(df_view, geojson), use_container_width=True)
    else:
        with st.container(border=True, key="card_bi_main"):
            st.html(f"""
            <div style="padding:0 0 12px 0;margin-bottom:8px;border-bottom:1px solid rgba(255,255,255,0.2);">
              <h3 style="margin:0 0 5px 0;color:#fff;font-size:20px;">📊 Análise Dinâmica: <span style="color:#00A8FF;">{regiao_sel}</span></h3>
              <p style="color:#cbd5e1;font-size:13px;margin:0;">{len(df_view)} estados • Zoom / Hover nos gráficos</p>
            </div>""")
            col_bar, col_bubble = st.columns([2, 1])
            with col_bar:
                st.plotly_chart(build_bar(df_view), use_container_width=True)
            with col_bubble:
                st.plotly_chart(build_bubble(df_view), use_container_width=True)

        st.html(f'<div class="insight-box"><div style="font-size:20px;">💡</div>'
                f'<div><strong>Insight automático:</strong> {gerar_insight(df_view, k)}</div></div>')

        with st.container(border=True, key="card_bi_extra"):
            st.plotly_chart(build_treemap(df_view), use_container_width=True)

    with st.expander("📋 Ranking Completo (abrir)", expanded=False):
        tabela = df_view[["estado", "sigla", "capital", "regiao", "populacao_mi"]].copy()
        tabela["populacao_mi"] = tabela["populacao_mi"].round(2)
        tabela["% do Brasil"] = (tabela["populacao_mi"] / df["populacao_mi"].sum() * 100).round(1)
        tabela = tabela.sort_values("populacao_mi", ascending=False).reset_index(drop=True)
        tabela.columns = ["Estado", "Sigla", "Capital", "Região", "População (mi)", "% do Brasil"]
        st.dataframe(tabela, use_container_width=True, hide_index=True)


# ─── Fluxo principal ───
render_css()
render_header()
render_hero()

try:
    df = load_data()
except FileNotFoundError as e:
    st.error(f"❌ {e}")
    st.stop()

geojson = load_geojson()

render_dashboard(df, geojson)
render_footer()
