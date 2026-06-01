import streamlit as st
import time

# --------------------------------------------------
# CONFIGURACIÓN
# --------------------------------------------------

st.set_page_config(
    page_title="Streamlit II Demo",
    page_icon="🚀",
    layout="centered"
)

st.title("🚀 Streamlit II Demo")
st.subheader("Callbacks, Session State y Deploy")

st.write(
    """
    Esta aplicación demuestra los conceptos principales de Streamlit:
    - Reejecución del script
    - Session State
    - Callbacks
    """
)

st.divider()

# --------------------------------------------------
# PARTE 1 - PROBLEMA SIN SESSION STATE
# --------------------------------------------------

st.header("1️⃣ El problema: variables normales")

st.write(
    """
    Este contador utiliza una variable normal de Python.
    Cada vez que Streamlit ejecuta el script, vuelve a empezar desde 0.
    """
)

contador = 0

if st.button("➕ Sumar (sin estado)"):
    contador += 1

st.write("Resultado:", contador)

st.info(
    "Pulsa varias veces el botón. Verás que nunca pasa de 1."
)

st.divider()

# --------------------------------------------------
# PARTE 2 - SESSION STATE
# --------------------------------------------------

st.header("2️⃣ Solución: Session State")

st.write(
    """
    Session State permite guardar información entre interacciones.
    """
)

if "contador_estado" not in st.session_state:
    st.session_state.contador_estado = 0

if st.button("➕ Sumar (con Session State)"):
    st.session_state.contador_estado += 1

st.write(
    "Resultado:",
    st.session_state.contador_estado
)

st.success(
    "Ahora el contador conserva su valor aunque el script se vuelva a ejecutar."
)

st.divider()

# --------------------------------------------------
# PARTE 3 - CALLBACK
# --------------------------------------------------

st.header("3️⃣ Callback")

st.write(
    """
    En este ejemplo el cálculo solo se ejecuta cuando pulsamos el botón.
    """
)

if "total" not in st.session_state:
    st.session_state.total = 0

def calcular_total():

    with st.spinner("Calculando..."):
        time.sleep(2)

    st.session_state.total = (
        st.session_state.precio *
        st.session_state.cantidad
    )

st.number_input(
    "Precio (€)",
    min_value=0,
    value=0,
    key="precio"
)

st.number_input(
    "Cantidad",
    min_value=0,
    value=0,
    key="cantidad"
)

st.button(
    "🧮 Calcular total",
    on_click=calcular_total
)

st.write(
    f"Total: {st.session_state.total} €"
)

st.info(
    "Cambiar los valores no calcula automáticamente. "
    "El cálculo solo se ejecuta al pulsar el botón."
)

st.divider()

# --------------------------------------------------
# PARTE 4 - RESUMEN
# --------------------------------------------------

st.header("4️⃣ Flujo de funcionamiento")

st.code(
"""
Usuario interactúa
        ↓
Streamlit reejecuta el script
        ↓
Callback (opcional)
        ↓
Actualiza Session State
        ↓
Se actualiza la interfaz
"""
)

st.success(
    "🎉 Esta aplicación integra los conceptos principales de Streamlit II."
)