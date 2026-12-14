import streamlit as st


def aplicar_estilos():
    st.markdown("""
<link href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.0/css/all.min.css" rel="stylesheet">

<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700;800;900&display=swap');

:root {
    --bg-main: #eef5f3;
    --panel: #ffffff;
    --sidebar: #222433;
    --sidebar-soft: #2d3042;
    --text: #1f2937;
    --muted: #6b7280;
    --border: #e5e7eb;
    --accent: #ff7a66;
    --accent-dark: #e95f4f;
    --green-soft: #a7e7a0;
    --green: #4ade80;
    --navy: #202231;
}

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif !important;
}

.stApp {
    background: linear-gradient(135deg, #dcefeb 0%, #f6faf9 48%, #e8f4ef 100%);
    color: var(--text);
}

.block-container {
    padding-top: 2rem !important;
    padding-left: 2.4rem !important;
    padding-right: 2.4rem !important;
    max-width: 1500px;
}

section[data-testid="stSidebar"] {
    background:
        linear-gradient(
            180deg,
            rgba(2,16,45,0.96) 0%,
            rgba(3,24,63,0.98) 42%,
            rgba(0,18,52,1) 100%
        );
    border-right: 1px solid rgba(255,255,255,0.08);
    box-shadow: 10px 0 30px rgba(0,0,0,0.25);
}

section[data-testid="stSidebar"] > div {
    padding-top: 1.2rem;
}

section[data-testid="stSidebar"] label,
section[data-testid="stSidebar"] p,
section[data-testid="stSidebar"] span {
    color: #f8fafc !important;
    font-weight: 600;
}

section[data-testid="stSidebar"] [data-baseweb="select"] > div,
section[data-testid="stSidebar"] [data-baseweb="tag"] {
    background-color: #ffffff !important;
    border-radius: 10px !important;
    color: #111827 !important;
    border: none !important;
}

section[data-testid="stSidebar"] [data-baseweb="select"] span,
section[data-testid="stSidebar"] [data-baseweb="tag"] span {
    color: #111827 !important;
}

section[data-testid="stSidebar"] hr {
    border-color: rgba(255,255,255,0.16);
}

section[data-testid="stSidebar"] img {
    max-width: 210px;
    margin: 0 auto 12px auto;
    display: block;
    filter: drop-shadow(0 10px 22px rgba(0,0,0,0.35));
}

section[data-testid="stSidebar"] [data-baseweb="select"] > div {
    background: rgba(8,28,67,0.92) !important;
    border: 1px solid rgba(255,255,255,0.20) !important;
    border-radius: 12px !important;
    min-height: 48px;
    box-shadow: inset 0 0 0 1px rgba(255,255,255,0.03);
}

section[data-testid="stSidebar"] [data-baseweb="select"] span,
section[data-testid="stSidebar"] [data-baseweb="select"] input,
section[data-testid="stSidebar"] [data-baseweb="select"] svg {
    color: #ffffff !important;
    fill: #ffffff !important;
    -webkit-text-fill-color: #ffffff !important;
}

/* Refuerzo para que el año seleccionado y los meses siempre se vean blancos */
section[data-testid="stSidebar"] [data-baseweb="select"] *,
section[data-testid="stSidebar"] [data-baseweb="tag"] *,
section[data-testid="stSidebar"] [data-baseweb="popover"] * {
    color: #ffffff !important;
    fill: #ffffff !important;
    -webkit-text-fill-color: #ffffff !important;
}

section[data-testid="stSidebar"] [data-baseweb="select"] input::placeholder {
    color: #dbeafe !important;
    -webkit-text-fill-color: #dbeafe !important;
}

section[data-testid="stSidebar"] [data-baseweb="tag"] {
    background: rgba(255,255,255,0.08) !important;
    border: 1px solid rgba(255,255,255,0.18) !important;
}

section[data-testid="stSidebar"] [data-baseweb="tag"] span {
    color: #ffffff !important;
}

section[data-testid="stSidebar"] .stRadio label {
    min-height: 50px;
}

.sidebar-title {
    color: #ffffff;
    text-align: left;
    font-size: 24px;
    font-weight: 900;
    margin-top: 8px;
    margin-bottom: 10px;
    line-height: 1.35;
    text-shadow: 0 4px 16px rgba(0,0,0,0.35);
}

.sidebar-subtitle {
    color: #dbeafe;
    text-align: left;
    font-size: 13px;
    margin-bottom: 28px;
    line-height: 1.6;
}

.header-card {
    background: #ffffff;
    padding: 26px 30px;
    border-radius: 16px;
    margin-bottom: 22px;
    box-shadow: 0 18px 40px rgba(31, 41, 55, 0.12);
    border-left: 7px solid var(--accent);
    border-top: 1px solid rgba(255,255,255,0.8);
}

.header-title {
    font-size: 32px;
    font-weight: 900;
    color: #0f172a;
    letter-spacing: -1px;
}

.header-title i {
    color: var(--accent);
    margin-right: 10px;
}

.header-subtitle {
    font-size: 14px;
    color: #6b7280;
    margin-top: 8px;
    font-weight: 600;
}

.kpi-card {
    position: relative;
    padding: 16px 18px;
    border-radius: 12px;
    color: #1f2937;
    text-align: left;
    box-shadow: 0 14px 28px rgba(31, 41, 55, 0.10);
    border: 1px solid #edf0f3;
    transition: all 0.25s ease-in-out;
    min-height: 168px;
    overflow: hidden;
    background: #ffffff;
}

.kpi-card:hover {
    transform: translateY(-4px);
    box-shadow: 0 18px 36px rgba(31, 41, 55, 0.15);
}

.kpi-card::after {
    content: "";
    position: absolute;
    width: 86px;
    height: 86px;
    right: -26px;
    top: -28px;
    border-radius: 999px;
    background: var(--kpi-soft, #f3f4f6);
}

.kpi-title {
    font-size: 12px;
    color: #374151;
    font-weight: 900;
    text-transform: uppercase;
    letter-spacing: 0.4px;
    display: flex;
    align-items: center;
    gap: 8px;
}

.kpi-title i {
    width: 34px;
    height: 34px;
    min-width: 34px;
    display: inline-flex;
    align-items: center;
    justify-content: center;
    border-radius: 50%;
    color: #ffffff;
    background: var(--kpi-color, #ff7a66);
    font-size: 16px;
    margin-right: 2px;
    box-shadow: 0 8px 18px var(--kpi-shadow, rgba(255, 122, 102, .25));
}

.kpi-value {
    font-size: 31px;
    font-weight: 900;
    margin-top: 14px;
    color: #0f172a;
    line-height: 1;
}

.kpi-unit {
    font-size: 11px;
    margin-top: 7px;
    color: #475569;
    line-height: 1.25;
    font-weight: 700;
}

.kpi-unit b {
    display: inline-flex;
    align-items: center;
    max-width: 100%;
    font-size: 11px;
    line-height: 1.25;
    white-space: normal;
    overflow-wrap: anywhere;
    color: var(--kpi-color, #ff7a66);
    margin-top: 4px;
    font-weight: 900;
}

.estado-dot {
    width: 7px;
    height: 7px;
    min-width: 7px;
    border-radius: 50%;
    background: var(--kpi-color, #ff7a66);
    display: inline-block;
    margin-right: 6px;
}

.section-title {
    color: #202231;
    font-size: 24px;
    font-weight: 900;
    margin-top: 16px;
    margin-bottom: 16px;
    letter-spacing: -0.4px;
}

.section-title i {
    color: var(--accent);
    margin-right: 8px;
}

div[role="radiogroup"] label {
    background-color: rgba(255,255,255,0.035);
    padding: 12px 14px;
    border-radius: 12px;
    margin-bottom: 9px;
    border: 1px solid rgba(255,255,255,0.12);
    transition: all .2s ease;
}

div[role="radiogroup"] label:hover {
    background-color: rgba(255,122,102,0.18);
    border-color: rgba(255,122,102,0.45);
    transform: translateX(3px);
}

div.stDownloadButton > button {
    background: #ff7a66;
    color: white;
    border: none;
    border-radius: 12px;
    padding: 12px 22px;
    font-weight: 900;
    font-size: 14px;
    box-shadow: 0 12px 24px rgba(255,122,102,0.25);
    transition: all 0.25s ease-in-out;
}

div.stDownloadButton > button:hover {
    transform: translateY(-2px);
    background: #e95f4f;
    color: white;
    box-shadow: 0 15px 30px rgba(255,122,102,0.35);
}

/* TABLAS CLARAS TIPO DASHBOARD */
.tabla-oscura-wrapper {
    width: 100%;
    max-height: 320px;
    overflow-y: auto;
    overflow-x: auto;
    border-radius: 14px;
    border: 1px solid #e5e7eb;
    box-shadow: 0 14px 28px rgba(31,41,55,0.08);
    margin-top: 14px;
    margin-bottom: 26px;
    background: #ffffff;
}

.tabla-oscura-wrapper::-webkit-scrollbar {
    width: 10px;
    height: 10px;
}

.tabla-oscura-wrapper::-webkit-scrollbar-track {
    background: #f3f4f6;
    border-radius: 999px;
}

.tabla-oscura-wrapper::-webkit-scrollbar-thumb {
    background: #cbd5e1;
    border-radius: 999px;
    border: 2px solid #f3f4f6;
}

.tabla-oscura-wrapper::-webkit-scrollbar-thumb:hover {
    background: #94a3b8;
}

.tabla-oscura {
    width: 100%;
    border-collapse: collapse;
    background: #ffffff !important;
    color: #1f2937 !important;
    font-size: 13px;
}

.tabla-oscura thead th {
    background: #202231 !important;
    color: #ffffff !important;
    font-weight: 900;
    padding: 12px 14px;
    border: 1px solid #202231;
    text-align: left;
    position: sticky;
    top: 0;
    z-index: 2;
}

.tabla-oscura tbody td {
    background: #ffffff !important;
    color: #374151 !important;
    padding: 11px 14px;
    border-bottom: 1px solid #edf0f3;
    font-weight: 650;
}

.tabla-oscura tbody tr:nth-child(even) td {
    background: #f8fafc !important;
}

.tabla-oscura tbody tr:hover td {
    background: #fff1ee !important;
}

.tabla-oscura .celda-estado {
    color: white !important;
    font-weight: 900;
    border-radius: 999px;
    padding: 6px 10px;
    display: inline-block;
    min-width: 220px;
    text-align: center;
    box-shadow: 0 6px 14px rgba(31,41,55,0.12);
}

.tabla-oscura .fila-total td {
    background: #dff4dc !important;
    color: #202231 !important;
    font-weight: 950;
}

[data-testid="stDataFrame"] {
    background-color: #ffffff !important;
    color: #1f2937 !important;
    border-radius: 14px;
    overflow: hidden;
}

.js-plotly-plot, .plot-container, .svg-container {
    border-radius: 14px !important;
}

[data-testid="stExpander"] {
    background: #ffffff;
    border-radius: 14px;
    border: 1px solid #e5e7eb;
    box-shadow: 0 10px 25px rgba(31,41,55,0.08);
}

.chart-helper {
    background: transparent;
    border: none;
    padding: 0;
    margin: 0 0 18px 0;
}

.balance-hero {
    background: linear-gradient(135deg, #ffffff 0%, #f8fafc 60%, #eef9f6 100%);
    border: 1px solid rgba(226, 232, 240, 0.95);
    border-left: 7px solid #ff6f5c;
    border-radius: 20px;
    padding: 22px 26px;
    margin-bottom: 20px;
    box-shadow: 0 18px 42px rgba(15, 23, 42, 0.08);
}

.balance-hero-title {
    display: flex;
    align-items: center;
    gap: 12px;
    color: #0f172a;
    font-size: 24px;
    font-weight: 950;
    letter-spacing: -0.5px;
    margin-bottom: 8px;
}

.balance-hero-title i {
    width: 42px;
    height: 42px;
    display: inline-flex;
    align-items: center;
    justify-content: center;
    color: #ffffff;
    background: linear-gradient(135deg, #ff7a66, #ef4444);
    border-radius: 14px;
    box-shadow: 0 12px 22px rgba(239, 68, 68, 0.22);
}

.balance-hero-text {
    color: #475569;
    font-size: 14px;
    font-weight: 650;
    line-height: 1.55;
    max-width: 1050px;
}

.balance-metric-grid {
    display: grid;
    grid-template-columns: repeat(4, minmax(0, 1fr));
    gap: 16px;
    margin: 4px 0 24px 0;
}

.balance-metric-card {
    background: #ffffff;
    border: 1px solid #e5e7eb;
    border-radius: 18px;
    padding: 18px 18px 16px 18px;
    box-shadow: 0 14px 32px rgba(15, 23, 42, 0.075);
    min-height: 132px;
    position: relative;
    overflow: hidden;
}

.balance-metric-card::after {
    content: "";
    position: absolute;
    width: 90px;
    height: 90px;
    right: -32px;
    top: -32px;
    border-radius: 999px;
    background: var(--metric-soft, #e0f2fe);
}

.balance-metric-icon {
    width: 38px;
    height: 38px;
    display: inline-flex;
    align-items: center;
    justify-content: center;
    border-radius: 14px;
    background: var(--metric-color, #0284c7);
    color: #ffffff;
    margin-bottom: 12px;
    box-shadow: 0 12px 22px var(--metric-shadow, rgba(2, 132, 199, 0.20));
}

.balance-metric-label {
    color: #475569;
    font-size: 12px;
    font-weight: 900;
    text-transform: uppercase;
    letter-spacing: 0.35px;
}

.balance-metric-value {
    color: #0f172a;
    font-size: 28px;
    font-weight: 950;
    margin-top: 5px;
    line-height: 1;
}

.balance-metric-caption {
    color: #64748b;
    font-size: 12px;
    font-weight: 700;
    margin-top: 7px;
}

.chart-card {
    background: #ffffff;
    border: 1px solid rgba(226, 232, 240, 0.95);
    border-radius: 22px;
    padding: 22px 24px 18px 24px;
    margin-bottom: 26px;
    box-shadow: 0 18px 46px rgba(15, 23, 42, 0.085);
}

.chart-card-header {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 12px;
    margin-bottom: 10px;
}

.chart-card-title {
    color: #0f172a;
    font-size: 22px;
    font-weight: 950;
    letter-spacing: -0.4px;
}

.chart-card-subtitle {
    color: #64748b;
    font-size: 13px;
    font-weight: 700;
    margin-top: 3px;
}

.chart-pill {
    display: inline-flex;
    align-items: center;
    gap: 8px;
    background: #f8fafc;
    color: #334155;
    border: 1px solid #e2e8f0;
    padding: 9px 12px;
    border-radius: 999px;
    font-size: 12px;
    font-weight: 900;
    white-space: nowrap;
}

.month-summary-grid {
    display: grid;
    grid-template-columns: repeat(12, minmax(70px, 1fr));
    gap: 8px;
    margin-top: -12px;
    margin-bottom: 24px;
}

.month-summary-item {
    border-radius: 12px;
    overflow: hidden;
    border: 1px solid #e2e8f0;
    box-shadow: 0 8px 18px rgba(15,23,42,0.06);
    background: #ffffff;
}

.month-summary-head {
    background: #243746;
    color: #ffffff;
    text-align: center;
    font-weight: 950;
    padding: 8px 4px;
    font-size: 12px;
}

.month-summary-value {
    background: var(--month-color, #22c55e);
    color: #ffffff;
    text-align: center;
    font-weight: 950;
    padding: 9px 4px;
    font-size: 13px;
}



.balance-section-label {
    display: inline-flex;
    align-items: center;
    gap: 9px;
    color: #0f172a;
    font-size: 15px;
    font-weight: 950;
    margin: 2px 0 12px 2px;
}

.balance-section-label i {
    color: #ff6f5c;
}

.selected-balance-grid {
    margin-bottom: 22px;
}

.balance-main-card {
    min-height: 150px;
    padding: 18px;
}

.balance-metric-top {
    display: flex;
    align-items: center;
    gap: 12px;
    position: relative;
    z-index: 2;
}

.balance-metric-value span,
.annual-value span {
    font-size: 13px;
    color: #64748b;
    font-weight: 850;
}

.month-panel {
    background: linear-gradient(135deg, #ffffff 0%, #f8fafc 100%);
    border: 1px solid #e2e8f0;
    border-radius: 20px;
    padding: 18px 18px 20px 18px;
    margin: 18px 0 24px 0;
    box-shadow: 0 14px 34px rgba(15, 23, 42, 0.075);
}

.month-panel-header,
.annual-panel-header {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 14px;
    margin-bottom: 14px;
}

.month-panel-kicker,
.annual-panel-kicker {
    color: #ff6f5c;
    font-size: 12px;
    font-weight: 950;
    text-transform: uppercase;
    letter-spacing: .45px;
}

.month-panel-title,
.annual-panel-title {
    color: #0f172a;
    font-size: 20px;
    font-weight: 950;
    letter-spacing: -0.3px;
    margin-top: 3px;
}

.month-panel-note,
.annual-panel-badge {
    background: #eff6ff;
    color: #1d4ed8;
    border: 1px solid #bfdbfe;
    border-radius: 999px;
    padding: 8px 12px;
    font-size: 12px;
    font-weight: 900;
    white-space: nowrap;
}

.month-summary-grid {
    margin-top: 0 !important;
    margin-bottom: 0 !important;
    gap: 10px !important;
}

.month-summary-item {
    border-radius: 14px !important;
    border: 1px solid #dbe3ed !important;
    box-shadow: 0 10px 22px rgba(15,23,42,0.07) !important;
    background: #ffffff !important;
}

.month-summary-head {
    background: #0f2438 !important;
    padding: 8px 4px !important;
}

.month-summary-value {
    background: var(--month-color, #16a34a) !important;
    padding: 10px 4px 4px 4px !important;
    font-size: 15px !important;
}

.month-summary-status {
    background: var(--month-color, #16a34a);
    color: rgba(255,255,255,.92);
    text-align: center;
    font-weight: 850;
    padding: 0 4px 9px 4px;
    font-size: 10px;
}

.annual-panel {
    background: #ffffff;
    border: 1px solid #e2e8f0;
    border-radius: 22px;
    padding: 20px;
    margin: 0 0 28px 0;
    box-shadow: 0 18px 42px rgba(15, 23, 42, 0.08);
}

.annual-card-grid {
    display: grid;
    grid-template-columns: repeat(4, minmax(0, 1fr));
    gap: 14px;
}

.annual-info-card {
    background: linear-gradient(135deg, #ffffff 0%, var(--annual-soft, #f1f5f9) 180%);
    border: 1px solid #e2e8f0;
    border-radius: 18px;
    padding: 16px;
    position: relative;
    overflow: hidden;
}

.annual-info-card::before {
    content: "";
    position: absolute;
    width: 88px;
    height: 88px;
    right: -34px;
    top: -34px;
    border-radius: 999px;
    background: var(--annual-soft, #f1f5f9);
}

.annual-icon {
    width: 38px;
    height: 38px;
    display: inline-flex;
    align-items: center;
    justify-content: center;
    border-radius: 13px;
    background: var(--annual-color, #0284c7);
    color: #ffffff;
    margin-bottom: 10px;
    box-shadow: 0 12px 22px rgba(15,23,42,.12);
    position: relative;
    z-index: 2;
}

.annual-label {
    color: #475569;
    font-size: 12px;
    font-weight: 950;
    text-transform: uppercase;
    letter-spacing: .35px;
}

.annual-value {
    color: #0f172a;
    font-size: 26px;
    font-weight: 950;
    margin-top: 6px;
}

.annual-caption {
    color: #64748b;
    font-size: 12px;
    font-weight: 750;
    margin-top: 6px;
}

@media (max-width: 1200px) {
    .annual-card-grid { grid-template-columns: repeat(2, minmax(0, 1fr)); }
}

@media (max-width: 760px) {
    .annual-card-grid { grid-template-columns: 1fr; }
    .month-panel-header, .annual-panel-header { align-items: flex-start; flex-direction: column; }
}

@media (max-width: 1200px) {
    .balance-metric-grid { grid-template-columns: repeat(2, minmax(0, 1fr)); }
    .month-summary-grid { grid-template-columns: repeat(6, minmax(70px, 1fr)); }
}

@media (max-width: 760px) {
    .balance-metric-grid { grid-template-columns: 1fr; }
    .month-summary-grid { grid-template-columns: repeat(3, minmax(70px, 1fr)); }
}

.balance-note {
    color: #475569;
    font-size: 13px;
    font-weight: 650;
    margin-top: -8px;
    margin-bottom: 16px;
}

.month-panel-clean {
    background: #ffffff;
    border: 1px solid #e2e8f0;
    border-radius: 20px;
    padding: 20px 22px 8px 22px;
    margin-top: 24px;
    box-shadow: 0 16px 34px rgba(15, 23, 42, 0.08);
}
.month-panel-clean-head {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 16px;
}
.month-card-native {
    background: var(--month-bg);
    border: 1px solid color-mix(in srgb, var(--month-color) 28%, #e2e8f0);
    border-left: 5px solid var(--month-color);
    border-radius: 16px;
    padding: 14px 12px;
    margin-top: 10px;
    min-height: 105px;
    box-shadow: 0 10px 22px rgba(15, 23, 42, 0.08);
}
.month-card-top {
    font-size: 13px;
    font-weight: 900;
    color: #334155;
    text-transform: uppercase;
    letter-spacing: .4px;
}
.month-card-value {
    font-size: 24px;
    line-height: 1;
    margin-top: 12px;
    font-weight: 950;
    color: var(--month-color);
}
.month-card-label {
    margin-top: 8px;
    font-size: 11px;
    font-weight: 850;
    color: #64748b;
}

.footer {
    text-align: center;
    color: #6b7280;
    font-size: 13px;
    margin-top: 30px;
    padding: 20px;
    border-top: 1px solid #e5e7eb;
    font-weight: 700;
}


/* Menú lateral jerárquico con iconos Font Awesome */
section[data-testid="stSidebar"] div[role="radiogroup"] {
    display: flex !important;
    flex-direction: column !important;
    gap: 8px !important;
}

section[data-testid="stSidebar"] div[role="radiogroup"] label {
    gap: 8px !important;
    width: fit-content !important;
    min-width: 165px !important;
    border: 1px solid rgba(148, 163, 184, 0.28) !important;
    background: rgba(15, 42, 82, 0.62) !important;
    border-radius: 14px !important;
    padding: 11px 14px !important;
    transition: all .22s ease !important;
    box-shadow: 0 8px 18px rgba(0,0,0,.08) !important;
}

section[data-testid="stSidebar"] div[role="radiogroup"] label:hover {
    background: rgba(30, 64, 115, 0.82) !important;
    border-color: rgba(255, 122, 102, 0.72) !important;
    transform: translateX(3px);
}

section[data-testid="stSidebar"] div[role="radiogroup"] label p {
    font-size: 15px !important;
    letter-spacing: -0.2px;
    font-weight: 850 !important;
    display: flex !important;
    align-items: center !important;
    gap: 9px !important;
    margin: 0 !important;
}

section[data-testid="stSidebar"] div[role="radiogroup"] label p::before {
    font-family: "Font Awesome 6 Free" !important;
    font-weight: 900 !important;
    width: 18px;
    min-width: 18px;
    text-align: center;
    color: #ff7a66;
    font-size: 15px;
}

/* Padre: Variables Meteorológicas */
section[data-testid="stSidebar"] div[role="radiogroup"] label:nth-of-type(1) {
    min-width: 205px !important;
    background: linear-gradient(135deg, rgba(30, 64, 115, .92), rgba(15, 42, 82, .72)) !important;
    border-left: 4px solid #ff7a66 !important;
}
section[data-testid="stSidebar"] div[role="radiogroup"] label:nth-of-type(1) p::before { content: "\f743"; }

/* Hijos de Variables Meteorológicas */
section[data-testid="stSidebar"] div[role="radiogroup"] label:nth-of-type(2),
section[data-testid="stSidebar"] div[role="radiogroup"] label:nth-of-type(3),
section[data-testid="stSidebar"] div[role="radiogroup"] label:nth-of-type(4),
section[data-testid="stSidebar"] div[role="radiogroup"] label:nth-of-type(5),
section[data-testid="stSidebar"] div[role="radiogroup"] label:nth-of-type(6) {
    margin-left: 22px !important;
    min-width: 150px !important;
    background: rgba(9, 30, 67, .58) !important;
}
section[data-testid="stSidebar"] div[role="radiogroup"] label:nth-of-type(2) p::before { content: "\f73d"; }
section[data-testid="stSidebar"] div[role="radiogroup"] label:nth-of-type(3) p::before { content: "\f769"; }
section[data-testid="stSidebar"] div[role="radiogroup"] label:nth-of-type(4) p::before { content: "\f185"; }
section[data-testid="stSidebar"] div[role="radiogroup"] label:nth-of-type(5) p::before { content: "\f72e"; }
section[data-testid="stSidebar"] div[role="radiogroup"] label:nth-of-type(6) p::before { content: "\f4d8"; }

/* Opción independiente: Balance Hídrico */
section[data-testid="stSidebar"] div[role="radiogroup"] label:nth-of-type(7) {
    margin-top: 14px !important;
    min-width: 180px !important;
    background: linear-gradient(135deg, rgba(15, 42, 82, .76), rgba(6, 33, 71, .88)) !important;
    border-left: 4px solid #38bdf8 !important;
}
section[data-testid="stSidebar"] div[role="radiogroup"] label:nth-of-type(7) p::before {
    content: "\f773";
    color: #38bdf8;
}
</style>
""", unsafe_allow_html=True)
