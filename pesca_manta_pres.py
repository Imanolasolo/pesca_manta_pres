import streamlit as st


# ---------------------------
# CONFIG
# ---------------------------

st.set_page_config(
    page_title="FiberGo PescaTech Manta",
    page_icon="🐟",
    layout="wide"
)


# ---------------------------
# ESTILOS
# ---------------------------

st.markdown(
    """
<style>

.main-title {
    font-size: 45px;
    font-weight: 800;
}

.subtitle {
    font-size: 22px;
    color: #555;
}

.card {
    background: #f7f9fc;
    padding: 20px;
    border-radius: 15px;
    margin-bottom: 15px;
    border: 1px solid #ddd;
}

</style>
""",
    unsafe_allow_html=True
)


# ---------------------------
# HEADER
# ---------------------------

st.markdown(
    """
<div class="main-title">
🐟 FiberGo PescaTech Manta
</div>

<div class="subtitle">
Portafolio de soluciones digitales e IA para la cadena pesquera de Manta, Ecuador
</div>
""",
    unsafe_allow_html=True
)

st.caption("Contexto de referencia: Manta, Ecuador - 2 de junio de 2026")

st.divider()


# ---------------------------
# MENU
# ---------------------------

tabs = st.tabs([
    "🌊 Visión",
    "🤖 Apps IA",
    "🧩 Soluciones"
])


# ---------------------------
# TAB 1
# ---------------------------

with tabs[0]:

    st.header("La visión para Pesca Manta")

    st.write(
        """
        Construir un ecosistema digital para conectar flota pesquera,
        plantas procesadoras, comercio mayorista/minorista y comprador final,
        mejorando trazabilidad, eficiencia operativa y acceso comercial.
        """
    )

    col1, col2, col3, col4, col5 = st.columns(5)

    with col1:
        st.markdown(
            """
            <div class="card">
            🚤 Armadoras de bajura

            Control de viajes,
            captura y costos diarios.
            </div>
            """,
            unsafe_allow_html=True
        )

    with col2:
        st.markdown(
            """
            <div class="card">
            🛳️ Armadoras de altura

            Planificación de faena,
            mantenimiento y logística.
            </div>
            """,
            unsafe_allow_html=True
        )

    with col3:
        st.markdown(
            """
            <div class="card">
            🏭 Procesadoras

            Producción, calidad,
            lotes y cumplimiento.
            </div>
            """,
            unsafe_allow_html=True
        )

    with col4:
        st.markdown(
            """
            <div class="card">
            🛒 Comerciantes

            Compras, inventario,
            precios y despacho.
            </div>
            """,
            unsafe_allow_html=True
        )

    with col5:
        st.markdown(
            """
            <div class="card">
            👤 Comprador final

            Compra confiable,
            origen y entrega.
            </div>
            """,
            unsafe_allow_html=True
        )

    st.subheader("Arquitectura propuesta")

    st.code(
        """
Flota (bajura/altura)
     |
Apps operativas + sensores + registro digital
     |
Núcleo de datos + IA (predicción, calidad, precios)
     |
Procesadoras / Comerciantes mayoristas y minoristas
     |
Canales B2B y B2C (app comprador final)
"""
    )


# ---------------------------
# TAB 2 APPS
# ---------------------------

with tabs[1]:

    st.header("Aplicaciones posibles para el sector pesca")

    apps = {
        "🧭 Flota Smart Manta": [
            "Bitácora digital de viaje y captura",
            "Consumo de combustible y rendimiento por embarcación",
            "Alertas de mantenimiento preventivo",
            "Control de tripulación y tiempos de faena"
        ],
        "🧊 Planta IA Calidad y Trazabilidad": [
            "Registro de lotes desde desembarque hasta despacho",
            "Checklist de calidad e inocuidad digital",
            "Alertas por quiebres de cadena de frío",
            "Trazabilidad por QR para auditoría y clientes"
        ],
        "📦 Mercado Mayorista Inteligente": [
            "Catálogo diario de disponibilidad por especie",
            "Motor de precios sugeridos según oferta y demanda",
            "Gestión de pedidos recurrentes para restaurantes y distribuidores",
            "Logística de despacho y confirmación de entrega"
        ],
        "🏪 Punto Pesquero Retail": [
            "Inventario y rotación para pescaderías",
            "Compras asistidas a mayoristas y procesadoras",
            "Promociones por frescura y vencimiento",
            "Control simple de caja y márgenes"
        ],
        "🛍️ CompraPez Manta": [
            "Marketplace para comprador individual",
            "Filtro por especie, frescura, corte y precio",
            "Compra programada con entrega local",
            "Historia del producto: origen y fecha de captura"
        ],
        "📡 Centro IA de Demanda y Precios": [
            "Predicción semanal de demanda por canal",
            "Escenarios de precio para bajura y altura",
            "Recomendaciones de abastecimiento",
            "Detección de oportunidades comerciales por temporada"
        ]
    }

    app_subtitles = {
        "🧭 Flota Smart Manta": "Digitaliza la operación de embarcaciones para decidir mejor sobre rutas, costos y mantenimiento. Ideal para armadoras de bajura y de altura.",
        "🧊 Planta IA Calidad y Trazabilidad": "Asegura control de calidad y trazabilidad de extremo a extremo para cumplir requisitos comerciales y sanitarios. Ideal para empresas procesadoras de pescado.",
        "📦 Mercado Mayorista Inteligente": "Conecta oferta y demanda en tiempo real para mejorar negociación, reposición y despacho. Ideal para comerciantes mayoristas y compradores institucionales.",
        "🏪 Punto Pesquero Retail": "Simplifica inventario, compras y promociones para mantener frescura y rentabilidad diaria. Ideal para comerciantes minoristas y cadenas de pescaderías.",
        "🛍️ CompraPez Manta": "Acerca pescado trazable y de calidad al consumidor final con experiencia de compra digital. Ideal para comprador individual y familias en Manta.",
        "📡 Centro IA de Demanda y Precios": "Convierte datos del mercado en decisiones comerciales accionables para reducir pérdidas y capturar margen. Ideal para armadoras, procesadoras y mayoristas."
    }

    selected = st.selectbox(
        "Selecciona una solución",
        list(apps.keys())
    )

    st.markdown(
        f"""
        <div class="card">

        ## {selected}

        <p style="margin-top:10px; color:#4b5563; font-size:16px;">
        {app_subtitles[selected]}
        </p>

        </div>
        """,
        unsafe_allow_html=True
    )

    for item in apps[selected]:
        st.success(item)


# ---------------------------
# TAB 3 SOLUCIONES
# ---------------------------

with tabs[2]:

    st.header("Soluciones y enfoque de implementación")

    st.markdown(
        """
        ### Segmentos objetivo

        - Armadoras de bajura
        - Armadoras de altura
        - Empresas procesadoras de pescado
        - Comerciantes mayoristas
        - Comerciantes minoristas
        - Comprador de pescado individual

        ### Enfoque de despliegue recomendado

        - Implementación modular por actor de la cadena
        - Integración progresiva de trazabilidad y datos operativos
        - Capacitación práctica para personal de planta, flota y ventas
        - Iteración por pilotos en Manta antes de escalamiento regional

        ### Objetivo estratégico 2026

        - Preparar base tecnológica y casos piloto para el estudio técnico,
          comercial y regulatorio previo a despliegue masivo.
        """
    )

    st.info(
        "Esta presentación muestra apps y soluciones posibles. Los indicadores y metas numéricas se definirán luego del estudio sectorial."
    )


st.divider()

st.caption(
    "Concepto de soluciones digitales para el ecosistema pesquero de Manta, Ecuador (junio 2026)."
)
