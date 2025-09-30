import random
import streamlit as st

st.set_page_config(page_title="Ecuaciones de 1er grado", page_icon="🧮", layout="centered")

# ------------ Utilidades ------------
def crear_ejercicio():
    # Generamos x entero y una ecuación ax + b = c con solución entera
    a = random.choice([i for i in range(-9, 10) if i not in (0, 0, 1, -1)])  # evita 0 y ±1 para que no sea trivial
    x_sol = random.randint(-20, 20)
    b = random.randint(-30, 30)
    c = a * x_sol + b
    st.session_state["ejercicio"] = {"a": a, "b": b, "c": c, "x_sol": x_sol}
    st.session_state["resultado"] = None

def mostrar_ecuacion(e):
    # Render bonito con LaTeX
    a, b, c = e["a"], e["b"], e["c"]
    # Construimos representación con signos correctos
    ax = rf"{a}x"
    b_str = rf"{'+' if b >= 0 else ''}{b}"
    st.latex(rf"{ax} {b_str} = {c}")

# ------------ Estado inicial ------------
if "ejercicio" not in st.session_state:
    crear_ejercicio()

st.title("🧮 Ecuaciones de primer grado")
st.caption("Resuelve y escribe el valor de **x**. Tu respuesta debe ser un **entero**.")

# Mostrar la ecuación actual
mostrar_ecuacion(st.session_state["ejercicio"])

# Campo de respuesta (solo enteros)
respuesta = st.number_input(
    "Tu respuesta para x (solo enteros):",
    step=1,
    format="%d",
    value=0,
)

col1, col2 = st.columns(2)
with col1:
    verificar = st.button("Verificar", type="primary")
with col2:
    nuevo = st.button("Nuevo ejercicio 🔄")

if nuevo:
    crear_ejercicio()
    st.rerun()

if verificar:
    x_sol = st.session_state["ejercicio"]["x_sol"]
    if int(respuesta) == x_sol:
        st.success("✅ ¡Correcto! Bien hecho.")
        st.balloons()  # animación de globitos
    else:
        st.error("❌ No es correcto. ¡Inténtalo de nuevo!")
        # Pista opcional:
        a = st.session_state["ejercicio"]["a"]
        b = st.session_state["ejercicio"]["b"]
        c = st.session_state["ejercicio"]["c"]
        st.info(rf"Pista: la solución es $x = \frac{{{c} - ({b})}}{{{a}}}$")
