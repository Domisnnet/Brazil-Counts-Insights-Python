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
  "accent": "#00A8FF",
  "border": "#30363d",
  "bg": "#0d1117", 
  "card": "#161b22", 
  "danger": "#ff5555", 
  "success": "#22c55e",
  "text": "#c9d1d9", 
  "warning": "#fbbf24"
}

REGION_COLORS = {
  "Centro-Oeste": "#a78bfa", 
  "Norte": "#00A8FF", 
  "Nordeste": "#fbbf24",
  "Sudeste": "#ff5555", 
  "Sul": "#22c55e"
}

PLOTLY_THEME = dict(
  paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
  font=dict(family="Inter, system-ui, sans-serif", color="#c9d1d9", size=12),
  margin=dict(l=20, r=20, t=50, b=20),
  hoverlabel=dict(bgcolor="#161b22", bordercolor="#00A8FF", font_color="#fff")
)

GEOJSON_PATH = Path(__file__).resolve().parents[2] / "data" / "raw" / "br_states.geojson"

st.set_page_config(
  page_title="Brazil Counts", page_icon="🇧🇷", layout="wide", initial_sidebar_state="collapsed"
)

# ─── CSS ───
def render_css():
  st.html("""
    <style>
      header[data-testid="stHeader"], [data-testid="stToolbar"],
      [data-testid="stDecoration"], [data-testid="stStatusWidget"]
      { display: none !important; height: 0 !important; }
      .stApp > header { display: none !important; }
      html, body { margin: 0; padding: 0; overflow-x: hidden; }
      .stApp {
        margin-top: 0 !important;
        background: linear-gradient(135deg, #0d1117 50%, #1e293b 100%);
      }
      .block-container { 
        padding-top: 0 !important; padding-bottom: 0 !important; margin-top: 0 !important; 
      }
      .custom-header {
        display: flex; 
        align-items: center; 
        justify-content: space-between;
        width: 100vw; 
        height: 88px; 
        padding: 0 40px;
        margin-left: calc(-50vw + 50%); 
        margin-bottom: 28px;
        background: rgba(10, 15, 30, 0.9);
        border-bottom: 3px solid rgba(0, 168, 255, 0.5);
        box-sizing: border-box; 
        backdrop-filter: blur(8px); 
        z-index: 999;
      }
      .header-left { display: flex; align-items: center; gap: 18px; }
      .epic-logo {
        display: flex; 
        align-items: center; 
        justify-content: center;
        width: 56px; 
        height: 56px; 
        border-radius: 16px;
        background: linear-gradient(135deg, rgba(0,168,255,0.2), rgba(34,197,94,0.2));
        border: 3px solid rgba(0, 168, 255, 0.8);
        box-shadow: 0 0 24px rgba(0, 168, 255, 0.4);
        animation: pulse 2.6s infinite; 
        flex-shrink: 0; 
        font-size: 30px;
      }
      .header-title {
        font-size: 22px; 
        font-weight: 900;
        background: linear-gradient(90deg, #fff 0%, #00A8FF 100%);
        -webkit-background-clip: text; 
        -webkit-text-fill-color: transparent;
      }
      .header-sub { font-size: 11px; color: #94a3b8; letter-spacing: 1.5px; margin-top: 2px; }
      .pill {
        font-size: 11px; 
        font-weight: 700; 
        padding: 8px 16px;
        border-radius: 999px; border: 3px solid rgba(255,255,255,0.3);
        background: rgba(255,255,255,0.06); 
        color: #cbd5e1;
      }
      .pill-gold { 
        color: #fbbf24; border-color: rgba(245,158,11,0.35); background: rgba(245,158,11,0.18); 
      }
      .pill-green { 
        color: #4ade80; border-color: rgba(34,197,94,0.35); background: rgba(34,197,94,0.18); 
      }
      .hero {
        padding: 22px 24px; 
        border-radius: 18px;
        background: linear-gradient(90deg, rgba(0,168,255,0.18), rgba(34,197,94,0.12));
        border: 3px solid rgba(0,168,255,0.5);
        margin-bottom: 1.5rem; 
        animation: fadeIn .5s ease-out;
      }
      .hero h2 { margin: 0; font-size: 26px; color: #fff; }
      .hero p  { margin: 6px 0 0 0; color: #cbd5e1; font-size: 14px; }
      .kpi-card {
        display: flex; 
        align-items: center; 
        gap: 16px;
        padding: 18px 20px; 
        border-radius: 14px;
        background: #161b22; 
        border: 3px solid #30363d;
        border-left: 4px solid var(--accent, #00A8FF);
        transition: transform .2s, box-shadow .2s;
        animation: fadeIn .5s ease-out;
      }
      .kpi-card:hover { transform: translateY(-3px); box-shadow: 0 10px 28px rgba(0,168,255,0.2); }
      .kpi-icon {
        display: flex; 
        align-items: center; 
        justify-content: center;
        width: 46px; 
        height: 46px; 
        border-radius: 12px;
        background: rgba(255,255,255,0.05); 
        font-size: 22px;
      }
      .kpi-label { 
        font-size: 11px; 
        letter-spacing: 1.1px; 
        text-transform: uppercase; 
        color: #94a3b8; 
        font-weight: 700; 
      }
      .kpi-value { font-size: 24px; font-weight: 900; color: #fff; line-height: 1.1; }
      .kpi-delta { font-size: 12px; font-weight: 600; color: #4ade80; }
      div[class*="st-key-card_bi_"] {
        padding: 22px 24px !important; 
        border-radius: 18px !important;
        background: linear-gradient(90deg, rgba(0,168,255,0.18), rgba(34,197,94,0.12)) !important;
        border: 3px solid rgba(0,168,255,0.5) !important;
        box-shadow: 0 0 40px rgba(0,168,255,0.1) !important;
        overflow: hidden !important;
      }
      div[class*="st-key-card_bi_"] div[data-testid="stVerticalBlockBorderWrapper"],
      div[class*="st-key-card_bi_"] div[data-testid="stVerticalBlock"] { background: transparent !important; border: none !important; }
      div[data-testid="stPlotlyChart"] { background: transparent !important; padding: 0 !important; }
      .insight-box {
        display: flex; 
        align-items: flex-start; 
        gap: 12px;
        padding: 14px 18px; 
        margin-top: 12px; 
        border-radius: 12px;
        background: rgba(0,168,255,0.08); 
        border: 3px solid rgba(0,168,255,0.5);
        color: #cbd5e1; 
        font-size: 13px;
      }
      .insight-box strong { color: #00A8FF; }
      .custom-footer {
        display: flex; 
        align-items: center; 
        justify-content: space-around;
        width: 100vw; 
        height: 88px; 
        padding: 0 40px;
        margin-left: calc(-50vw + 50%); 
        margin-top: 40px;
        background: rgba(10, 15, 30, 0.95);
        border-top: 2px solid rgba(0,168,255,0.5);
        box-sizing: border-box;
      }
      .footer-left { display: flex; align-items: center; gap: 18px; }
      .footer-logo {
        display: flex; 
        align-items: center; 
        justify-content: center;
        width: 56px; 
        height: 56px; 
        border-radius: 16px;
        background: linear-gradient(135deg, rgba(0,168,255,0.2), rgba(34,197,94,0.2));
        box-shadow: 0 0 24px rgba(0,168,255,0.4);
        animation: pulse 2.6s infinite; font-size: 30px;
      }
      .footer-title { 
        font-size: 22px; 
        font-weight: 900; 
        background: linear-gradient(90deg, #fff 0%, #00A8FF 100%); 
        -webkit-background-clip: text; 
        -webkit-text-fill-color: transparent; 
      }
      .footer-sub { 
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 11px; 
        color: #94a3b8; 
        letter-spacing: 1.5px; 
        margin-top: 5px; 
      }
      div[role="radiogroup"] { 
        display: flex !important; gap: 8px !important; flex-wrap: nowrap !important; 
      }
      div[role="radiogroup"] label {
        background: rgba(255,255,255,0.05) !important;
        border: 3px solid rgba(255,255,255,0.5) !important;
        border-radius: 999px !important;
        padding: 8px 16px !important; 
        font-size: 13px !important; 
        font-weight: 600 !important;
        transition: all .2s ease !important;
      }
      div[role="radiogroup"] label:hover { 
        background: rgba(0,168,255,0.1) !important; border-color: rgba(0,168,255,0.4) !important; 
      }
      @keyframes pulse { 
        0%,100% { box-shadow: 0 0 12px rgba(0,168,255,0.3); } 
        50% { box-shadow: 0 0 28px rgba(0,168,255,0.7); } 
      }
      @keyframes fadeIn { 
        from { opacity: 0; transform: translateY(6px); } 
        to { opacity: 1; transform: translateY(0); } 
      }
    </style>"""
  )

# ─── GeoJSON ───
@st.cache_data(show_spinner=False)
def load_geojson():
  if not GEOJSON_PATH.exists(): st.warning("⚠️ GeoJSON não encontrado em `data/raw/br_states.geojson`.")
  return None
  with open(GEOJSON_PATH, "r", encoding="utf-8") as f: return json.load(f)

# ─── Componentes visuais ───
def render_header():
  st.html(f"""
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
    </div>"""
  )

def render_hero():
  st.html(f"""
    <div class="hero">
      <h2>Panorama Demográfico 🗺️</h2>
      <p>
        Explore a distribuição populacional por estado e região — filtre , compare e descubra padrões em tempo real.
      </p>
    </div>"""
  )

def render_footer():
  st.html(f"""
    <div class="custom-footer">
      <div class="footer-left">
        <div class="footer-logo">🇧🇷</div>
        <div>
          <div class="footer-title">© Brazil Counts 2026 - Todos os Direitos Reservados</div>
          <div class="footer-sub">🗺️ Fonte: IBGE Estimativas de 2024</div>
        </div>
      </div>
    </div>"""
  )

def render_kpis(df):
  k = kpis(df)
  cols = st.columns(4)
  dados = [
    ("👥", "População Total:", f"{k['total_mi']:.1f} Milhões", f"{k['num_estados']} Estados", 
     C["accent"]
    ),
    ("🏆", "Maior Estado:", k["maior_estado"], f"{k['maior_pop']/1e6:.1f} Milhões de habitantes.", 
      C["danger"]
    ),
    ("🌱", "Menor Estado:", k["menor_estado"], f"{k['menor_pop']/1e6:.1f} Milhões de habitantes.", 
      C["warning"]
    ),
    ("🗺️", "Região Top:", k["regiao_top"], f"{k['regiao_top_pop']/1e6:.1f} Milhões de habitantes.", 
      C["success"]
    )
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
        </div>"""
      )

# ─── Gráficos ───
def build_bar(df, top_n=10):
  top = df.nlargest(top_n, "populacao").sort_values("populacao")
  fig = go.Figure(go.Bar(x=top["populacao_mi"], y=top["estado"], orientation="h",
    marker=dict(
      color=top["populacao_mi"],
      colorscale=[[0, "#22c55e"], [0.5, "#00A8FF"], [1, "#a78bfa"]],
      line=dict(color="rgba(255,255,255,0.1)", width=0.5)
    ),
    hovertemplate="<b>%{y}</b><br>%{x:.2f} Milhões de Habitates.<extra></extra>"
  ))
  fig.update_layout(**PLOTLY_THEME)
  fig.update_layout(
    title=dict(text=f"Top {top_n} Estados", font=dict(size=15, color="#fff"), x=0),
    height=420, showlegend=False,
    xaxis=dict(title="População - Milhões", gridcolor="rgba(255,255,255,0.1)"),
    yaxis=dict(gridcolor="rgba(255,255,255,0.05)")
  )
  return fig
def build_bar_regioes(df):
  res = resumo_por_regiao(df)
  res["populacao_mi"] = res["populacao"] / 1e6
  fig = go.Figure(go.Bar(
    x=res["regiao"], y=res["populacao_mi"],
    marker_color=[REGION_COLORS.get(r, "#00A8FF") for r in res["regiao"]],
    text=[f"{v:.1f} mi" for v in res["populacao_mi"]],
    textposition="outside", textfont=dict(color="#fff"),
    hovertemplate="<b>%{x}</b><br>%{y:.2f} Milhões de Habitantes.<extra></extra>"
  ))
  fig.update_layout(**PLOTLY_THEME)
  fig.update_layout(
    title=dict(text="População por Região", font=dict(size=15, color="#fff"), x=0),
    height=420, showlegend=False,
    xaxis=dict(showgrid=False),
    yaxis=dict(title="População - Milhões", gridcolor="rgba(255,255,255,0.1)"),
  )
  return fig
def build_choropleth(df, geojson):
  if not geojson: return None
  fig = px.choropleth(
    df, geojson=geojson, locations="sigla", featureidkey="properties.sigla",
    color="populacao_mi",
    color_continuous_scale=[[0.0, "rgba(0,168,255,0.15)"], [0.5, "#00A8FF"], [1.0, "#22c55e"]],
    hover_name="estado",
    hover_data={"populacao_mi": ":.2f", "regiao": True, "sigla": False},
    labels={"populacao_mi": "População (mi)", "regiao": "Região"}
  )
  fig.update_geos(fitbounds="locations", visible=False, bgcolor="rgba(0,0,0,0)", showcountries=False,showcoastlines=False, showland=False)
  fig.update_layout(**PLOTLY_THEME)
  fig.update_layout(
    title=dict(text="Mapa de Calor — População:", font=dict(size=15, color="#fff"), x=0),
    height=520,
    coloraxis_colorbar=dict(title="Milhões", 
      tickfont=dict(color="#c9d1d9"), titlefont=dict(color="#c9d1d9")
    )
  )
  return fig
def build_treemap(df):
  res = resumo_por_regiao(df)
  fig = px.treemap(res, path=["regiao"], values="populacao", color="regiao",color_discrete_map=REGION_COLORS)
  fig.update_traces(
    textinfo="label+percent entry", textfont=dict(color="#fff", size=13),
    hovertemplate="<b>%{label}</b><br>%{value:,.0f} hab.<extra></extra>"
  )
  fig.update_layout(**PLOTLY_THEME)
  fig.update_layout(title=dict(text="Treemap — Regiões", font=dict(size=15, color="#fff"), x=0),height=400)
  return fig

def gerar_insight(df, k):
  top = df.nlargest(3, "populacao")
  return (
    f"Os 3 estados mais Populosos (<strong>{', '.join(top['estado'])}</strong>) "
    f"Concentram <strong>{top['populacao'].sum()/df['populacao'].sum()*100:.1f}%</strong> da População. "
    f"A região <strong>{k['regiao_top']}</strong> lidera com <strong>{k['regiao_top_pop']/1e6:.1f} mi</strong> de Habitantes."
  )

# ─── Dashboard ───
def render_dashboard(df, geojson):
  st.markdown(
    '<div style="display:flex;justify-content:space-between;padding-bottom:12px;margin-bottom:8px;border-bottom:3px solid rgba(255,255,255,0.3);">'
    '<div><h3 style="margin:0;font-size:18px;color:#fff;">🕹️ Command Center</h3>'
    '<span style="font-size:11px;letter-spacing:1.2px;color:#cbd5e1;text-transform:capitalize;">Dashboard • Distribuição Populacional</span></div>'
  , unsafe_allow_html=True)
  col_filtro, col_btn = st.columns([3, 1])
  with col_filtro:
    regioes = ["Todas"] + sorted(df["regiao"].unique().tolist())
    regiao_sel = st.selectbox("Filtrar por Região", regioes, index=0)
  with col_btn:
    st.markdown('<div style="height: 28px;"></div>', unsafe_allow_html=True)
    st.button("🔥 ATUALIZAR")
  if regiao_sel != "Todas": df_view = df[df["regiao"] == regiao_sel].copy()
  else: df_view = df.copy()
  k = kpis(df_view)
  if k: render_kpis(df_view)
  modo_visual = st.radio("Visualização", 
    ["📊 Gráficos", "🗺️ Mapa"], horizontal=True, label_visibility="collapsed", key="modo_visual"
  )
  if modo_visual == "🗺️ Mapa" and geojson is not None:
    with st.container(border=True, key="card_bi_map"):
      st.html(
        f'<div style="padding:0 0 12px 0;margin-bottom:8px;border-bottom:3px solid rgba(255,255,255,0.3);">'
        f'<h3 style="margin:0 0 5px 0;color:#fff;font-size:20px;">🗺️ Mapa de Calor:<span style="color:#00A8FF;">{regiao_sel}</span></h3>'
        f'<p style="color:#cbd5e1;font-size:13px;margin:0;">{len(df_view)} estados • Hover para detalhes</p></div>'
      )
      fig_map = build_choropleth(df_view, geojson)
      if fig_map: st.plotly_chart(fig_map, use_container_width=True)
      else: st.warning("GeoJSON não carregado. Rode `python download_geojson.py`.")
  else:
    with st.container(border=True, key="card_bi_main"):
      st.html(
        f'<div style="padding:0 0 12px 0;margin-bottom:8px;border-bottom:3px solid rgba(255,255,255,0.3);">'
        f'<h3 style="margin:0 0 5px 0;color:#fff;font-size:20px;">📊 Análise Dinâmica: <span style="color:#00A8FF;">{regiao_sel}</span></h3>'
        f'<p style="color:#cbd5e1;font-size:13px;margin:0;">{len(df_view)} estados • Zoom / Hover nos gráficos</p></div>'
      )
      col_bar, col_bar_reg = st.columns([2, 1])
      with col_bar: st.plotly_chart(build_bar(df_view), use_container_width=True)
      with col_bar_reg: st.plotly_chart(build_bar_regioes(df_view), use_container_width=True)
      st.html(f'<div class="insight-box"><div style="font-size:20px;">💡</div><div><strong>Insight:</strong> {gerar_insight(df_view, k)}</div></div>')
      with st.container(border=True, key="card_bi_extra"):
        st.plotly_chart(build_treemap(df_view), use_container_width=True)
  with st.expander("📋 Ranking Completo - Abrir", expanded=False):
    tabela = df_view[["estado", "sigla", "capital", "regiao", "populacao_mi"]].copy()
    tabela["populacao_mi"] = tabela["populacao_mi"].round(2)
    tabela["% do Brasil"] = (tabela["populacao_mi"] / df["populacao_mi"].sum() * 100).round(1)
    tabela = tabela.sort_values("populacao_mi", ascending=False).reset_index(drop=True)
    tabela.columns = ["Estado", "Sigla", "Capital", "Região", "População - Milhões", "% do Brasil"]
    st.dataframe(tabela, use_container_width=True, hide_index=True)

# ─── Fluxo principal ───
render_css()
render_header()
render_hero()
try: df = load_data()
except FileNotFoundError as e:
  st.error(f"❌ {e}")
  st.stop()
geojson = load_geojson()
render_dashboard(df, geojson)
render_footer()
