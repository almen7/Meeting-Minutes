from datetime import date
import html
import os
import pandas as pd
import streamlit as st
from src.extractor import generar_minuta
from src.exporter import generar_excel, generar_markdown

st.set_page_config(
    page_title="Acta de Reunión",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Estilo Editorial Parisino con contraste y profundidad
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;0,600;0,700;1,500;1,600&family=DM+Sans:wght@400;500;700&display=swap');

    /* Fondo general con textura sutil y calidez */
    [data-testid="stAppViewContainer"] {
        background-color: #F8F1EB;
        background-image:
            radial-gradient(at 10% 10%, rgba(245, 201, 214, 0.32) 0px, transparent 45%),
            radial-gradient(at 90% 15%, rgba(232, 217, 193, 0.38) 0px, transparent 40%),
            radial-gradient(#D8B8C0 0.7px, transparent 0.7px);
        background-size: 100% 100%, 100% 100%, 24px 24px;
    }

    [data-testid="stHeader"] {
        background: transparent;
    }

    html, body, [class*="css"] {
        font-family: 'DM Sans', sans-serif;
        color: #362723;
    }

    .block-container {
        padding-top: 1.8rem;
        padding-bottom: 3.5rem;
        max-width: 1080px;
    }

    /* Portada editorial oscura (Espresso & Burgundy) */
    .editorial-hero {
        background: linear-gradient(135deg, #362723 0%, #4B1D2F 100%);
        border-radius: 20px;
        padding: 12px;
        box-shadow: 0 18px 40px rgba(54, 39, 35, 0.18);
        margin-bottom: 2rem;
    }

    .editorial-hero-inner {
        border: 1px solid rgba(245, 201, 214, 0.35);
        border-radius: 14px;
        padding: 2.3rem 2.5rem;
        display: flex;
        flex-direction: column;
        align-items: center;
        text-align: center;
    }

    .editorial-kicker {
        display: inline-block;
        font-size: 0.72rem;
        letter-spacing: 0.24em;
        text-transform: uppercase;
        color: #F5C9D6;
        border-bottom: 1px solid rgba(245, 201, 214, 0.4);
        padding-bottom: 0.35rem;
        margin-bottom: 0.85rem;
        font-weight: 500;
    }

    .editorial-title {
        font-family: 'Cormorant Garamond', serif;
        font-size: 3.7rem;
        font-weight: 600;
        color: #FAF4EE;
        line-height: 1.05;
        margin: 0 0 0.65rem 0;
        letter-spacing: 0.01em;
    }

    .editorial-title span {
        font-style: italic;
        color: #F5C9D6;
        font-weight: 500;
    }

    .editorial-subtitle {
        font-size: 0.96rem;
        color: #E8D9C1;
        max-width: 560px;
        width: 100%;
        margin: 0 auto !important;
        text-align: center !important;
        line-height: 1.5;
    }

    /* Tarjetas de Streamlit con sombra y relieve */
    [data-testid="stVerticalBlockBorderWrapper"] {
        background-color: #FFFDFB;
        border: 1px solid #E5D4C8 !important;
        border-radius: 18px !important;
        padding: 0.75rem 1rem !important;
        box-shadow: 0 10px 28px rgba(54, 39, 35, 0.06);
    }

    .section-heading {
        font-family: 'Cormorant Garamond', serif;
        font-size: 1.55rem;
        font-weight: 700;
        color: #4B1D2F;
        margin: 0 0 0.2rem 0;
        display: flex;
        align-items: center;
        gap: 0.5rem;
    }

    .section-kicker {
        font-size: 0.7rem;
        letter-spacing: 0.16em;
        text-transform: uppercase;
        color: #9E4B63;
        font-weight: 700;
        margin-bottom: 0.15rem;
    }

    /* Tarjetas de métricas personalizadas */
    .metrics-grid {
        display: grid;
        grid-template-columns: repeat(3, 1fr);
        gap: 1rem;
        margin: 1.4rem 0 1.6rem 0;
    }

    .metric-card {
        background: #FFFDFB;
        border-radius: 16px;
        padding: 1.2rem 1.4rem;
        border: 1px solid #E5D4C8;
        box-shadow: 0 8px 22px rgba(54, 39, 35, 0.06);
        position: relative;
        overflow: hidden;
    }

    .metric-card.peony { border-top: 4px solid #C8748E; }
    .metric-card.nude { border-top: 4px solid #8A6B5C; }
    .metric-card.green { border-top: 4px solid #7E9687; }

    .metric-label {
        font-size: 0.74rem;
        letter-spacing: 0.14em;
        text-transform: uppercase;
        color: #7A5C58;
        font-weight: 700;
        margin-bottom: 0.25rem;
    }

    .metric-value {
        font-family: 'Cormorant Garamond', serif;
        font-size: 2.6rem;
        font-weight: 700;
        color: #362723;
        line-height: 1;
    }

    /* Tarjeta editorial de Resumen Ejecutivo */
    .summary-card {
        background: linear-gradient(135deg, #FBF0F3 0%, #FFFDFB 100%);
        border: 1px solid #E8C7D1;
        border-left: 5px solid #4B1D2F;
        border-radius: 16px;
        padding: 1.5rem 1.8rem;
        box-shadow: 0 10px 26px rgba(75, 29, 47, 0.07);
        margin-bottom: 1.2rem;
    }

    .summary-text {
        font-size: 1rem;
        line-height: 1.65;
        color: #362723;
        margin: 0.5rem 0 0 0;
    }

    /* Tarjetas de Acuerdos y Riesgos */
    .list-card {
        background: #FFFDFB;
        border: 1px solid #E5D4C8;
        border-radius: 16px;
        padding: 1.4rem 1.6rem;
        box-shadow: 0 10px 26px rgba(54, 39, 35, 0.06);
        height: 100%;
        margin-bottom: 1.2rem;
    }

    .list-card.agreements {
        border-top: 4px solid #7E9687;
    }

    .list-card.risks {
        border-top: 4px solid #9E4B63;
        background: linear-gradient(180deg, #FDF6F8 0%, #FFFDFB 40%);
    }

    .editorial-list {
        list-style: none;
        padding-left: 0;
        margin: 0.8rem 0 0 0;
    }

    .editorial-list li {
        position: relative;
        padding-left: 1.2rem;
        margin-bottom: 0.65rem;
        line-height: 1.5;
        font-size: 0.95rem;
        color: #362723;
    }

    .editorial-list li::before {
        content: "•";
        position: absolute;
        left: 0;
        color: #9E4B63;
        font-weight: 700;
        font-size: 1.1rem;
        line-height: 1.3;
    }

    .list-card.agreements .editorial-list li::before {
        color: #5D7A68;
    }

    /* Inputs más cálidos */
    textarea, input {
        border-radius: 12px !important;
    }

    /* Botones con relieve */
    .stButton > button {
        border-radius: 999px;
        font-weight: 500;
        padding: 0.55rem 1.5rem;
        transition: all 0.2s ease;
        box-shadow: 0 4px 12px rgba(54, 39, 35, 0.08);
    }

    .stButton > button[kind="secondary"] {
        background-color: #F6E2E8;
        color: #4B1D2F;
        border: 1px solid #DCBAC5;
    }

    .stButton > button[kind="secondary"]:hover {
        background-color: #EED0DA;
        border-color: #4B1D2F;
        transform: translateY(-1px);
    }

    .stButton > button[kind="primary"] {
        background: linear-gradient(135deg, #362723 0%, #4B1D2F 100%);
        border: none;
        color: #FAF4EE;
        box-shadow: 0 8px 18px rgba(75, 29, 47, 0.22);
    }

    .stButton > button[kind="primary"]:hover {
        background: linear-gradient(135deg, #4B1D2F 0%, #6B2A42 100%);
        transform: translateY(-1px);
    }

    .stDownloadButton > button {
        border-radius: 999px;
        font-weight: 500;
        width: 100%;
        background-color: #FFFDFB;
        color: #4B1D2F;
        border: 1.5px solid #4B1D2F;
        box-shadow: 0 6px 16px rgba(54, 39, 35, 0.06);
        transition: all 0.2s ease;
    }

    .stDownloadButton > button:hover {
        background-color: #4B1D2F;
        color: #FAF4EE;
        transform: translateY(-1px);
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# Encabezado editorial
st.markdown(
    """
    <div class="editorial-hero">
        <div class="editorial-hero-inner">
            <div class="editorial-kicker">Edition N° 01 · Workspace</div>
            <h1 class="editorial-title">Acta de <span>Reunión</span></h1>
            <p class="editorial-subtitle">
                Convierte transcripciones desordenadas en acuerdos claros, plan de acción editable y Excel listo para compartir.
            </p>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

# Estado de sesión
if "transcripcion" not in st.session_state:
    st.session_state["transcripcion"] = ""
if "minuta" not in st.session_state:
    st.session_state["minuta"] = None
if "fecha_usada" not in st.session_state:
    st.session_state["fecha_usada"] = ""


def cargar_ejemplo(ruta: str):
    with open(ruta, "r", encoding="utf-8") as f:
        st.session_state["transcripcion"] = f.read()

def obtener_codigo_acceso() -> str:
    codigo = os.getenv("APP_ACCESS_CODE", "")
    if not codigo:
        try:
            codigo = st.secrets.get("APP_ACCESS_CODE", "")
        except Exception:
            codigo = ""
    return codigo

# Tarjeta de entrada
with st.container(border=True):
    st.markdown('<div class="section-kicker">Paso 01</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-heading">Datos de la reunión</div>', unsafe_allow_html=True)

    col1, col2 = st.columns([1, 2])
    with col1:
        fecha_reunion = st.date_input("Fecha", value=date(2027, 1, 11))
    with col2:
        archivo_subido = st.file_uploader("Subir transcripción (.txt)", type=["txt"])
        if archivo_subido is not None:
            st.session_state["transcripcion"] = archivo_subido.read().decode("utf-8")

    transcripcion = st.text_area(
        "Transcripción",
        key="transcripcion",
        height=190,
        placeholder="Pega aquí las notas o transcripción de la reunión...",
    )
    codigo_requerido = obtener_codigo_acceso()
    codigo_ingresado = ""
    if codigo_requerido:
        col_pass, _ = st.columns([1.5, 2.9])
        with col_pass:
            codigo_ingresado = st.text_input(
                "Código de acceso",
                type="password",
                placeholder="Ingresa el código para generar",
            )
    col_gen, col_espacio, col_es, col_en = st.columns([1.5, 0.7, 1.1, 1.1])
    with col_gen:
        generar = st.button("Generar minuta", type="primary", use_container_width=True)
    with col_es:
        st.button(
            "Ejemplo ES",
            on_click=cargar_ejemplo,
            args=("sample_data/reunion_ejemplo.txt",),
            use_container_width=True,
        )
    with col_en:
        st.button(
            "Ejemplo EN",
            on_click=cargar_ejemplo,
            args=("sample_data/meeting_sample_en.txt",),
            use_container_width=True,
        )
if generar:
    if codigo_requerido and codigo_ingresado != codigo_requerido:
        st.error("Código de acceso incorrecto o vacío.")
    elif not transcripcion.strip():
        st.warning("Primero pega una transcripción o presiona 'Cargar ejemplo'.")
    elif len(transcripcion) > 15000:
        st.warning("La transcripción es demasiado larga (máximo 15.000 caracteres).")
    else:
        with st.spinner("Estructurando acuerdos y tareas..."):
            try:
                fecha_str = fecha_reunion.strftime("%Y-%m-%d")
                st.session_state["minuta"] = generar_minuta(transcripcion, fecha_str)
                st.session_state["fecha_usada"] = fecha_str
            except Exception as e:
                st.error(f"No se pudo procesar la reunión: {e}")

# Resultados
if st.session_state["minuta"] is not None:
    minuta = st.session_state["minuta"]

    # Métricas con color y relieve
    st.markdown(
        f"""
        <div class="metrics-grid">
            <div class="metric-card green">
                <div class="metric-label">Acuerdos tomados</div>
                <div class="metric-value">{len(minuta.acuerdos)}</div>
            </div>
            <div class="metric-card nude">
                <div class="metric-label">Tareas en plan</div>
                <div class="metric-value">{len(minuta.plan_de_accion)}</div>
            </div>
            <div class="metric-card peony">
                <div class="metric-label">Riesgos y bloqueos</div>
                <div class="metric-value">{len(minuta.riesgos_y_bloqueos)}</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # Resumen ejecutivo en tarjeta Peony + Burgundy
    resumen_seguro = html.escape(minuta.resumen_ejecutivo)
    st.markdown(
        f"""
        <div class="summary-card">
            <div class="section-kicker">Síntesis</div>
            <div class="section-heading">Resumen ejecutivo</div>
            <p class="summary-text">{resumen_seguro}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # Acuerdos y Riesgos lado a lado con acentos distintos
    col_izq, col_der = st.columns(2)
    with col_izq:
        items_acuerdos = "".join(
            f"<li>{html.escape(a)}</li>" for a in minuta.acuerdos
        ) or "<li>No se registraron acuerdos explícitos.</li>"
        st.markdown(
            f"""
            <div class="list-card agreements">
                <div class="section-kicker">Decisiones</div>
                <div class="section-heading">Acuerdos</div>
                <ul class="editorial-list">{items_acuerdos}</ul>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with col_der:
        items_riesgos = "".join(
            f"<li>{html.escape(r)}</li>" for r in minuta.riesgos_y_bloqueos
        ) or "<li>No se detectaron riesgos o bloqueos.</li>"
        st.markdown(
            f"""
            <div class="list-card risks">
                <div class="section-kicker">Atención</div>
                <div class="section-heading">Riesgos y bloqueos</div>
                <ul class="editorial-list">{items_riesgos}</ul>
            </div>
            """,
            unsafe_allow_html=True,
        )

    # Plan de acción editable
    with st.container(border=True):
        st.markdown('<div class="section-kicker">Seguimiento</div>', unsafe_allow_html=True)
        st.markdown('<div class="section-heading">Plan de acción</div>', unsafe_allow_html=True)
        st.caption("Haz doble clic en cualquier celda para ajustar responsables, fechas o prioridades antes de exportar.")

        df_inicial = pd.DataFrame(
            [item.model_dump() for item in minuta.plan_de_accion],
            columns=["tarea", "responsable", "fecha_limite", "prioridad"],
        )
        df_editado = st.data_editor(
            df_inicial,
            num_rows="dynamic",
            use_container_width=True,
            key="editor_acciones",
        )

    # Exportación
    excel_bytes = generar_excel(minuta, df_editado)
    md_texto = generar_markdown(minuta, df_editado, st.session_state["fecha_usada"])

    st.write("")
    col_dl1, col_dl2 = st.columns(2)
    with col_dl1:
        st.download_button(
            label="Descargar Excel (.xlsx)",
            data=excel_bytes,
            file_name=f"minuta_{st.session_state['fecha_usada']}.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        )
    with col_dl2:
        st.download_button(
            label="Descargar Markdown (.md)",
            data=md_texto,
            file_name=f"minuta_{st.session_state['fecha_usada']}.md",
            mime="text/markdown",
        )

    with st.expander("Ver versión lista para copiar en un correo"):
        st.code(md_texto, language="markdown")