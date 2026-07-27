"""
ROE DuPont Interactivo — Funcionalidad 1
Cálculo de ratios financieros básicos a partir de variables contables.
"""

import streamlit as st


# ---------------------------------------------------------------------------
# Configuración de la página
# ---------------------------------------------------------------------------
st.set_page_config(
    page_title="ROE DuPont — Ratios básicos",
    page_icon="📊",
    layout="wide",
)

st.title("ROE DuPont Interactivo")
st.subheader("Funcionalidad 1: Cálculo de ratios financieros básicos")

with st.expander("Qué es el modelo Dupont"):
    st.markdown(
        """
        El **modelo DuPont** descompone el **ROE** (*Return on Equity*,
        rentabilidad sobre el patrimonio) en tres factores operativos y
        financieros:

        1. **Margen Neto** = Utilidad Neta ÷ Ventas  
           Mide la rentabilidad de cada unidad vendida.
        2. **Rotación de Activos** = Ventas ÷ Activos Promedio  
           Indica qué tan eficientemente se usan los activos para generar ventas.
        3. **Apalancamiento Financiero** = Activos Promedio ÷ Patrimonio Promedio  
           Refleja el uso de deuda respecto al capital de los accionistas.

        La identidad central es:

        **ROE = Margen Neto × Rotación de Activos × Apalancamiento Financiero**

        También puede verificarse de forma directa:

        **ROE = Utilidad Neta ÷ Patrimonio Promedio**

        Usa los *sliders* del panel izquierdo para modificar las variables
        contables y observar cómo cambia cada componente y el ROE resultante.
        """
    )


# ---------------------------------------------------------------------------
# Funciones de cálculo del modelo DuPont
# ---------------------------------------------------------------------------
def calcular_margen_neto(utilidad_neta: float, ventas: float) -> float:
    """Margen Neto = Utilidad Neta / Ventas."""
    if ventas == 0:
        return 0.0
    return utilidad_neta / ventas


def calcular_rotacion_activos(ventas: float, activos_promedio: float) -> float:
    """Rotación de Activos = Ventas / Activos Promedio."""
    if activos_promedio == 0:
        return 0.0
    return ventas / activos_promedio


def calcular_apalancamiento(activos_promedio: float, patrimonio_promedio: float) -> float:
    """Apalancamiento Financiero = Activos Promedio / Patrimonio Promedio."""
    if patrimonio_promedio == 0:
        return 0.0
    return activos_promedio / patrimonio_promedio


def calcular_roe(margen: float, rotacion: float, apalancamiento: float) -> float:
    """ROE = Margen Neto × Rotación de Activos × Apalancamiento Financiero."""
    return margen * rotacion * apalancamiento


def slider_con_miles(
    etiqueta: str,
    clave: str,
    minimo: int,
    maximo: int,
    valor: int,
    paso: int,
    ayuda: str,
) -> int:
    """
    Slider con valor formateado con separador de miles.

    Streamlit no aplica comas en el formato nativo del thumb ($%d),
    por eso el valor legible se muestra en la etiqueta y en un caption.
    """
    actual = st.session_state.get(clave, valor)
    return st.sidebar.slider(
        f"{etiqueta}  ·  ${actual:,.0f}",
        min_value=minimo,
        max_value=maximo,
        value=valor,
        step=paso,
        key=clave,
        help=ayuda,
        format="$%d",
    )


# ---------------------------------------------------------------------------
# Entrada de variables (sliders)
# ---------------------------------------------------------------------------
st.sidebar.header("Variables contables")

utilidad_neta = slider_con_miles(
    etiqueta="Utilidad Neta",
    clave="utilidad_neta",
    minimo=0,
    maximo=500_000,
    valor=80_000,
    paso=1_000,
    ayuda="Ganancia neta del período (después de impuestos).",
)

ventas = slider_con_miles(
    etiqueta="Ventas",
    clave="ventas",
    minimo=0,
    maximo=2_000_000,
    valor=800_000,
    paso=5_000,
    ayuda="Ingresos por ventas del período.",
)

activos_promedio = slider_con_miles(
    etiqueta="Activos Promedio",
    clave="activos_promedio",
    minimo=0,
    maximo=2_000_000,
    valor=1_000_000,
    paso=5_000,
    ayuda="Promedio de activos totales del período.",
)

patrimonio_promedio = slider_con_miles(
    etiqueta="Patrimonio Promedio",
    clave="patrimonio_promedio",
    minimo=0,
    maximo=1_500_000,
    valor=400_000,
    paso=5_000,
    ayuda="Promedio del patrimonio de los accionistas.",
)

# Aviso pedagógico si la utilidad supera a las ventas
if ventas > 0 and utilidad_neta > ventas:
    st.sidebar.warning(
        "La Utilidad Neta supera a las Ventas. "
        "Revisa si los valores reflejan un escenario realista."
    )


# ---------------------------------------------------------------------------
# Cálculos
# ---------------------------------------------------------------------------
margen_neto = calcular_margen_neto(utilidad_neta, ventas)
rotacion = calcular_rotacion_activos(ventas, activos_promedio)
apalancamiento = calcular_apalancamiento(activos_promedio, patrimonio_promedio)
roe = calcular_roe(margen_neto, rotacion, apalancamiento)

# Verificación alternativa: ROE = Utilidad Neta / Patrimonio Promedio
roe_directo = (
    utilidad_neta / patrimonio_promedio if patrimonio_promedio != 0 else 0.0
)


# ---------------------------------------------------------------------------
# Resultados: métricas principales
# ---------------------------------------------------------------------------
st.markdown("### Componentes del modelo DuPont")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        label="Margen Neto",
        value=f"{margen_neto:.2%}",
        help="Utilidad Neta ÷ Ventas",
    )
    st.caption(f"= {utilidad_neta:,.0f} / {ventas:,.0f}")

with col2:
    st.metric(
        label="Rotación de Activos",
        value=f"{rotacion:.2f}×",
        help="Ventas ÷ Activos Promedio",
    )
    st.caption(f"= {ventas:,.0f} / {activos_promedio:,.0f}")

with col3:
    st.metric(
        label="Apalancamiento Financiero",
        value=f"{apalancamiento:.2f}×",
        help="Activos Promedio ÷ Patrimonio Promedio",
    )
    st.caption(f"= {activos_promedio:,.0f} / {patrimonio_promedio:,.0f}")

st.divider()

st.markdown("### Return on Equity (ROE)")

col_roe, col_check = st.columns(2)

with col_roe:
    st.metric(
        label="ROE (DuPont)",
        value=f"{roe:.2%}",
        help="Margen Neto × Rotación × Apalancamiento",
    )
    st.caption(
        f"= {margen_neto:.4f} × {rotacion:.4f} × {apalancamiento:.4f}"
    )

with col_check:
    st.metric(
        label="ROE (verificación directa)",
        value=f"{roe_directo:.2%}",
        help="Utilidad Neta ÷ Patrimonio Promedio (debe coincidir con DuPont)",
    )
    st.caption(f"= {utilidad_neta:,.0f} / {patrimonio_promedio:,.0f}")
