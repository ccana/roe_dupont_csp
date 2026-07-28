"""
ROE DuPont Interactivo — Funcionalidades 1 y 2
Cálculo de ratios financieros y visualización 3D del prisma ROE.
"""

import streamlit as st
import plotly.graph_objects as go


# ---------------------------------------------------------------------------
# Configuración de la página
# ---------------------------------------------------------------------------
st.set_page_config(
    page_title="ROE DuPont Interactivo",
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
    por eso el valor legible se muestra en la etiqueta.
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


def crear_prisma_roe(
    margen: float,
    rotacion: float,
    apalancamiento: float,
    roe: float,
) -> go.Figure:
    """
    Construye un prisma rectangular 3D cuyas aristas son los tres factores DuPont.

    - Eje X → Margen Neto
    - Eje Y → Rotación de Activos
    - Eje Z → Apalancamiento Financiero
    - Volumen del prisma ≈ ROE (producto de los tres ejes)
    """
    # Evita un prisma degenerado cuando algún factor es cero
    dx = max(margen, 1e-6)
    dy = max(rotacion, 1e-6)
    dz = max(apalancamiento, 1e-6)

    # Ocho vértices del prisma anclado en el origen
    x_v = [0, dx, dx, 0, 0, dx, dx, 0]
    y_v = [0, 0, dy, dy, 0, 0, dy, dy]
    z_v = [0, 0, 0, 0, dz, dz, dz, dz]

    # Caras triangulares (Mesh3d) que forman el sólido
    i_faces = [0, 0, 4, 4, 0, 0, 1, 1, 2, 2, 3, 3]
    j_faces = [1, 2, 5, 6, 1, 5, 2, 6, 3, 7, 0, 4]
    k_faces = [2, 3, 6, 7, 5, 4, 6, 5, 7, 6, 4, 7]

    # Aristas del prisma (wireframe) para reforzar la lectura geométrica
    aristas = [
        (0, 1), (1, 2), (2, 3), (3, 0),  # base inferior
        (4, 5), (5, 6), (6, 7), (7, 4),  # base superior
        (0, 4), (1, 5), (2, 6), (3, 7),  # verticales
    ]
    x_edge, y_edge, z_edge = [], [], []
    for a, b in aristas:
        x_edge += [x_v[a], x_v[b], None]
        y_edge += [y_v[a], y_v[b], None]
        z_edge += [z_v[a], z_v[b], None]

    # Rangos fijos de ejes: permiten comparar tamaños al mover los sliders
    x_max = max(0.50, dx * 1.25)
    y_max = max(2.50, dy * 1.25)
    z_max = max(5.00, dz * 1.25)

    fig = go.Figure()

    fig.add_trace(
        go.Mesh3d(
            x=x_v,
            y=y_v,
            z=z_v,
            i=i_faces,
            j=j_faces,
            k=k_faces,
            opacity=0.55,
            color="#2E86AB",
            flatshading=True,
            name="Prisma ROE",
            hovertemplate=(
                "Margen (X): %{x:.4f}<br>"
                "Rotación (Y): %{y:.4f}<br>"
                "Apalancamiento (Z): %{z:.4f}"
                "<extra></extra>"
            ),
        )
    )

    fig.add_trace(
        go.Scatter3d(
            x=x_edge,
            y=y_edge,
            z=z_edge,
            mode="lines",
            line=dict(color="#1B4F72", width=5),
            name="Aristas",
            hoverinfo="skip",
            showlegend=False,
        )
    )

    # Punto en la esquina opuesta al origen: resume los tres factores
    fig.add_trace(
        go.Scatter3d(
            x=[dx],
            y=[dy],
            z=[dz],
            mode="markers+text",
            marker=dict(size=6, color="#E74C3C"),
            text=[f"ROE = {roe:.2%}"],
            textposition="top center",
            name="Vértice ROE",
            hovertemplate=(
                f"Margen: {margen:.2%}<br>"
                f"Rotación: {rotacion:.2f}×<br>"
                f"Apalancamiento: {apalancamiento:.2f}×<br>"
                f"<b>ROE: {roe:.2%}</b>"
                "<extra></extra>"
            ),
        )
    )

    fig.update_layout(
        title=dict(
            text=(
                f"Prisma ROE — Volumen ≈ {roe:.2%} "
                f"(margen × rotación × apalancamiento)"
            ),
            x=0.5,
            xanchor="center",
        ),
        scene=dict(
            xaxis=dict(
                title="Margen Neto<br>(Utilidad / Ventas)",
                range=[0, x_max],
                backgroundcolor="rgb(245, 245, 245)",
                gridcolor="white",
            ),
            yaxis=dict(
                title="Rotación de Activos<br>(Ventas / Activos)",
                range=[0, y_max],
                backgroundcolor="rgb(240, 240, 240)",
                gridcolor="white",
            ),
            zaxis=dict(
                title="Apalancamiento<br>(Activos / Patrimonio)",
                range=[0, z_max],
                backgroundcolor="rgb(235, 235, 235)",
                gridcolor="white",
            ),
            aspectmode="cube",
            camera=dict(eye=dict(x=1.6, y=1.6, z=1.2)),
        ),
        margin=dict(l=10, r=10, t=60, b=10),
        height=560,
        showlegend=False,
    )

    return fig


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
# Resultados: métricas principales (Funcionalidad 1)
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


# ---------------------------------------------------------------------------
# Funcionalidad 2: Visualización 3D del Prisma ROE
# ---------------------------------------------------------------------------
st.divider()
st.subheader("Funcionalidad 2: Visualización 3D del Prisma ROE")

with st.expander("Cómo interpretar el prisma"):
    st.markdown(
        """
        Cada arista del prisma representa un factor del modelo DuPont:

        | Eje | Factor | Fórmula |
        |-----|--------|---------|
        | **X** | Margen Neto | Utilidad Neta ÷ Ventas |
        | **Y** | Rotación de Activos | Ventas ÷ Activos Promedio |
        | **Z** | Apalancamiento Financiero | Activos ÷ Patrimonio |

        El **volumen** del prisma es el producto de las tres aristas y
        corresponde al **ROE**. Si alargas una arista (mejoras ese factor),
        el volumen —y por tanto el ROE— crece.

        Gira el gráfico con el mouse para observar la interacción entre
        factores. Al mover los *sliders*, el prisma se actualiza de inmediato.
        """
    )

# Prisma a la izquierda; valores de referencia a la derecha para lectura rápida
col_prisma, col_valores = st.columns([2.2, 1], gap="large")

with col_prisma:
    fig_prisma = crear_prisma_roe(margen_neto, rotacion, apalancamiento, roe)
    st.plotly_chart(fig_prisma, use_container_width=True)
    st.caption(
        "El prisma se redibuja automáticamente cuando cambian Utilidad Neta, "
        "Ventas, Activos Promedio o Patrimonio Promedio."
    )

with col_valores:
    st.markdown("##### Valores del prisma")
    st.metric(
        label="Margen Neto (eje X)",
        value=f"{margen_neto:.2%}",
        help="Utilidad Neta ÷ Ventas",
    )
    st.metric(
        label="Rotación de Activos (eje Y)",
        value=f"{rotacion:.2f}×",
        help="Ventas ÷ Activos Promedio",
    )
    st.metric(
        label="Apalancamiento Financiero (eje Z)",
        value=f"{apalancamiento:.2f}×",
        help="Activos Promedio ÷ Patrimonio Promedio",
    )
    st.divider()
    st.metric(
        label="ROE (volumen)",
        value=f"{roe:.2%}",
        help="Producto de los tres factores DuPont",
    )
    st.caption(
        f"= {margen_neto:.4f} × {rotacion:.4f} × {apalancamiento:.4f}"
    )
