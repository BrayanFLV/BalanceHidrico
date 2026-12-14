import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from io import BytesIO
from html import escape

st.set_page_config(
    page_title="Balance Hídrico",
    page_icon="Assest/Logo.png",
    layout="wide"
)

# =========================
# ESTILOS + ICONOS
# =========================

st.markdown("""
<link rel="stylesheet"
href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.1/css/all.min.css">
""", unsafe_allow_html=True)

from dashboard_styles import aplicar_estilos

aplicar_estilos()


# =========================
# CLASIFICACIONES
# =========================
def clasificar_precipitacion(valor):
    # Clasificación mensual de precipitación acumulada
    if pd.isna(valor):
        return "Sin dato"
    if valor < 110:
        return "Déficit hídrico severo"
    elif 110 <= valor < 200:
        return "Déficit hídrico leve"
    elif 200 <= valor <= 400:
        return "Disponibilidad hídrica adecuada"
    return "Exceso hídrico"


def clasificar_precipitacion_diaria(valor):
    # Clasificación diaria de precipitación en palma de aceite (mm/día)
    if pd.isna(valor):
        return "Sin dato"
    if valor < 4:
        return "Inadecuada (déficit)"
    elif 4 <= valor < 5:
        return "Adecuada (subóptima)"
    elif 5 <= valor <= 7:
        return "Óptima"
    return "Alta (exceso)"


def clasificar_precipitacion_total_anual(valor):
    if pd.isna(valor):
        return "Sin dato"
    if 2000 <= valor <= 2500:
        return "Disponibilidad hídrica altamente adecuada"
    elif 1700 <= valor < 2000 or 2500 < valor <= 3000:
        return "Disponibilidad hídrica adecuada"
    elif 1400 <= valor < 1700 or 3000 < valor <= 4000:
        return "Disponibilidad hídrica moderadamente adecuada"
    elif valor < 1100:
        return "Déficit hídrico severo"
    elif valor > 5000:
        return "Exceso hídrico severo"
    return "Condición hídrica no óptima"


def clasificar_temperatura(valor):
    if pd.isna(valor):
        return "Sin dato"
    if 24 <= valor <= 28:
        return "Régimen térmico óptimo"
    elif 20 <= valor <= 35:
        return "Régimen térmico subóptimo"
    elif valor < 20 or valor > 36:
        return "Régimen térmico limitante severo"
    return "Régimen térmico restrictivo"


def clasificar_radiacion(valor):
    if pd.isna(valor):
        return "Sin dato"
    if 9 <= valor <= 22:
        return "Radiación fotosintéticamente óptima"
    elif valor < 9:
        return "Radiación fotosintéticamente deficiente"
    return "Radiación fotosintéticamente adecuada"


def clasificar_viento(valor):
    if pd.isna(valor):
        return "Sin dato"
    if valor < 10:
        return "Régimen de viento favorable"
    elif 10 <= valor <= 15:
        return "Régimen de viento moderado"
    return "Régimen de viento limitante severo"


def clasificar_etc(valor):
    if pd.isna(valor):
        return "Sin dato"
    if 3.5 <= valor <= 4.5:
        return "Demanda evaporativa balanceada"
    elif 4.5 < valor <= 5.0:
        return "Demanda evaporativa moderada"
    elif 5.0 < valor <= 5.5:
        return "Demanda evaporativa elevada"
    return "Demanda evaporativa crítica"


# =========================
# COLORES
# =========================
def mapa_colores():
    return {
        "Inadecuada (déficit)": "#dc2626",
        "Adecuada (subóptima)": "#eab308",
        "Óptima": "#16a34a",
        "Alta (exceso)": "#2563eb",

        "Disponibilidad hídrica altamente adecuada": "#16a34a",
        "Disponibilidad hídrica adecuada": "#16a34a",
        "Disponibilidad hídrica moderadamente adecuada": "#eab308",
        "Condición hídrica no óptima": "#f97316",
        "Déficit hídrico leve": "#f97316",
        "Déficit hídrico severo": "#dc2626",
        "Exceso hídrico": "#2563eb",
        "Exceso hídrico severo": "#dc2626",
        "Régimen térmico óptimo": "#16a34a",
        "Régimen térmico subóptimo": "#eab308",
        "Régimen térmico restrictivo": "#f97316",
        "Régimen térmico limitante severo": "#dc2626",
        "Radiación fotosintéticamente óptima": "#16a34a",
        "Radiación fotosintéticamente adecuada": "#eab308",
        "Radiación fotosintéticamente deficiente": "#dc2626",
        "Régimen de viento favorable": "#16a34a",
        "Régimen de viento moderado": "#eab308",
        "Régimen de viento limitante severo": "#dc2626",
        "Demanda evaporativa balanceada": "#16a34a",
        "Demanda evaporativa moderada": "#eab308",
        "Demanda evaporativa elevada": "#f97316",
        "Demanda evaporativa crítica": "#dc2626",
        "Sin dato": "#64748b"
    }


def color_estado(estado):
    return mapa_colores().get(estado, "#64748b")


def fondo_kpi(estado):
    return "#ffffff"


def color_kpi_suave(estado):
    color = color_estado(estado)
    suaves = {
        "#16a34a": "#dcfce7",
        "#eab308": "#fef3c7",
        "#f97316": "#ffedd5",
        "#dc2626": "#fee2e2",
        "#2563eb": "#dbeafe",
        "#64748b": "#f1f5f9"
    }
    return suaves.get(color, "#f1f5f9")


# =========================
# COMPONENTES
# =========================
def crear_kpi(titulo, valor, unidad, estado=None, icono="fa-circle"):
    if pd.isna(valor):
        valor = 0

    color = color_estado(estado)
    fondo = fondo_kpi(estado)
    suave = color_kpi_suave(estado)

    st.markdown(f"""
        <div class="kpi-card" style="background:{fondo}; --kpi-color:{color}; --kpi-soft:{suave}; --kpi-shadow:{color}33;">
            <div class="kpi-title">
                <i class="fa-solid {icono}"></i>{titulo}
            </div>
            <div class="kpi-value">{valor:,.1f}</div>
            <div class="kpi-unit">{unidad}</div>
            <div class="kpi-unit">Estado:<br><b><span class="estado-dot"></span>{estado}</b></div>
        </div>
    """, unsafe_allow_html=True)


def mostrar_tabla_oscura(tabla, altura=320):
    tabla_html = tabla.copy()

    def formatear_valor(valor):
        if isinstance(valor, (int, float)) and not pd.isna(valor):
            return f"{valor:,.2f}"
        return "" if pd.isna(valor) else escape(str(valor))

    html = f'<div class="tabla-oscura-wrapper" style="max-height:{altura}px;"><table class="tabla-oscura">'
    html += '<thead><tr>'

    for columna in tabla_html.columns:
        html += f'<th>{escape(str(columna))}</th>'

    html += '</tr></thead><tbody>'

    for _, fila in tabla_html.iterrows():
        clase_fila = "fila-total" if str(fila.get("Periodo", "")).upper() == "TOTAL PERIODO" else ""
        html += f'<tr class="{clase_fila}">'

        for columna in tabla_html.columns:
            valor = fila[columna]

            if columna == "Estado":
                color = color_estado(valor)
                html += f'<td><span class="celda-estado" style="background:{color};">{escape(str(valor))}</span></td>'
            else:
                html += f'<td>{formatear_valor(valor)}</td>'

        html += '</tr>'

    html += '</tbody></table></div>'
    st.markdown(html, unsafe_allow_html=True)

def grafica_climatica(data, x, y, titulo, unidad, clasificador):
    data = data.copy()
    data["Estado"] = data[y].apply(clasificador)

    etiqueta_x = "Día" if x == "Día" else "Mes"

    fig = px.bar(
        data,
        x=x,
        y=y,
        color="Estado",
        text=y,
        title=titulo,
        color_discrete_map=mapa_colores(),
        template="plotly_white"
    )

    fig.add_scatter(
        x=data[x],
        y=data[y],
        mode="lines+markers",
        name="Tendencia",
        line=dict(width=3, color="#202231"),
        marker=dict(size=8, color="#ff7a66")
    )

    fig.update_traces(
        hovertemplate=f"<b>{etiqueta_x}:</b> %{{x}}<br><b>Valor:</b> %{{y:.2f}} {unidad}"
    )

    fig.update_traces(
        selector=dict(type="bar"),
        texttemplate="%{text:.1f}",
        textposition="outside"
    )

    fig.update_layout(
        height=520,
        title_font_size=26,
        title_font=dict(
            color="#111827",
            family="Inter",
            size=26
        ),
        hovermode="x unified",
        plot_bgcolor="#fbfbfc",
        paper_bgcolor="#ffffff",
        font=dict(
            color="#111827",
            family="Inter",
            size=14
        ),
        legend_title_text="Clasificación técnica",
        bargap=0.35,
        margin=dict(l=35, r=35, t=70, b=45),
        xaxis_title=etiqueta_x,
        yaxis_title=unidad,
        xaxis=dict(
            showgrid=False,
            linecolor="#cbd5e1",
            tickfont=dict(color="#0f172a", size=13, family="Inter"),
            title_font=dict(color="#0f172a", size=14, family="Inter"),
            categoryorder="array",
            categoryarray=[
                "Enero", "Febrero", "Marzo", "Abril", "Mayo", "Junio",
                "Julio", "Agosto", "Septiembre", "Octubre", "Noviembre", "Diciembre"
            ] if x != "Día" else None
        ),
        yaxis=dict(
            gridcolor="#d8e0ea",
            zerolinecolor="#cbd5e1",
            linecolor="#cbd5e1",
            tickfont=dict(color="#0f172a", size=13, family="Inter"),
            title_font=dict(color="#0f172a", size=14, family="Inter")
        ),
        legend=dict(
            bgcolor="rgba(255,255,255,0.96)",
            bordercolor="#cbd5e1",
            borderwidth=1,
            font=dict(color="#0f172a", size=12, family="Inter"),
            title_font=dict(color="#0f172a", size=13, family="Inter")
        )
    )

    fig.update_xaxes(
        tickfont=dict(color="#0f172a", size=13, family="Inter"),
        title_font=dict(color="#0f172a", size=14, family="Inter"),
        showline=True,
        linewidth=1,
        linecolor="#cbd5e1",
        mirror=False
    )
    fig.update_yaxes(
        tickfont=dict(color="#0f172a", size=13, family="Inter"),
        title_font=dict(color="#0f172a", size=14, family="Inter"),
        showline=True,
        linewidth=1,
        linecolor="#cbd5e1",
        gridcolor="#d8e0ea",
        zerolinecolor="#cbd5e1"
    )

    st.plotly_chart(fig, use_container_width=True)



def _normalizar_columna_balance(df_balance, nombre):
    """Devuelve una serie numérica segura para los campos del balance hídrico."""
    if nombre not in df_balance.columns:
        return 0
    return pd.to_numeric(df_balance[nombre], errors="coerce").fillna(0)


def preparar_balance_diario(data):
    data_balance = data.copy()

    for columna in ["Lamina_Disponible", "Exceso", "Deficit", "P_efectiva"]:
        data_balance[columna] = _normalizar_columna_balance(data_balance, columna)

    if "Fecha" in data_balance.columns:
        data_balance["Fecha"] = pd.to_datetime(data_balance["Fecha"], errors="coerce")
    else:
        data_balance["Fecha"] = pd.NaT

    data_balance["Fecha"] = data_balance["Fecha"].fillna(
        pd.to_datetime(
            data_balance["Año"].astype(str) + "-" +
            data_balance["Mes"].astype(str).str.zfill(2) + "-" +
            data_balance["Día"].astype(str).str.zfill(2),
            errors="coerce"
        )
    )

    data_balance = data_balance.dropna(subset=["Fecha"]).copy()

    balance_diario = (
        data_balance
        .groupby(["Fecha", "Día", "Mes", "Mes_nombre"], as_index=False)
        .agg({
            "Lamina_Disponible": "mean",
            "Exceso": "sum",
            "Deficit": "sum",
            "P_efectiva": "sum"
        })
        .sort_values("Fecha")
    )

    balance_diario["Deficit_Grafico"] = balance_diario["Deficit"].apply(lambda x: -abs(x) if x != 0 else 0)
    balance_diario["Etiqueta"] = balance_diario["Fecha"].dt.strftime("%d-%b")
    balance_diario["Sin_Datos"] = (
        (balance_diario["Lamina_Disponible"].abs() < 0.0001) &
        (balance_diario["Exceso"].abs() < 0.0001) &
        (balance_diario["Deficit"].abs() < 0.0001) &
        (balance_diario["P_efectiva"].abs() < 0.0001)
    )

    return balance_diario


def preparar_balance_mensual(data):
    balance_diario = preparar_balance_diario(data)

    if balance_diario.empty:
        return pd.DataFrame(columns=["Mes", "Mes_nombre", "Lamina_Disponible", "Exceso", "Deficit", "P_efectiva", "Deficit_Grafico"])

    balance_mensual = (
        balance_diario
        .groupby(["Mes", "Mes_nombre"], as_index=False)
        .agg({
            "Lamina_Disponible": "mean",
            "Exceso": "sum",
            "Deficit": "sum",
            "P_efectiva": "sum"
        })
    )

    balance_mensual["Mes_nombre"] = pd.Categorical(
        balance_mensual["Mes_nombre"],
        categories=orden_meses,
        ordered=True
    )

    balance_mensual = balance_mensual.sort_values("Mes_nombre").copy()
    balance_mensual["Deficit_Grafico"] = balance_mensual["Deficit"].apply(lambda x: -abs(x) if x != 0 else 0)

    return balance_mensual



def _fmt_num(valor):
    try:
        if pd.isna(valor):
            return "0.0"
        return f"{float(valor):,.1f}"
    except Exception:
        return "0.0"


def mostrar_cards_balance(data_balance, titulo_periodo="Periodo seleccionado"):
    if data_balance.empty:
        return

    lamina_prom = data_balance["Lamina_Disponible"].mean()
    precip_total = data_balance["P_efectiva"].sum()
    exceso_total = data_balance["Exceso"].sum()
    deficit_total = abs(data_balance["Deficit"].sum())

    st.markdown(f"""
    <div class="balance-section-label">
        <i class="fa-solid fa-chart-simple"></i>
        Indicadores del filtro seleccionado
    </div>
    <div class="balance-metric-grid selected-balance-grid">
        <div class="balance-metric-card balance-main-card" style="--metric-color:#0284c7; --metric-soft:#e0f2fe; --metric-shadow:rgba(2,132,199,.22);">
            <div class="balance-metric-top">
                <div class="balance-metric-icon"><i class="fa-solid fa-water"></i></div>
                <div>
                    <div class="balance-metric-label">Lámina disponible</div>
                    <div class="balance-metric-caption">Promedio · {escape(titulo_periodo)}</div>
                </div>
            </div>
            <div class="balance-metric-value">{_fmt_num(lamina_prom)} <span>mm</span></div>
        </div>
        <div class="balance-metric-card balance-main-card" style="--metric-color:#2563eb; --metric-soft:#dbeafe; --metric-shadow:rgba(37,99,235,.22);">
            <div class="balance-metric-top">
                <div class="balance-metric-icon"><i class="fa-solid fa-cloud-rain"></i></div>
                <div>
                    <div class="balance-metric-label">Precipitación efectiva</div>
                    <div class="balance-metric-caption">Acumulado del periodo</div>
                </div>
            </div>
            <div class="balance-metric-value">{_fmt_num(precip_total)} <span>mm</span></div>
        </div>
        <div class="balance-metric-card balance-main-card" style="--metric-color:#06b6d4; --metric-soft:#cffafe; --metric-shadow:rgba(6,182,212,.22);">
            <div class="balance-metric-top">
                <div class="balance-metric-icon"><i class="fa-solid fa-arrow-up-wide-short"></i></div>
                <div>
                    <div class="balance-metric-label">Exceso</div>
                    <div class="balance-metric-caption">Agua por encima del balance</div>
                </div>
            </div>
            <div class="balance-metric-value">{_fmt_num(exceso_total)} <span>mm</span></div>
        </div>
        <div class="balance-metric-card balance-main-card" style="--metric-color:#dc2626; --metric-soft:#fee2e2; --metric-shadow:rgba(220,38,38,.22);">
            <div class="balance-metric-top">
                <div class="balance-metric-icon"><i class="fa-solid fa-arrow-down-wide-short"></i></div>
                <div>
                    <div class="balance-metric-label">Déficit</div>
                    <div class="balance-metric-caption">Necesidad hídrica acumulada</div>
                </div>
            </div>
            <div class="balance-metric-value">{_fmt_num(deficit_total)} <span>mm</span></div>
        </div>
    </div>
    """, unsafe_allow_html=True)


def mostrar_cards_anuales_balance(data_balance, anio):
    if data_balance.empty:
        return

    lamina_prom = data_balance["Lamina_Disponible"].mean()
    lamina_min = data_balance["Lamina_Disponible"].min()
    precip_total = data_balance["P_efectiva"].sum()
    exceso_total = data_balance["Exceso"].sum()
    deficit_total = abs(data_balance["Deficit"].sum())
    dias_deficit = int((data_balance["Deficit"].abs() > 0.0001).sum())
    dias_exceso = int((data_balance["Exceso"].abs() > 0.0001).sum())

    st.markdown(f"""
    <div class="annual-panel">
        <div class="annual-panel-header">
            <div>
                <div class="annual-panel-kicker"><i class="fa-solid fa-layer-group"></i> Resumen anual</div>
                <div class="annual-panel-title">Indicadores generales del balance hídrico {anio}</div>
            </div>
            <div class="annual-panel-badge">Año completo</div>
        </div>
        <div class="annual-card-grid">
            <div class="annual-info-card" style="--annual-color:#0284c7; --annual-soft:#e0f2fe;">
                <div class="annual-icon"><i class="fa-solid fa-water"></i></div>
                <div class="annual-label">Lámina promedio</div>
                <div class="annual-value">{_fmt_num(lamina_prom)} <span>mm</span></div>
                <div class="annual-caption">Mínima registrada: <b>{_fmt_num(lamina_min)} mm</b></div>
            </div>
            <div class="annual-info-card" style="--annual-color:#2563eb; --annual-soft:#dbeafe;">
                <div class="annual-icon"><i class="fa-solid fa-cloud-rain"></i></div>
                <div class="annual-label">Precipitación efectiva</div>
                <div class="annual-value">{_fmt_num(precip_total)} <span>mm</span></div>
                <div class="annual-caption">Total acumulado anual</div>
            </div>
            <div class="annual-info-card" style="--annual-color:#06b6d4; --annual-soft:#cffafe;">
                <div class="annual-icon"><i class="fa-solid fa-arrow-up-wide-short"></i></div>
                <div class="annual-label">Exceso</div>
                <div class="annual-value">{_fmt_num(exceso_total)} <span>mm</span></div>
                <div class="annual-caption">Días con exceso: <b>{dias_exceso}</b></div>
            </div>
            <div class="annual-info-card" style="--annual-color:#dc2626; --annual-soft:#fee2e2;">
                <div class="annual-icon"><i class="fa-solid fa-arrow-down-wide-short"></i></div>
                <div class="annual-label">Déficit</div>
                <div class="annual-value">{_fmt_num(deficit_total)} <span>mm</span></div>
                <div class="annual-caption">Días con déficit: <b>{dias_deficit}</b></div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)


def mostrar_resumen_mensual_balance(data_balance):
    if data_balance.empty:
        return

    meses_corto = ["Ene", "Feb", "Mar", "Abr", "May", "Jun", "Jul", "Ago", "Sep", "Oct", "Nov", "Dic"]
    resumen = data_balance.groupby("Mes", as_index=False).agg({"Deficit": "sum"})

    st.markdown("""
    <div class="month-panel-clean">
        <div class="month-panel-clean-head">
            <div>
                <div class="month-panel-kicker"><i class="fa-solid fa-table-cells-large"></i> Control mensual</div>
                <div class="month-panel-title">Déficit acumulado por mes</div>
            </div>
            <div class="month-panel-note">Valores en mm</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    cols = st.columns(6, gap="small")
    for idx, mes in enumerate(range(1, 13)):
        valor = resumen.loc[resumen["Mes"] == mes, "Deficit"]
        valor = abs(float(valor.iloc[0])) if len(valor) else 0
        color = "#f97316" if valor >= 50 else "#16a34a"
        bg = "#fff7ed" if valor >= 50 else "#f0fdf4"
        estado = "Alto" if valor >= 50 else "Controlado"
        with cols[idx % 6]:
            st.markdown(f"""
            <div class="month-card-native" style="--month-color:{color}; --month-bg:{bg};">
                <div class="month-card-top">{meses_corto[mes-1]}</div>
                <div class="month-card-value">{valor:.1f}</div>
                <div class="month-card-label">{estado}</div>
            </div>
            """, unsafe_allow_html=True)

    st.markdown("<div style='height:18px;'></div>", unsafe_allow_html=True)

def _layout_balance(fig, altura=500, margen_t=78):
    fig.update_layout(
        height=altura,
        barmode="overlay",
        bargap=0.12,
        plot_bgcolor="#fbfcfe",
        paper_bgcolor="#ffffff",
        font=dict(color="#0f172a", family="Inter", size=13),
        title=None,
        margin=dict(l=68, r=28, t=margen_t, b=62),
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.04,
            xanchor="left",
            x=0,
            bgcolor="rgba(255,255,255,0.95)",
            bordercolor="#e2e8f0",
            borderwidth=1,
            font=dict(color="#0f172a", size=12)
        ),
        hovermode="x unified"
    )

    fig.update_xaxes(
        title_text="Fecha",
        tickformat="%d-%b",
        showgrid=True,
        gridcolor="#e8edf3",
        linecolor="#cbd5e1",
        tickfont=dict(color="#334155", size=11),
        title_font=dict(color="#334155", size=13)
    )

    fig.update_yaxes(
        title_text="Lámina de agua (mm)",
        gridcolor="#e8edf3",
        zerolinecolor="#0f172a",
        linecolor="#cbd5e1",
        tickfont=dict(color="#334155", size=12),
        title_font=dict(color="#334155", size=13)
    )

    return fig


def grafica_balance_hidrico(data_balance, titulo, subtitulo=""):
    data_balance = data_balance.copy()

    if data_balance.empty:
        st.warning("No hay datos disponibles para construir el balance hídrico con los filtros seleccionados.")
        return

    fig = go.Figure()

    fig.add_trace(go.Scatter(
        x=data_balance["Fecha"],
        y=data_balance["Lamina_Disponible"],
        name="Lámina disponible",
        mode="lines",
        line=dict(color="#0284c7", width=3),
        fill="tozeroy",
        fillcolor="rgba(56,189,248,0.38)",
        hovertemplate="<b>%{x|%d-%b-%Y}</b><br>Lámina disponible: %{y:.2f} mm<extra></extra>"
    ))

    fig.add_trace(go.Bar(
        x=data_balance["Fecha"],
        y=data_balance["P_efectiva"],
        name="Precipitación efectiva",
        marker_color="#2563eb",
        opacity=0.58,
        hovertemplate="<b>%{x|%d-%b-%Y}</b><br>Precipitación efectiva: %{y:.2f} mm<extra></extra>"
    ))

    fig.add_trace(go.Scatter(
        x=data_balance["Fecha"],
        y=data_balance["Exceso"],
        name="Exceso",
        mode="lines",
        line=dict(color="#06b6d4", width=2),
        hovertemplate="<b>%{x|%d-%b-%Y}</b><br>Exceso: %{y:.2f} mm<extra></extra>"
    ))

    fig.add_trace(go.Scatter(
        x=data_balance["Fecha"],
        y=data_balance["Deficit_Grafico"],
        name="Déficit",
        mode="lines",
        line=dict(color="#dc2626", width=3),
        fill="tozeroy",
        fillcolor="rgba(239,68,68,0.36)",
        hovertemplate="<b>%{x|%d-%b-%Y}</b><br>Déficit: %{y:.2f} mm<extra></extra>"
    ))

    fig.add_hline(y=0, line_width=1.5, line_color="#0f172a")
    fig = _layout_balance(fig, altura=500, margen_t=60)

    st.markdown(f'''
    <div class="chart-card">
        <div class="chart-card-header">
            <div>
                <div class="chart-card-title">{escape(titulo)}</div>
                <div class="chart-card-subtitle">{escape(subtitulo)}</div>
            </div>
            <div class="chart-pill"><i class="fa-solid fa-filter"></i> Filtro seleccionado</div>
        </div>
    ''', unsafe_allow_html=True)
    st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False, "responsive": True})
    st.markdown('</div>', unsafe_allow_html=True)


def grafica_balance_anual_estilo(data_balance, anio):
    data_balance = data_balance.copy()

    if data_balance.empty:
        st.warning("No hay datos disponibles para construir el balance hídrico anual.")
        return

    data_balance = data_balance.sort_values("Fecha").copy()
    max_lamina = max(65, float(data_balance["Lamina_Disponible"].max()) if not data_balance.empty else 65)

    fig = go.Figure()

    sin_datos = data_balance[data_balance["Sin_Datos"]]
    if not sin_datos.empty:
        grupos = (sin_datos["Fecha"].diff().dt.days.ne(1)).cumsum()
        primero = True
        for _, grupo in sin_datos.groupby(grupos):
            fig.add_vrect(
                x0=grupo["Fecha"].min(),
                x1=grupo["Fecha"].max(),
                fillcolor="#94a3b8",
                opacity=0.18,
                line_width=0,
                annotation_text="Sin datos" if primero else None,
                annotation_position="top left" if primero else None,
                annotation_font_color="#64748b"
            )
            primero = False

    fig.add_trace(go.Scatter(
        x=data_balance["Fecha"],
        y=data_balance["Lamina_Disponible"],
        name="Lámina disponible",
        mode="lines",
        line=dict(color="#0284c7", width=2.8),
        fill="tozeroy",
        fillcolor="rgba(56,189,248,0.48)",
        hovertemplate="<b>%{x|%d-%b-%Y}</b><br>Lámina disponible: %{y:.2f} mm<extra></extra>"
    ))

    fig.add_trace(go.Bar(
        x=data_balance["Fecha"],
        y=data_balance["P_efectiva"],
        name="Precipitación efectiva",
        marker_color="#2563eb",
        opacity=0.55,
        hovertemplate="<b>%{x|%d-%b-%Y}</b><br>Precipitación efectiva: %{y:.2f} mm<extra></extra>"
    ))

    fig.add_trace(go.Scatter(
        x=data_balance["Fecha"],
        y=data_balance["Exceso"],
        name="Exceso",
        mode="lines",
        line=dict(color="#06b6d4", width=1.8),
        hovertemplate="<b>%{x|%d-%b-%Y}</b><br>Exceso: %{y:.2f} mm<extra></extra>"
    ))

    fig.add_trace(go.Scatter(
        x=data_balance["Fecha"],
        y=data_balance["Deficit_Grafico"],
        name="Déficit",
        mode="lines",
        line=dict(color="#dc2626", width=3),
        fill="tozeroy",
        fillcolor="rgba(239,68,68,0.42)",
        hovertemplate="<b>%{x|%d-%b-%Y}</b><br>Déficit: %{y:.2f} mm<extra></extra>"
    ))

    fig.add_hline(y=0, line_width=1.4, line_color="#0f172a")
    fig.add_hline(
        y=max_lamina,
        line_width=2,
        line_dash="dash",
        line_color="#737373",
        annotation_text="LAD máxima",
        annotation_position="top right"
    )

    fig = _layout_balance(fig, altura=520, margen_t=62)
    fig.update_xaxes(dtick="M1", tickangle=-45)

    st.markdown(f'''
    <div class="chart-card">
        <div class="chart-card-header">
            <div>
                <div class="chart-card-title">Balance hídrico anual - {anio}</div>
                <div class="chart-card-subtitle">Lámina disponible, exceso, déficit y precipitación efectiva durante todo el año.</div>
            </div>
            <div class="chart-pill"><i class="fa-solid fa-calendar-days"></i> Vista anual</div>
        </div>
    ''', unsafe_allow_html=True)
    st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False, "responsive": True})
    st.markdown('</div>', unsafe_allow_html=True)

    mostrar_resumen_mensual_balance(data_balance)
    mostrar_cards_anuales_balance(data_balance, anio)


def tabla_balance_hidrico(data_balance, periodo_columna):
    if data_balance.empty:
        return

    tabla = data_balance[[periodo_columna, "Lamina_Disponible", "P_efectiva", "Exceso", "Deficit_Grafico"]].copy()
    tabla = tabla.rename(columns={
        periodo_columna: "Periodo",
        "Lamina_Disponible": "Lámina disponible (mm)",
        "P_efectiva": "P. efectiva (mm)",
        "Exceso": "Exceso (mm)",
        "Deficit_Grafico": "Déficit (mm)"
    })

    for columna in tabla.columns:
        if columna != "Periodo":
            tabla[columna] = tabla[columna].round(2)

    mostrar_tabla_oscura(tabla, altura=320)


def etiqueta_periodo(eje_x):
    if eje_x == "Día":
        return "Día"
    if eje_x == "Mes_nombre":
        return "Mes"
    return "Periodo"


def tabla_estados(data, eje_x, variable, clasificador, unidad, tipo_calculo="sum", clasificador_total=None):
    tabla = data.copy()
    tabla["Estado"] = tabla[variable].apply(clasificador)

    nombre_periodo = etiqueta_periodo(eje_x)

    tabla = tabla[[eje_x, variable, "Estado"]].rename(columns={
        eje_x: nombre_periodo,
        variable: f"Valor ({unidad})"
    })

    total_valor = data[variable].mean() if tipo_calculo == "mean" else data[variable].sum()
    estado_total = clasificador_total(total_valor) if clasificador_total else clasificador(total_valor)

    fila_total = pd.DataFrame({
        nombre_periodo: ["TOTAL PERIODO"],
        f"Valor ({unidad})": [round(total_valor, 2)],
        "Estado": [estado_total]
    })

    tabla = pd.concat([tabla, fila_total], ignore_index=True)
    tabla[nombre_periodo] = tabla[nombre_periodo].astype(str)
    tabla[f"Valor ({unidad})"] = tabla[f"Valor ({unidad})"].round(2)

    mostrar_tabla_oscura(tabla)

    return tabla


def construir_tabla(data, eje_x, variable, clasificador, unidad, tipo_calculo="sum", clasificador_total=None):
    tabla = data.copy()
    tabla["Estado"] = tabla[variable].apply(clasificador)

    nombre_periodo = etiqueta_periodo(eje_x)

    tabla = tabla[[eje_x, variable, "Estado"]].rename(columns={
        eje_x: nombre_periodo,
        variable: f"Valor ({unidad})"
    })

    total_valor = data[variable].mean() if tipo_calculo == "mean" else data[variable].sum()
    estado_total = clasificador_total(total_valor) if clasificador_total else clasificador(total_valor)

    fila_total = pd.DataFrame({
        nombre_periodo: ["TOTAL PERIODO"],
        f"Valor ({unidad})": [round(total_valor, 2)],
        "Estado": [estado_total]
    })

    tabla = pd.concat([tabla, fila_total], ignore_index=True)
    tabla[nombre_periodo] = tabla[nombre_periodo].astype(str)
    tabla[f"Valor ({unidad})"] = tabla[f"Valor ({unidad})"].round(2)

    return tabla


# =========================
# EXPORTAR EXCEL
# =========================
def exportar_reporte_excel(df_grafica, df_filtrado, eje_x):
    output = BytesIO()

    clasificador_precipitacion_export = clasificar_precipitacion_diaria if eje_x == "Día" else clasificar_precipitacion
    clasificador_precipitacion_total_export = clasificar_precipitacion if eje_x == "Día" else clasificar_precipitacion_total_anual

    variables = [
        ("Precipitacion", "Precipitacion (mm)", "mm", clasificador_precipitacion_export, "sum", clasificador_precipitacion_total_export),
        ("Temperatura", "Temp.Media (°C)", "°C", clasificar_temperatura, "mean", None),
        ("Radiacion RM", "RM", "MJ/m²/día", clasificar_radiacion, "mean", None),
        ("Viento", "Vel.Viento (km/h)", "km/h", clasificar_viento, "mean", None),
        ("ETc", "ETc", "mm", clasificar_etc, "mean", None)
    ]

    with pd.ExcelWriter(output, engine="xlsxwriter") as writer:
        workbook = writer.book

        fmt_title = workbook.add_format({"bold": True, "font_size": 16, "font_color": "white", "bg_color": "#064e3b"})
        fmt_header = workbook.add_format({"bold": True, "font_color": "white", "bg_color": "#14532d", "border": 1})
        fmt_text = workbook.add_format({"border": 1})
        fmt_num = workbook.add_format({"num_format": "0.00", "border": 1})

        def fmt_estado(estado):
            return workbook.add_format({"font_color": color_estado(estado), "bold": True, "border": 1})

        resumen = pd.DataFrame({
            "Indicador": ["Precipitación", "Temperatura", "Radiación RM", "Viento", "ETc"],
            "Valor": [
                df_filtrado["Precipitacion (mm)"].sum(),
                df_filtrado["Temp.Media (°C)"].mean(),
                df_filtrado["RM"].mean(),
                df_filtrado["Vel.Viento (km/h)"].mean(),
                df_filtrado["ETc"].mean()
            ],
            "Unidad": ["mm", "°C", "MJ/m²/día", "km/h", "mm"],
            "Clasificación": [
                clasificador_precipitacion_total_export(df_filtrado["Precipitacion (mm)"].sum()),
                clasificar_temperatura(df_filtrado["Temp.Media (°C)"].mean()),
                clasificar_radiacion(df_filtrado["RM"].mean()),
                clasificar_viento(df_filtrado["Vel.Viento (km/h)"].mean()),
                clasificar_etc(df_filtrado["ETc"].mean())
            ]
        })

        resumen.to_excel(writer, sheet_name="Resumen", index=False, startrow=2)
        ws = writer.sheets["Resumen"]
        ws.write("A1", "Reporte climático general", fmt_title)
        ws.set_column("A:A", 28)
        ws.set_column("B:B", 14)
        ws.set_column("C:C", 16)
        ws.set_column("D:D", 48)

        for col in range(4):
            ws.write(2, col, resumen.columns[col], fmt_header)

        for row_idx, estado in enumerate(resumen["Clasificación"], start=3):
            ws.write(row_idx, 3, estado, fmt_estado(estado))

        df_filtrado.to_excel(writer, sheet_name="Datos filtrados", index=False)
        writer.sheets["Datos filtrados"].set_column(0, len(df_filtrado.columns), 18)

        for nombre, columna, unidad, clasificador, tipo, clasificador_total in variables:
            tabla = construir_tabla(df_grafica, eje_x, columna, clasificador, unidad, tipo, clasificador_total)
            sheet = nombre[:31]

            tabla.to_excel(writer, sheet_name=sheet, index=False, startrow=2)
            ws = writer.sheets[sheet]

            ws.write("A1", f"Reporte - {nombre}", fmt_title)
            ws.set_column("A:A", 22)
            ws.set_column("B:B", 18)
            ws.set_column("C:C", 52)

            for col in range(3):
                ws.write(2, col, tabla.columns[col], fmt_header)

            for row_idx in range(3, 3 + len(tabla)):
                ws.write(row_idx, 0, tabla.iloc[row_idx - 3, 0], fmt_text)
                ws.write(row_idx, 1, tabla.iloc[row_idx - 3, 1], fmt_num)
                estado = tabla.iloc[row_idx - 3, 2]
                ws.write(row_idx, 2, estado, fmt_estado(estado))

            chart = workbook.add_chart({"type": "column"})
            chart.add_series({
                "name": nombre,
                "categories": [sheet, 3, 0, 2 + len(tabla) - 1, 0],
                "values": [sheet, 3, 1, 2 + len(tabla) - 1, 1],
                "fill": {"color": "#16a34a"},
                "border": {"color": "#064e3b"}
            })

            line = workbook.add_chart({"type": "line"})
            line.add_series({
                "name": "Tendencia",
                "categories": [sheet, 3, 0, 2 + len(tabla) - 1, 0],
                "values": [sheet, 3, 1, 2 + len(tabla) - 1, 1],
                "line": {"color": "#2563eb", "width": 2.25}
            })

            chart.combine(line)
            chart.set_title({"name": nombre})
            chart.set_x_axis({"name": "Periodo"})
            chart.set_y_axis({"name": unidad})
            chart.set_style(10)

            ws.insert_chart("E4", chart, {"x_scale": 1.4, "y_scale": 1.3})

    output.seek(0)
    return output


# =========================
# CARGA EXCEL
# =========================
df = pd.read_excel("Balance_Hidrico_Sillatava.xlsx")

if "Fecha" in df.columns:
    df["Fecha"] = pd.to_datetime(df["Fecha"], errors="coerce")
else:
    df["Fecha"] = pd.NaT

df["Año"] = pd.to_numeric(df["Año"], errors="coerce")
df["Mes"] = pd.to_numeric(df["Mes"], errors="coerce")

if "Día" in df.columns:
    df["Día"] = pd.to_numeric(df["Día"], errors="coerce")
elif "Dia" in df.columns:
    df["Día"] = pd.to_numeric(df["Dia"], errors="coerce")
else:
    df["Día"] = 0

df = df.dropna(subset=["Año", "Mes"]).copy()

df["Año"] = df["Año"].astype(int)
df["Mes"] = df["Mes"].astype(int)
df["Día"] = df["Día"].fillna(0).astype(int)

if "RM" not in df.columns:
    if "Rn (MJ/m2/día)" in df.columns:
        df["RM"] = df["Rn (MJ/m2/día)"]
    elif "Rad.Solar (W/m^2)" in df.columns:
        df["RM"] = df["Rad.Solar (W/m^2)"]
    else:
        df["RM"] = 0

mapa_meses = {
    1: "Enero", 2: "Febrero", 3: "Marzo", 4: "Abril",
    5: "Mayo", 6: "Junio", 7: "Julio", 8: "Agosto",
    9: "Septiembre", 10: "Octubre", 11: "Noviembre", 12: "Diciembre"
}

orden_meses = list(mapa_meses.values())
df["Mes_nombre"] = df["Mes"].map(mapa_meses)


# =========================
# SIDEBAR
# =========================
try:
    st.sidebar.image("Assest/Logo.png", use_container_width=True)
except:
    pass

st.sidebar.markdown("""
<div class="sidebar-title">
    <i class="fa-solid fa-leaf"></i> Balance Hídrico<br>Extractora San Sebastiano
</div>
<div class="sidebar-subtitle">
    Monitoreo agrícola y<br>balance hídrico
</div>
<hr style="border:0;border-top:1px solid rgba(255,255,255,0.16);margin:20px 0 22px 0;">
""", unsafe_allow_html=True)

anio_seleccionado = st.sidebar.selectbox("Año de análisis", sorted(df["Año"].dropna().unique()))

df_anio_base = df[df["Año"] == anio_seleccionado].copy()

meses_disponibles = (
    df_anio_base[["Mes", "Mes_nombre"]]
    .drop_duplicates()
    .sort_values("Mes")["Mes_nombre"]
    .tolist()
)

meses_seleccionados = st.sidebar.multiselect(
    "Meses",
    meses_disponibles,
    default=["Enero"] if "Enero" in meses_disponibles else meses_disponibles[:1]
)

if len(meses_seleccionados) == 0:
    st.warning("Selecciona al menos un mes para visualizar el dashboard.")
    st.stop()

df_anio = df_anio_base[df_anio_base["Mes_nombre"].isin(meses_seleccionados)].copy()

st.markdown("""
<link rel="stylesheet"
href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.1/css/all.min.css">
""", unsafe_allow_html=True)

opciones_menu = {
    " Resumen General": "Resumen General",
    
    "Precipitación": "Precipitación",
    "Temperatura": "Temperatura",
    "Radiación Solar RM": "Radiación Solar RM",
    "Viento": "Viento",
    "ETc": "ETc",
    "Balance Hídrico": "Balance Hídrico",
}

menu_opcion = st.sidebar.radio(
    "Vista del dashboard",
    list(opciones_menu.keys())
)

menu = opciones_menu[menu_opcion]


# =========================
# DATA DINÁMICA
# =========================
if len(meses_seleccionados) == 1:
    eje_x = "Día"
    df_grafica = df_anio.groupby(["Día"]).agg({
        "Precipitacion (mm)": "sum",
        "Temp.Media (°C)": "mean",
        "RM": "mean",
        "Vel.Viento (km/h)": "mean",
        "ETc": "mean",
        "ETo (mm/día)": "mean",
        "Deficit": "sum",
        "Exceso": "sum"
    }).reset_index().sort_values("Día")
else:
    eje_x = "Mes_nombre"
    df_grafica = df_anio.groupby(["Mes", "Mes_nombre"]).agg({
        "Precipitacion (mm)": "sum",
        "Temp.Media (°C)": "mean",
        "RM": "mean",
        "Vel.Viento (km/h)": "mean",
        "ETc": "mean",
        "ETo (mm/día)": "mean",
        "Deficit": "sum",
        "Exceso": "sum"
    }).reset_index()

    df_grafica["Mes_nombre"] = pd.Categorical(
        df_grafica["Mes_nombre"],
        categories=orden_meses,
        ordered=True
    )

    df_grafica = df_grafica.sort_values("Mes_nombre")


# =========================
# CLASIFICACIÓN DINÁMICA DE PRECIPITACIÓN
# =========================
# Si hay un solo mes seleccionado, el gráfico y la tabla se muestran por día.
# En ese caso, la precipitación se clasifica con rangos diarios (mm/día).
# Si hay varios meses seleccionados, se clasifica con rangos mensuales.
clasificador_precipitacion_visual = clasificar_precipitacion_diaria if eje_x == "Día" else clasificar_precipitacion
clasificador_precipitacion_total = clasificar_precipitacion if eje_x == "Día" else clasificar_precipitacion_total_anual

# =========================
# KPIS
# =========================
periodo_texto = ", ".join(meses_seleccionados)

total_precipitacion = df_anio["Precipitacion (mm)"].sum()
temp_promedio = df_anio["Temp.Media (°C)"].mean()
radiacion_promedio = df_anio["RM"].mean()
viento_promedio = df_anio["Vel.Viento (km/h)"].mean()
etc_promedio = df_anio["ETc"].mean()

estado_precipitacion = clasificador_precipitacion_total(total_precipitacion)
estado_temperatura = clasificar_temperatura(temp_promedio)
estado_radiacion = clasificar_radiacion(radiacion_promedio)
estado_viento = clasificar_viento(viento_promedio)
estado_etc = clasificar_etc(etc_promedio)


# =========================
# HEADER
# =========================
st.markdown(f"""
<div class="header-card">
    <div class="header-title">
        <i class="fa-solid fa-chart-line"></i> Dashboard Balance Hídrico Extractora San Sebastiano - Año {anio_seleccionado}
    </div>
    <div class="header-subtitle">
        Periodo analizado: <b>{periodo_texto}</b> · Monitoreo agrícola y balance hídrico
    </div>
</div>
""", unsafe_allow_html=True)


col1, col2, col3, col4, col5 = st.columns(5, gap="medium")

with col1:
    crear_kpi("Precipitación", total_precipitacion, "mm", estado_precipitacion, "fa-cloud-rain")
with col2:
    crear_kpi("Temperatura", temp_promedio, "°C", estado_temperatura, "fa-temperature-high")
with col3:
    crear_kpi("Radiación RM", radiacion_promedio, "MJ/m²/día", estado_radiacion, "fa-sun")
with col4:
    crear_kpi("Viento", viento_promedio, "km/h", estado_viento, "fa-wind")
with col5:
    crear_kpi("ETc Promedio", etc_promedio, "mm", estado_etc, "fa-seedling")

st.markdown("<br>", unsafe_allow_html=True)


# =========================
# DESCARGA EXCEL
# =========================
excel_reporte = exportar_reporte_excel(df_grafica, df_anio, eje_x)

st.download_button(
    label="Exportar informe técnico en Excel",
    data=excel_reporte,
    file_name=f"reporte_climatico_{anio_seleccionado}.xlsx",
    mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
)

st.markdown("<br>", unsafe_allow_html=True)


# =========================
# VISTAS
# =========================
if menu == "Resumen General":
    st.markdown('<div class="section-title"><i class="fa-solid fa-gauge-high"></i> Resumen General</div>', unsafe_allow_html=True)

    grafica_climatica(df_grafica, eje_x, "Precipitacion (mm)", "Precipitación según periodo filtrado", "mm", clasificador_precipitacion_visual)
    tabla_estados(df_grafica, eje_x, "Precipitacion (mm)", clasificador_precipitacion_visual, "mm", "sum", clasificador_precipitacion_total)

    grafica_climatica(df_grafica, eje_x, "Temp.Media (°C)", "Temperatura promedio según periodo filtrado", "°C", clasificar_temperatura)
    tabla_estados(df_grafica, eje_x, "Temp.Media (°C)", clasificar_temperatura, "°C", "mean")

    grafica_climatica(df_grafica, eje_x, "RM", "Radiación solar RM según periodo filtrado", "MJ/m²/día", clasificar_radiacion)
    tabla_estados(df_grafica, eje_x, "RM", clasificar_radiacion, "MJ/m²/día", "mean")

    grafica_climatica(df_grafica, eje_x, "Vel.Viento (km/h)", "Velocidad del viento según periodo filtrado", "km/h", clasificar_viento)
    tabla_estados(df_grafica, eje_x, "Vel.Viento (km/h)", clasificar_viento, "km/h", "mean")

    grafica_climatica(df_grafica, eje_x, "ETc", "ETc promedio según periodo filtrado", "mm", clasificar_etc)
    tabla_estados(df_grafica, eje_x, "ETc", clasificar_etc, "mm", "mean")



elif menu == "Balance Hídrico":
    balance_diario_filtrado = preparar_balance_diario(df_anio)
    balance_diario_anual = preparar_balance_diario(df_anio_base)

    st.markdown(f"""
    <div class="balance-hero">
        <div class="balance-hero-title">
            <i class="fa-solid fa-water"></i>
            <span>Balance Hídrico</span>
        </div>
        <div class="balance-hero-text">
            Esta vista consolida el comportamiento hídrico usando únicamente <b>Lámina disponible</b>, <b>Exceso</b>, <b>Déficit</b> y <b>Precipitación efectiva</b>. El gráfico principal respeta los filtros del menú izquierdo y el resumen anual queda debajo con el mismo diseño.
        </div>
    </div>
    """, unsafe_allow_html=True)

    mostrar_cards_balance(balance_diario_filtrado, periodo_texto)

    if len(meses_seleccionados) == 1:
        titulo_balance = f"Balance hídrico diario - {meses_seleccionados[0]} {anio_seleccionado}"
        subtitulo_balance = "Detalle diario del mes seleccionado."
    else:
        titulo_balance = f"Balance hídrico diario - {periodo_texto} {anio_seleccionado}"
        subtitulo_balance = "Detalle diario de los meses seleccionados."

    grafica_balance_hidrico(
        balance_diario_filtrado,
        titulo_balance,
        subtitulo_balance
    )

    grafica_balance_anual_estilo(
        balance_diario_anual,
        anio_seleccionado
    )



elif menu == "Precipitación":
    st.markdown('<div class="section-title"><i class="fa-solid fa-cloud-rain"></i> Análisis de Precipitación</div>', unsafe_allow_html=True)
    grafica_climatica(df_grafica, eje_x, "Precipitacion (mm)", "Precipitación según periodo filtrado", "mm", clasificador_precipitacion_visual)
    tabla_estados(df_grafica, eje_x, "Precipitacion (mm)", clasificador_precipitacion_visual, "mm", "sum", clasificador_precipitacion_total)


elif menu == "Temperatura":
    st.markdown('<div class="section-title"><i class="fa-solid fa-temperature-high"></i> Análisis de Temperatura</div>', unsafe_allow_html=True)
    grafica_climatica(df_grafica, eje_x, "Temp.Media (°C)", "Temperatura promedio según periodo filtrado", "°C", clasificar_temperatura)
    tabla_estados(df_grafica, eje_x, "Temp.Media (°C)", clasificar_temperatura, "°C", "mean")


elif menu == "Radiación Solar RM":
    st.markdown('<div class="section-title"><i class="fa-solid fa-sun"></i> Análisis de Radiación Solar RM</div>', unsafe_allow_html=True)
    grafica_climatica(df_grafica, eje_x, "RM", "Radiación solar RM según periodo filtrado", "MJ/m²/día", clasificar_radiacion)
    tabla_estados(df_grafica, eje_x, "RM", clasificar_radiacion, "MJ/m²/día", "mean")


elif menu == "Viento":
    st.markdown('<div class="section-title"><i class="fa-solid fa-wind"></i> Análisis de Viento</div>', unsafe_allow_html=True)
    grafica_climatica(df_grafica, eje_x, "Vel.Viento (km/h)", "Velocidad del viento según periodo filtrado", "km/h", clasificar_viento)
    tabla_estados(df_grafica, eje_x, "Vel.Viento (km/h)", clasificar_viento, "km/h", "mean")


elif menu == "ETc":
    st.markdown('<div class="section-title"><i class="fa-solid fa-seedling"></i> Análisis de ETc</div>', unsafe_allow_html=True)
    grafica_climatica(df_grafica, eje_x, "ETc", "ETc promedio según periodo filtrado", "mm", clasificar_etc)
    tabla_estados(df_grafica, eje_x, "ETc", clasificar_etc, "mm", "mean")


with st.expander("Ver datos filtrados"):
    mostrar_tabla_oscura(df_anio.reset_index(drop=True), altura=360)


st.markdown("""
<div class="footer">
    Dashboard climático • Análisis agrícola • Balance hídrico • v1.0
</div>
""", unsafe_allow_html=True)