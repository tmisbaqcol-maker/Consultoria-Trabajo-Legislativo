import streamlit as st

st.set_page_config(
    page_title="Consultoría Gestión Legislativa — Barranquilla 2025",
    page_icon="🏛️",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown("""
<style>
    #MainMenu, header, footer { visibility: hidden; }
    .block-container { padding: 0 !important; max-width: 100% !important; }
    iframe { border: none; }
</style>
""", unsafe_allow_html=True)

HTML = """<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Consultoría Gestión Legislativa — Barranquilla 2025</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@400;700&family=DM+Sans:ital,wght@0,300;0,400;0,500;1,400&display=swap" rel="stylesheet">
<style>
  *, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }
  :root {
    --bg: #FAFAF8; --surface: #FFFFFF; --surface2: #F4F2ED;
    --border: rgba(0,0,0,0.10); --border-md: rgba(0,0,0,0.18); --border-strong: rgba(0,0,0,0.30);
    --text: #1A1A18; --text-2: #4A4A46; --text-3: #8A8A84;
    --accent: #1B3A6B; --accent-light: #E8EEF8; --accent-text: #0C2550;
    --gold: #B8860B; --gold-light: #FDF6E3; --gold-text: #5C4200;
    --teal: #0D6B56; --teal-light: #E4F4EF; --teal-text: #064035;
    --warn: #9B3A00; --warn-light: #FEF0E6; --warn-text: #5C2200;
    --danger: #8B2020; --danger-light: #FDEDED; --danger-text: #520F0F;
    --radius-sm: 6px; --radius-md: 10px; --radius-lg: 14px;
    --shadow: 0 1px 3px rgba(0,0,0,0.08), 0 4px 12px rgba(0,0,0,0.05);
  }
  html { font-size: 16px; }
  body {
    font-family: 'DM Sans', sans-serif;
    background: var(--bg); color: var(--text);
    min-height: 100vh; display: flex; flex-direction: column;
    align-items: center; justify-content: center; padding: 24px 16px;
  }
  .presentation {
    width: 100%; max-width: 860px; background: var(--surface);
    border-radius: var(--radius-lg); border: 0.5px solid var(--border);
    box-shadow: var(--shadow); overflow: hidden; min-height: 580px;
    display: flex; flex-direction: column;
  }
  .slide { display: none; flex: 1; flex-direction: column; animation: slideIn .35s ease; }
  .slide.active { display: flex; }
  @keyframes slideIn { from { opacity:0; transform:translateY(10px); } to { opacity:1; transform:translateY(0); } }
  .slide-body { flex: 1; padding: 44px 52px 28px; }
  .slide-footer {
    display: flex; align-items: center; justify-content: space-between;
    padding: 14px 24px; border-top: 0.5px solid var(--border); background: var(--surface);
  }
  .slide-counter { font-size: 11px; color: var(--text-3); letter-spacing: .10em; text-transform: uppercase; }
  .dots { display: flex; gap: 7px; align-items: center; }
  .dot {
    width: 7px; height: 7px; border-radius: 50%;
    background: var(--border-md); cursor: pointer;
    transition: all .2s; border: none;
  }
  .dot.active { background: var(--text-2); transform: scale(1.25); }
  .dot:hover { background: var(--text-3); }
  .btn {
    background: none; border: 0.5px solid var(--border-md);
    border-radius: var(--radius-sm); padding: 7px 20px;
    font-size: 13px; font-weight: 500; cursor: pointer; color: var(--text);
    font-family: 'DM Sans', sans-serif; transition: background .15s, border-color .15s;
  }
  .btn:hover { background: var(--surface2); border-color: var(--border-strong); }
  .btn:active { transform: scale(.98); }
  .btn-group { display: flex; gap: 8px; }
  .slide-heading {
    font-family: 'Playfair Display', serif; font-size: 26px; font-weight: 700;
    color: var(--text); margin-bottom: 4px; line-height: 1.2;
  }
  .slide-sub { font-size: 13px; color: var(--text-2); margin-bottom: 24px; line-height: 1.5; }
  .eyebrow {
    font-size: 11px; letter-spacing: .16em; color: var(--text-3);
    text-transform: uppercase; margin-bottom: 24px;
    display: flex; align-items: center; gap: 10px;
  }
  .eyebrow::before { content:''; display:block; width:36px; height:1px; background: var(--border-strong); }
  .cover-title {
    font-family: 'Playfair Display', serif; font-size: 42px; font-weight: 700;
    line-height: 1.12; color: var(--text); margin-bottom: 12px;
  }
  .cover-subtitle { font-size: 17px; color: var(--text-2); font-weight: 300; margin-bottom: 32px; line-height: 1.55; }
  .cover-bar { height: 2px; width: 56px; background: var(--text); border-radius: 2px; margin-bottom: 36px; }
  .stats-row { display: grid; grid-template-columns: repeat(3,1fr); gap: 16px; margin-bottom: 36px; }
  .stat-card { border: 0.5px solid var(--border); border-radius: var(--radius-lg); padding: 20px 18px; transition: border-color .2s; }
  .stat-card:hover { border-color: var(--border-md); }
  .stat-num { font-size: 32px; font-weight: 500; color: var(--text); line-height: 1; }
  .stat-lbl { font-size: 12px; color: var(--text-3); margin-top: 5px; }
  .cover-footer { font-size: 12px; color: var(--text-3); border-top: 0.5px solid var(--border); padding-top: 16px; }
  .acuerdo-list { display: flex; flex-direction: column; gap: 7px; }
  .acuerdo-row {
    display: grid; grid-template-columns: 118px 1fr 88px 18px;
    gap: 12px; align-items: center; padding: 14px 16px;
    border: 0.5px solid var(--border); border-radius: var(--radius-md);
    cursor: pointer; transition: all .15s; position: relative;
  }
  .acuerdo-row:hover { background: var(--surface2); border-color: var(--border-md); }
  .acuerdo-row.open { border-color: var(--border-strong); background: var(--surface2); }
  .ac-badge {
    font-size: 12px; font-weight: 500; color: var(--text-2);
    padding: 4px 10px; background: var(--surface2);
    border-radius: var(--radius-sm); text-align: center; border: 0.5px solid var(--border);
  }
  .acuerdo-row.open .ac-badge { background: var(--surface); }
  .ac-title { font-size: 13px; font-weight: 500; color: var(--text); line-height: 1.35; }
  .ac-desc { font-size: 12px; color: var(--text-3); margin-top: 2px; }
  .ac-tag { font-size: 11px; padding: 3px 9px; border-radius: 20px; text-align: center; white-space: nowrap; }
  .tag-edu { background: var(--accent-light); color: var(--accent-text); }
  .tag-fis { background: var(--teal-light); color: var(--teal-text); }
  .tag-inc { background: var(--gold-light); color: var(--gold-text); }
  .ac-chevron { font-size: 11px; color: var(--text-3); transition: transform .2s; text-align: center; }
  .acuerdo-row.open .ac-chevron { transform: rotate(180deg); }
  .detail-panel {
    border: 0.5px solid var(--border-md); border-radius: var(--radius-lg);
    padding: 22px; margin-top: 8px; animation: slideIn .25s ease; background: var(--surface);
  }
  .dp-header { display: flex; align-items: flex-start; justify-content: space-between; margin-bottom: 16px; gap: 12px; }
  .dp-acnum { font-size: 11px; letter-spacing: .10em; color: var(--text-3); text-transform: uppercase; margin-bottom: 4px; }
  .dp-title { font-family: 'Playfair Display', serif; font-size: 15px; font-weight: 700; color: var(--text); line-height: 1.4; }
  .dp-close {
    background: none; border: 0.5px solid var(--border); border-radius: var(--radius-sm);
    width: 28px; height: 28px; cursor: pointer; color: var(--text-3); font-size: 14px;
    display: flex; align-items: center; justify-content: center; flex-shrink: 0; transition: all .15s;
  }
  .dp-close:hover { background: var(--surface2); color: var(--text); border-color: var(--border-md); }
  .dp-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 14px; margin-bottom: 16px; }
  .dp-lbl { font-size: 11px; text-transform: uppercase; letter-spacing: .07em; color: var(--text-3); margin-bottom: 5px; }
  .dp-val { font-size: 13px; color: var(--text); line-height: 1.5; font-weight: 500; }
  .dp-val-muted { font-size: 13px; color: var(--text-2); line-height: 1.55; }
  .dp-sep { height: 0.5px; background: var(--border); margin: 14px 0; }
  .arts-wrap { display: flex; flex-wrap: wrap; gap: 6px; margin-bottom: 16px; }
  .art-pill {
    font-size: 11px; padding: 4px 10px; border-radius: 20px;
    background: var(--surface2); border: 0.5px solid var(--border); color: var(--text-2); line-height: 1.3;
  }
  .dp-obs {
    background: var(--surface2); border: 0.5px solid var(--border);
    border-radius: var(--radius-md); padding: 14px 16px; margin-bottom: 10px;
  }
  .dp-obs-lbl { font-size: 11px; text-transform: uppercase; letter-spacing: .07em; color: var(--text-3); margin-bottom: 5px; }
  .dp-obs-txt { font-size: 12px; color: var(--text-2); line-height: 1.65; }
  .dp-recom {
    border: 0.5px solid var(--border); border-left: 2.5px solid var(--accent);
    border-radius: 0 var(--radius-md) var(--radius-md) 0; padding: 12px 14px; background: var(--accent-light);
  }
  .dp-recom-lbl { font-size: 11px; text-transform: uppercase; letter-spacing: .07em; color: var(--accent-text); margin-bottom: 4px; opacity: .7; }
  .dp-recom-txt { font-size: 12px; color: var(--accent-text); line-height: 1.6; }
  .pcard-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 14px; margin-bottom: 18px; }
  .pcard { border: 0.5px solid var(--border); border-radius: var(--radius-md); padding: 16px 18px; }
  .pcard-lbl { font-size: 11px; color: var(--text-3); text-transform: uppercase; letter-spacing: .06em; }
  .pcard-val { font-size: 22px; font-weight: 500; color: var(--text); margin-top: 5px; }
  .pcard-desc { font-size: 12px; color: var(--text-3); margin-top: 3px; }
  .budget-bars { display: flex; flex-direction: column; gap: 11px; margin-bottom: 18px; }
  .brow { display: grid; grid-template-columns: 165px 1fr 90px; gap: 12px; align-items: center; }
  .brow-lbl { font-size: 12px; color: var(--text-2); }
  .brow-track { background: var(--surface2); border-radius: 4px; height: 8px; overflow: hidden; }
  .brow-fill { height: 100%; border-radius: 4px; }
  .fill-blue { background: #B5D4F4; }
  .fill-teal { background: #9FE1CB; }
  .fill-gold { background: #FAC775; }
  .fill-gray { background: #D3D1C7; }
  .brow-val { font-size: 12px; font-weight: 500; color: var(--text); text-align: right; }
  .alert-box { border: 0.5px solid #F7C1C1; border-radius: var(--radius-md); padding: 14px 16px; background: #FDEDED; }
  .alert-lbl { font-size: 12px; color: var(--danger-text); font-weight: 500; }
  .alert-txt { font-size: 12px; color: var(--text-2); margin-top: 3px; line-height: 1.5; }
  .eje-grid { display: grid; grid-template-columns: repeat(3,1fr); gap: 12px; margin-bottom: 16px; }
  .eje-card { border: 0.5px solid var(--border); border-radius: var(--radius-lg); padding: 20px 18px; transition: border-color .2s; }
  .eje-card:hover { border-color: var(--border-md); }
  .eje-num { font-size: 11px; color: var(--text-3); text-transform: uppercase; letter-spacing: .1em; margin-bottom: 8px; }
  .eje-title { font-family: 'Playfair Display', serif; font-size: 15px; font-weight: 700; color: var(--text); margin-bottom: 10px; line-height: 1.35; }
  .eje-pills { display: flex; flex-wrap: wrap; gap: 5px; margin-bottom: 10px; }
  .ea-pill { font-size: 11px; padding: 3px 8px; border-radius: 20px; background: var(--surface2); color: var(--text-3); border: 0.5px solid var(--border); }
  .eje-pop { font-size: 12px; color: var(--text-2); line-height: 1.55; }
  .pop-section { border: 0.5px solid var(--border); border-radius: var(--radius-md); padding: 14px 16px; }
  .pop-title { font-size: 12px; font-weight: 500; color: var(--text); margin-bottom: 10px; }
  .pop-tags { display: flex; flex-wrap: wrap; gap: 6px; }
  .pop-tag { font-size: 12px; padding: 4px 10px; background: var(--surface2); border-radius: var(--radius-sm); color: var(--text-2); border: 0.5px solid var(--border); }
  .comp-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 12px; margin-bottom: 16px; }
  .comp-card { border: 0.5px solid var(--border); border-radius: var(--radius-lg); padding: 18px; }
  .comp-num { font-size: 12px; font-weight: 500; color: var(--text-3); margin-bottom: 6px; }
  .comp-name { font-size: 13px; font-weight: 500; color: var(--text); margin-bottom: 10px; }
  .comp-items { list-style: none; }
  .comp-items li { font-size: 12px; color: var(--text-2); padding: 5px 0; border-bottom: 0.5px solid var(--border); line-height: 1.4; }
  .comp-items li:last-child { border-bottom: none; }
  .comp-items li::before { content: '—'; margin-right: 6px; color: var(--text-3); }
  .principle-box { border: 0.5px solid var(--border); border-left: 2.5px solid var(--text); border-radius: 0 var(--radius-md) var(--radius-md) 0; padding: 14px 18px; background: var(--surface2); }
  .principle-lbl { font-size: 11px; text-transform: uppercase; letter-spacing: .08em; color: var(--text-3); margin-bottom: 5px; }
  .principle-txt { font-size: 13px; color: var(--text); line-height: 1.6; }
  .ind-grid { display: grid; grid-template-columns: repeat(2,1fr); gap: 9px; margin-bottom: 16px; }
  .ind-card { border: 0.5px solid var(--border); border-radius: var(--radius-md); padding: 13px 15px; }
  .ind-indicator { font-size: 12px; color: var(--text-2); line-height: 1.4; margin-bottom: 7px; }
  .ind-row { display: flex; align-items: center; justify-content: space-between; gap: 8px; }
  .ind-target { font-size: 13px; font-weight: 500; color: var(--text); }
  .ind-axis { font-size: 11px; padding: 3px 7px; border-radius: 20px; white-space: nowrap; }
  .ax-leg { background: var(--accent-light); color: var(--accent-text); }
  .ax-ter { background: var(--teal-light); color: var(--teal-text); }
  .ax-nor { background: var(--gold-light); color: var(--gold-text); }
  .ax-eco { background: var(--warn-light); color: var(--warn-text); }
  .ax-com { background: var(--surface2); color: var(--text-2); }
  .ax-edu { background: var(--accent-light); color: var(--accent-text); }
  .timeline-box { border: 0.5px solid var(--border); border-radius: var(--radius-md); padding: 15px 18px; }
  .tl-title { font-size: 12px; font-weight: 500; margin-bottom: 10px; color: var(--text); }
  .tl-row { display: flex; gap: 12px; margin-bottom: 7px; align-items: flex-start; }
  .tl-date { font-size: 11px; font-weight: 500; color: var(--text-3); min-width: 64px; padding-top: 1px; }
  .tl-txt { font-size: 12px; color: var(--text-2); line-height: 1.45; }
  .conc-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 20px; margin-bottom: 16px; }
  .col-title { font-size: 11px; font-weight: 500; color: var(--text-3); text-transform: uppercase; letter-spacing: .08em; margin-bottom: 10px; }
  .conc-item, .rec-item { display: flex; gap: 10px; padding: 10px 0; border-bottom: 0.5px solid var(--border); align-items: flex-start; }
  .conc-item:last-child, .rec-item:last-child { border-bottom: none; }
  .conc-dot { width: 5px; height: 5px; border-radius: 50%; background: var(--text); margin-top: 8px; flex-shrink: 0; }
  .rec-num { font-size: 13px; font-weight: 500; color: var(--text); min-width: 20px; padding-top: 1px; }
  .conc-txt, .rec-txt { font-size: 13px; color: var(--text-2); line-height: 1.55; }
  .closing-box { border: 0.5px solid var(--border-md); border-radius: var(--radius-lg); padding: 20px 24px; background: var(--surface2); }
  .closing-lbl { font-size: 11px; text-transform: uppercase; letter-spacing: .10em; color: var(--text-3); margin-bottom: 7px; }
  .closing-txt { font-family: 'Playfair Display', serif; font-size: 14px; color: var(--text); line-height: 1.7; font-style: italic; }
  @media (max-width: 640px) {
    .slide-body { padding: 28px 24px 20px; }
    .cover-title { font-size: 28px; }
    .stats-row, .eje-grid, .comp-grid, .conc-grid, .pcard-grid { grid-template-columns: 1fr; }
    .brow { grid-template-columns: 120px 1fr 70px; }
    .acuerdo-row { grid-template-columns: 90px 1fr 70px 16px; }
    .dp-grid { grid-template-columns: 1fr; }
    .ind-grid { grid-template-columns: 1fr; }
  }
</style>
</head>
<body>
<div class="presentation" id="pres">

  <div class="slide active" id="slide-1">
    <div class="slide-body">
      <div class="eyebrow">Concejo Distrital de Barranquilla &nbsp;·&nbsp; 2025</div>
      <div class="cover-title">Análisis de acuerdos distritales<br>y estrategia legislativa</div>
      <div class="cover-subtitle">Gestión desde la curul · Acuerdos No. 007, 017, 028, 030 y 033 de 2025</div>
      <div class="cover-bar"></div>
      <div class="stats-row">
        <div class="stat-card"><div class="stat-num">5</div><div class="stat-lbl">Acuerdos analizados</div></div>
        <div class="stat-card"><div class="stat-num">3</div><div class="stat-lbl">Ejes temáticos</div></div>
        <div class="stat-card"><div class="stat-num">25+</div><div class="stat-lbl">Acciones de gestión</div></div>
      </div>
      <div class="cover-footer">Documento de consultoría · Barranquilla, diciembre 2025 · Uso interno</div>
    </div>
    <div class="slide-footer">
      <span class="slide-counter">Diapositiva 1 de 7</span>
      <div class="dots" id="dots-1"></div>
      <div class="btn-group"><button class="btn" onclick="goTo(2)">Siguiente →</button></div>
    </div>
  </div>

  <div class="slide" id="slide-2">
    <div class="slide-body">
      <div class="slide-heading">Los cinco acuerdos</div>
      <div class="slide-sub">Haz clic en cualquier acuerdo para ver su análisis completo</div>
      <div class="acuerdo-list">
        <div class="acuerdo-row" onclick="toggleDetail(0)" id="row-0"><span class="ac-badge">Acuerdo 007</span><div><div class="ac-title">Becas Educativas de Alto Impacto</div><div class="ac-desc">Vigencias futuras 2025–2032 · $30.444 MM · Estratos 1, 2 y 3</div></div><span class="ac-tag tag-edu">Educación</span><span class="ac-chevron">▾</span></div>
        <div class="acuerdo-row" onclick="toggleDetail(1)" id="row-1"><span class="ac-badge">Acuerdo 017</span><div><div class="ac-title">Presupuesto General 2026</div><div class="ac-desc">$7,7 billones · Administración Central, Fondos y Establecimientos</div></div><span class="ac-tag tag-fis">Fiscal</span><span class="ac-chevron">▾</span></div>
        <div class="acuerdo-row" onclick="toggleDetail(2)" id="row-2"><span class="ac-badge">Acuerdo 028</span><div><div class="ac-title">Formación laboral — Mujeres víctimas</div><div class="ac-desc">Empleabilidad · Beneficio tributario 200% · Ley 1257/2008</div></div><span class="ac-tag tag-inc">Inclusión</span><span class="ac-chevron">▾</span></div>
        <div class="acuerdo-row" onclick="toggleDetail(3)" id="row-3"><span class="ac-badge">Acuerdo 030</span><div><div class="ac-title">Unidades productivas NARP</div><div class="ac-desc">Sello QuillaAfro Emprende · Registro Distrital · Contratación directa</div></div><span class="ac-tag tag-inc">Inclusión</span><span class="ac-chevron">▾</span></div>
        <div class="acuerdo-row" onclick="toggleDetail(4)" id="row-4"><span class="ac-badge">Acuerdo 033</span><div><div class="ac-title">Acciones Juveniles por la Paz</div><div class="ac-desc">184 instituciones educativas · Mediadores escolares · Prácticas restaurativas</div></div><span class="ac-tag tag-edu">Educación</span><span class="ac-chevron">▾</span></div>
      </div>
      <div id="detail-container"></div>
    </div>
    <div class="slide-footer">
      <span class="slide-counter">Diapositiva 2 de 7</span>
      <div class="dots" id="dots-2"></div>
      <div class="btn-group"><button class="btn" onclick="goTo(1)">← Anterior</button><button class="btn" onclick="goTo(3)">Siguiente →</button></div>
    </div>
  </div>

  <div class="slide" id="slide-3">
    <div class="slide-body">
      <div class="slide-heading">Acuerdo 017 — Presupuesto 2026</div>
      <div class="slide-sub">El instrumento fiscal más relevante del año legislativo</div>
      <div class="pcard-grid">
        <div class="pcard"><div class="pcard-lbl">Presupuesto total</div><div class="pcard-val">$7,7 billones</div><div class="pcard-desc">Administración central + fondos + entes públicos</div></div>
        <div class="pcard"><div class="pcard-lbl">Servicio de la deuda</div><div class="pcard-val">$609.651 MM</div><div class="pcard-desc">8% del presupuesto total — requiere vigilancia permanente</div></div>
      </div>
      <div class="budget-bars">
        <div class="brow"><span class="brow-lbl">Salud — FLS</span><div class="brow-track"><div class="brow-fill fill-blue" style="width:100%"></div></div><span class="brow-val">$1.586 MM</span></div>
        <div class="brow"><span class="brow-lbl">Educación</span><div class="brow-track"><div class="brow-fill fill-blue" style="width:97%"></div></div><span class="brow-val">$1.531 MM</span></div>
        <div class="brow"><span class="brow-lbl">Vivienda y Territorio</span><div class="brow-track"><div class="brow-fill fill-teal" style="width:24%"></div></div><span class="brow-val">$382 MM</span></div>
        <div class="brow"><span class="brow-lbl">Inclusión Social</span><div class="brow-track"><div class="brow-fill fill-gold" style="width:17%"></div></div><span class="brow-val">$275 MM</span></div>
        <div class="brow"><span class="brow-lbl">Deporte y Recreación</span><div class="brow-track"><div class="brow-fill fill-gray" style="width:4%"></div></div><span class="brow-val">$61 MM</span></div>
      </div>
      <div class="alert-box"><div class="alert-lbl">Alerta de control político</div><div class="alert-txt">El servicio de la deuda representa el 8% del presupuesto total ($609.651 MM). Se requiere debate semestral de ejecución presupuestal y seguimiento permanente al manejo de deuda pública distrital.</div></div>
    </div>
    <div class="slide-footer">
      <span class="slide-counter">Diapositiva 3 de 7</span>
      <div class="dots" id="dots-3"></div>
      <div class="btn-group"><button class="btn" onclick="goTo(2)">← Anterior</button><button class="btn" onclick="goTo(4)">Siguiente →</button></div>
    </div>
  </div>

  <div class="slide" id="slide-4">
    <div class="slide-body">
      <div class="slide-heading">Tres ejes transversales</div>
      <div class="slide-sub">Narrativa unificada de gestión — "Barranquilla Inclusiva, Educada y Fiscalmente Responsable"</div>
      <div class="eje-grid">
        <div class="eje-card"><div class="eje-num">Eje 1</div><div class="eje-title">Equidad e inclusión económica</div><div class="eje-pills"><span class="ea-pill">A-028</span><span class="ea-pill">A-030</span></div><div class="eje-pop">Mujeres víctimas de violencia, comunidades NARP, emprendimiento con identidad cultural y económica.</div></div>
        <div class="eje-card"><div class="eje-num">Eje 2</div><div class="eje-title">Educación y capital humano</div><div class="eje-pills"><span class="ea-pill">A-007</span><span class="ea-pill">A-033</span></div><div class="eje-pop">Becas de excelencia para estratos 1-2-3, cultura de paz en colegios y mediadores escolares.</div></div>
        <div class="eje-card"><div class="eje-num">Eje 3</div><div class="eje-title">Sostenibilidad fiscal y gobierno</div><div class="eje-pills"><span class="ea-pill">A-017</span></div><div class="eje-pop">Control político del presupuesto, transparencia fiscal y rendición de cuentas ciudadana.</div></div>
      </div>
      <div class="pop-section"><div class="pop-title">Poblaciones prioritarias identificadas</div><div class="pop-tags"><span class="pop-tag">Mujeres víctimas de violencia</span><span class="pop-tag">Comunidades NARP</span><span class="pop-tag">Jóvenes en zonas de conflicto</span><span class="pop-tag">Egresados colegios oficiales (mérito)</span><span class="pop-tag">Contribuyentes y entidades distritales</span></div></div>
    </div>
    <div class="slide-footer">
      <span class="slide-counter">Diapositiva 4 de 7</span>
      <div class="dots" id="dots-4"></div>
      <div class="btn-group"><button class="btn" onclick="goTo(3)">← Anterior</button><button class="btn" onclick="goTo(5)">Siguiente →</button></div>
    </div>
  </div>

  <div class="slide" id="slide-5">
    <div class="slide-body">
      <div class="slide-heading">Estrategia desde la curul</div>
      <div class="slide-sub">Cuatro componentes de gestión legislativa activa</div>
      <div class="comp-grid">
        <div class="comp-card"><div class="comp-num">01</div><div class="comp-name">Seguimiento legislativo activo</div><ul class="comp-items"><li>Debate de control político semestral (A-017)</li><li>Derechos de petición — Becas de Excelencia</li><li>Citación a debates NARP y Acuerdo 030</li><li>Vigilancia de plazos de reglamentación</li></ul></div>
        <div class="comp-card"><div class="comp-num">02</div><div class="comp-name">El Concejo en los barrios</div><ul class="comp-items"><li>Jornadas mensuales por comunas (5 temáticas)</li><li>Formato 2h: presentación + mesa de trabajo</li><li>Cartilla ciudadana por acuerdo</li><li>Transmisión en vivo por redes sociales</li></ul></div>
        <div class="comp-card"><div class="comp-num">03</div><div class="comp-name">Comunicación legislativa</div><ul class="comp-items"><li>Serie "Tu Concejal Informa" — redes semanales</li><li>Boletín legislativo mensual a líderes y JAC</li><li>Rendición de cuentas "Barrio a Barrio"</li><li>Podcast quincenal con funcionarios</li></ul></div>
        <div class="comp-card"><div class="comp-num">04</div><div class="comp-name">Articulación territorial</div><ul class="comp-items"><li>Secretarías: Educación, Desarrollo Económico</li><li>Cámara de Comercio, ANDI, gremios portuarios</li><li>Consejos Comunitarios y organizaciones NARP</li><li>ONU Mujeres, GIZ, USAID — cooperación intl.</li></ul></div>
      </div>
      <div class="principle-box"><div class="principle-lbl">Principio rector</div><div class="principle-txt">La curul es el puente entre la norma y el territorio. Acercar el Concejo a la gente implica llevar la información legislativa a los barrios, escuchar a las comunidades y comunicar resultados en lenguaje ciudadano.</div></div>
    </div>
    <div class="slide-footer">
      <span class="slide-counter">Diapositiva 5 de 7</span>
      <div class="dots" id="dots-5"></div>
      <div class="btn-group"><button class="btn" onclick="goTo(4)">← Anterior</button><button class="btn" onclick="goTo(6)">Siguiente →</button></div>
    </div>
  </div>

  <div class="slide" id="slide-6">
    <div class="slide-body">
      <div class="slide-heading">Indicadores de éxito</div>
      <div class="slide-sub">Metas anuales 2026 para evaluar la gestión legislativa y ciudadana</div>
      <div class="ind-grid">
        <div class="ind-card"><div class="ind-indicator">Debates de control político realizados</div><div class="ind-row"><span class="ind-target">Mín. 3 debates</span><span class="ind-axis ax-leg">Legislativo</span></div></div>
        <div class="ind-card"><div class="ind-indicator">Jornadas territoriales de socialización</div><div class="ind-row"><span class="ind-target">Mín. 10 jornadas</span><span class="ind-axis ax-ter">Territorial</span></div></div>
        <div class="ind-card"><div class="ind-indicator">Decretos reglamentarios (A-028, 030, 033)</div><div class="ind-row"><span class="ind-target">3 de 3 en plazo</span><span class="ind-axis ax-nor">Normativo</span></div></div>
        <div class="ind-card"><div class="ind-indicator">Empresas sensibilizadas sobre A-028</div><div class="ind-row"><span class="ind-target">Mín. 50 empresas</span><span class="ind-axis ax-eco">Económico</span></div></div>
        <div class="ind-card"><div class="ind-indicator">Unidades NARP en el Registro Distrital</div><div class="ind-row"><span class="ind-target">Mín. 200 unidades</span><span class="ind-axis ax-eco">Inclusión</span></div></div>
        <div class="ind-card"><div class="ind-indicator">Inst. educativas con mediadores escolares</div><div class="ind-row"><span class="ind-target">Mín. 50% del total</span><span class="ind-axis ax-edu">Educativo</span></div></div>
        <div class="ind-card"><div class="ind-indicator">Alcance mensual del boletín legislativo</div><div class="ind-row"><span class="ind-target">1.000 personas/mes</span><span class="ind-axis ax-com">Comunicación</span></div></div>
        <div class="ind-card"><div class="ind-indicator">Becas asignadas en 2026 (A-007)</div><div class="ind-row"><span class="ind-target">Según cronograma</span><span class="ind-axis ax-edu">Educativo</span></div></div>
      </div>
      <div class="timeline-box">
        <div class="tl-title">Hitos críticos — primer semestre 2026</div>
        <div class="tl-row"><div class="tl-date">Ene. 2026</div><div class="tl-txt">Lanzar "Tu Concejal Informa" y publicar infografía del Presupuesto Ciudadano</div></div>
        <div class="tl-row"><div class="tl-date">Mar. 2026</div><div class="tl-txt">Verificar socialización a rectores (A-033) · Jornada empresas A-028 · Listado becas A-007</div></div>
        <div class="tl-row"><div class="tl-date">Jun. 2026</div><div class="tl-txt">Decretos reglamentarios A-028, A-030 y A-033 · Debate control político presupuesto</div></div>
      </div>
    </div>
    <div class="slide-footer">
      <span class="slide-counter">Diapositiva 6 de 7</span>
      <div class="dots" id="dots-6"></div>
      <div class="btn-group"><button class="btn" onclick="goTo(5)">← Anterior</button><button class="btn" onclick="goTo(7)">Siguiente →</button></div>
    </div>
  </div>

  <div class="slide" id="slide-7">
    <div class="slide-body">
      <div class="slide-heading">Conclusiones y recomendaciones</div>
      <div class="slide-sub">Síntesis estratégica para la gestión 2026</div>
      <div class="conc-grid">
        <div>
          <div class="col-title">Conclusiones</div>
          <div class="conc-item"><div class="conc-dot"></div><div class="conc-txt">Los acuerdos abordan poblaciones históricamente vulnerables — mujeres víctimas, NARP, jóvenes en riesgo — con alto contenido de justicia social y equidad.</div></div>
          <div class="conc-item"><div class="conc-dot"></div><div class="conc-txt">El Acuerdo 017 es el instrumento transversal que financia todos los demás. El control político sobre su ejecución es la responsabilidad más estratégica de 2026.</div></div>
          <div class="conc-item"><div class="conc-dot"></div><div class="conc-txt">Tres acuerdos tienen plazos de reglamentación antes de junio 2026. Sin decreto reglamentario, la norma existe pero no opera.</div></div>
          <div class="conc-item"><div class="conc-dot"></div><div class="conc-txt">El Acuerdo 007 compromete $30.444 MM hasta 2032 — su seguimiento trasciende la presente administración.</div></div>
        </div>
        <div>
          <div class="col-title">Recomendaciones</div>
          <div class="rec-item"><div class="rec-num">1</div><div class="rec-txt">Priorizar debates de control político al presupuesto y reglamentaciones pendientes como mecanismo de rendición de cuentas.</div></div>
          <div class="rec-item"><div class="rec-num">2</div><div class="rec-txt">Desarrollar el componente territorial: las jornadas barriales son el instrumento más efectivo para conectar la labor legislativa.</div></div>
          <div class="rec-item"><div class="rec-num">3</div><div class="rec-txt">Construir una identidad comunicacional coherente — el concejal que explica los acuerdos en lenguaje sencillo genera confianza ciudadana.</div></div>
          <div class="rec-item"><div class="rec-num">4</div><div class="rec-txt">Documentar y comunicar cada avance: cada logro en la implementación es un mensaje de gestión hacia la ciudadanía.</div></div>
        </div>
      </div>
      <div class="closing-box"><div class="closing-lbl">Reflexión final</div><div class="closing-txt">"Un Concejo cercano a la gente no es solo aquel que aprueba buenas normas, sino aquel que hace el seguimiento para que esas normas se cumplan y garantiza que los más vulnerables sean los primeros en recibir los beneficios de las políticas aprobadas."</div></div>
    </div>
    <div class="slide-footer">
      <span class="slide-counter">Diapositiva 7 de 7</span>
      <div class="dots" id="dots-7"></div>
      <div class="btn-group"><button class="btn" onclick="goTo(6)">← Anterior</button></div>
    </div>
  </div>

</div>
<script>
const ACUERDOS = [
  { num:'Acuerdo 007/2025', title:'Autorización para asumir compromisos con cargo a Vigencias Futuras Excepcionales para el proyecto "Becas Educativas de Alto Impacto en Barranquilla"', tema:'Acceso y permanencia en educación superior mediante becas de excelencia para egresados con puntaje Saber 11 igual o superior a 370, priorizando estratos 1, 2 y 3.', responsable:'Secretaría Distrital de Educación', plazo:'Informe anual obligatorio ante el Concejo (Art. 7°)', arts:['Art. 1° — Autorización vigencias fiscales 2025–2032','Art. 2° — Inclusión de apropiaciones presupuestales','Art. 3° — Autorización para celebrar contratos y convenios','Art. 5° — Ejecución por Secretaría Distrital de Educación','Art. 6° — Criterios de priorización: mérito, nivel socioeconómico, consejeros de juventud','Art. 7° — Informes anuales obligatorios ante el Concejo'], obs:'El monto total del proyecto asciende a $30.444.502.905 en vigencias futuras 2026–2032, con compromiso inicial de $649.200.000 en 2025. El Acuerdo contempla criterios claros de priorización, lo que facilita la rendición de cuentas y el control ciudadano.', recom:'Exigir la publicación del listado de beneficiarios y los indicadores de cobertura, permanencia y graduación en cada informe semestral. Hacer seguimiento estricto al cumplimiento del Art. 7°.' },
  { num:'Acuerdo 017/2025', title:'Presupuesto General de Rentas y Gastos del Distrito Especial, Industrial y Portuario de Barranquilla — Vigencia Fiscal 2026', tema:'Fijación del presupuesto distrital para 2026 por valor de $7.727.117.331.000, incluyendo Administración Central, Fondos Especiales y Establecimientos Públicos.', responsable:'Secretaría Distrital de Hacienda', plazo:'Informes de gestión fiscal semestral (Plan Anual Mensualizado de Caja)', arts:['Art. 1° — Presupuesto de Rentas $7,7 billones','Art. 2° — Apropiaciones de Gasto por sectores','Art. 24 — Autorización al Alcalde para efectuar adiciones','Art. 28 — Facultades para operaciones de crédito público','Arts. 31–33 — Prelación del gasto y manejo de liquidez','Art. 61 — Ajuste salarial de funcionarios al IPC'], obs:'Principales renglones: Educación $1.531 MM, Salud–FLS $1.586 MM, Inclusión Social $275 MM, Vivienda $382 MM, Deporte $61 MM. El Servicio de la Deuda representa $609.651 MM — 8% del presupuesto total.', recom:'Solicitar informes de ejecución presupuestal por secretaría, con énfasis en inversión social y servicio de la deuda. Realizar al menos un debate de control político en el segundo semestre de 2026.' },
  { num:'Acuerdo 028/2025', title:'Lineamientos para impulsar la formación e inserción laboral de mujeres víctimas de violencia en el Distrito de Barranquilla', tema:'Marco de políticas públicas orientado a la empleabilidad y el emprendimiento de mujeres víctimas de violencia, con enfoque de género, autonomía económica y articulación institucional.', responsable:'Secretaría de Desarrollo Económico / Oficina de la Mujer', plazo:'Decreto reglamentario: junio 2026 · Informe semestral al Concejo', arts:['Art. 1° — Objeto: formación, inserción, igualdad de género','Art. 2° — 9 lineamientos: caracterización, redes, campañas empresariales, IA como herramienta','Art. 3° — Alianzas estratégicas con SENA, Cámara de Comercio','Art. 4° — Beneficio tributario 200% (Art. 23, Ley 1257/2008)','Art. 5° — Responsabilidad de la Secretaría de Desarrollo Económico','Art. 6° — Informes semestrales obligatorios al Concejo'], obs:'Activa el beneficio tributario del Art. 23 de la Ley 1257/2008 (deducción del 200% en renta por contratar mujeres víctimas de violencia) y el programa CREA EMPLEO de la Ley 2466/2025. El literal h) del Art. 2° incluye inteligencia artificial y tecnología como herramientas de empleabilidad.', recom:'Promover la articulación con la Cámara de Comercio de Barranquilla, el SENA y empresas del sector industrial y portuario. Verificar el decreto reglamentario antes de junio 2026.' },
  { num:'Acuerdo 030/2025', title:'Reconocimiento de las unidades productivas de comunidades Negras, Afrodescendientes, Raizales y Palenqueras (NARP) y medidas de apoyo económico y cultural en Barranquilla', tema:'Reconocimiento, registro y fortalecimiento de las unidades productivas NARP como actores del desarrollo económico, social y cultural del Distrito. Creación del sello "QuillaAfro Emprende".', responsable:'Alcalde Distrital / Secretaría de Desarrollo Económico', plazo:'Decreto reglamentario: junio 2026 (6 meses desde sanción)', arts:['Art. 1° — Objeto: reconocer, promover y fortalecer unidades NARP','Art. 2° — Modalidades: gastronomía, artesanías, cultura, tecnología','Art. 3° — Ruta de apoyo con SENA, Cámara de Comercio, iNNpulsa','Art. 4° — Registro Distrital de Unidades Productivas NARP','Art. 9° — Sello QuillaAfro Emprende','Art. 11° — Posibilidad de contratación directa con unidades NARP','Art. 12° — Plazo reglamentación: 6 meses desde promulgación'], obs:'Acuerdo pionero en la protección de la economía afrodescendiente y raizal en Barranquilla. El Registro Distrital del Art. 4° es clave: su implementación efectiva determinará el éxito de toda la política. La contratación directa del Art. 11° representa una oportunidad concreta de empleo para comunidades históricamente marginadas.', recom:'Hacer seguimiento al decreto reglamentario (6 meses desde sanción). Visitar comunidades del Suroccidente, El Bosque, La Manga y Chiquinquirá para promover el Registro NARP.' },
  { num:'Acuerdo 033/2025', title:'Lineamientos para la creación de la estrategia "Acciones Juveniles por la Paz" en las instituciones educativas distritales de Barranquilla', tema:'Marco pedagógico y normativo para la cultura de paz, resolución pacífica de conflictos, mediación escolar y el rol de los jóvenes como constructores activos de paz en las 184 instituciones educativas distritales.', responsable:'Secretaría Distrital de Educación', plazo:'Socialización a rectores: marzo 2026 · Reglamentación: junio 2026', arts:['Art. 1° — Objeto: cultura de paz y mediación escolar','Arts. 3–5 — Enfoques pedagógicos y prácticas restaurativas','Art. 6° — Marco de mediación escolar','Art. 7° — Elección de mediadores escolares (a partir de 2026)','Art. 8° — Programa de capacitación de mediadores','Art. 9° — Semana "Acciones Juveniles por la Paz" (septiembre anual)','Art. 10° — Murales como expresión artística de paz','Art. 12° — Atención a jóvenes en riesgo en barrios críticos'], obs:'Este Acuerdo conecta directamente con la problemática de seguridad escolar y convivencia ciudadana. El Art. 12° aborda el fenómeno de los "jóvenes tirapiedras", que afecta la movilidad y convivencia en varios barrios de Barranquilla.', recom:'Liderar foros territoriales por comunas para socializar la estrategia. Verificar la socialización a rectores antes de marzo 2026 y hacer seguimiento a la elección de mediadores escolares durante 2026.' }
];
let openIdx=null, current=1;
const total=7;
function renderDots(){for(let s=1;s<=total;s++){const el=document.getElementById('dots-'+s);if(!el)continue;el.innerHTML='';for(let i=1;i<=total;i++){const d=document.createElement('button');d.className='dot'+(i===current?' active':'');d.onclick=(n=>()=>goTo(n))(i);el.appendChild(d);}}}
function goTo(n){document.getElementById('slide-'+current).classList.remove('active');current=n;document.getElementById('slide-'+current).classList.add('active');window.scrollTo({top:0,behavior:'smooth'});renderDots();}
function toggleDetail(idx){const c=document.getElementById('detail-container');if(openIdx===idx){openIdx=null;c.innerHTML='';document.getElementById('row-'+idx).classList.remove('open');return;}if(openIdx!==null)document.getElementById('row-'+openIdx).classList.remove('open');openIdx=idx;document.getElementById('row-'+idx).classList.add('open');const a=ACUERDOS[idx];const artHtml=a.arts.map(x=>`<span class="art-pill">${x}</span>`).join('');c.innerHTML=`<div class="detail-panel"><div class="dp-header"><div><div class="dp-acnum">${a.num}</div><div class="dp-title">${a.title}</div></div><button class="dp-close" onclick="toggleDetail(${idx})">✕</button></div><div class="dp-grid"><div><div class="dp-lbl">Tema central</div><div class="dp-val-muted">${a.tema}</div></div><div><div class="dp-lbl">Entidad responsable</div><div class="dp-val">${a.responsable}</div><div class="dp-lbl" style="margin-top:12px">Plazo de reporte</div><div class="dp-val-muted">${a.plazo}</div></div></div><div class="dp-sep"></div><div class="dp-lbl" style="margin-bottom:8px">Artículos clave</div><div class="arts-wrap">${artHtml}</div><div class="dp-obs"><div class="dp-obs-lbl">Observación legislativa</div><div class="dp-obs-txt">${a.obs}</div></div><div class="dp-recom"><div class="dp-recom-lbl">Recomendación para la curul</div><div class="dp-recom-txt">${a.recom}</div></div></div>`;setTimeout(()=>c.scrollIntoView({behavior:'smooth',block:'nearest'}),50);}
document.addEventListener('keydown',e=>{if(e.key==='ArrowRight')goTo(Math.min(current+1,total));if(e.key==='ArrowLeft')goTo(Math.max(current-1,1));});
renderDots();
</script>
</body>
</html>"""

st.components.v1.html(HTML, height=700, scrolling=True)
