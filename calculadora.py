import streamlit as st
import pandas as pd

def registrar_movimiento(tipo, concepto, monto):
    nueva_fila={
        "Tipo": tipo,
        "Concepto": concepto,
        "Monto": monto
    }

    st.session_state.data = pd.concat(
        [st.session_state.data, pd.DataFrame([nueva_fila])],
        ignore_index=True
    )

if "data" not in st.session_state:
    st.session_state.data = pd.DataFrame(
        columns=["Tipo", "Concepto", "Monto"]
    )

st.title("Calculadora inteligente")

with st.form("calculadora_form"):
    tipo = st.selectbox("Tipo de movimiento", ["Ingreso", "Gasto"])
    concepto = st.text_input("Concepto")
    monto = st.number_input("Monto (Lempiras)", min_value=0.0, step=0.01)

    guardar_btn = st.form_submit_button("Agregar")

if guardar_btn:
    errores = []
    if concepto.strip() == "":
        errores.append("El concepto no puede estar vacío.")
    if monto <= 0:
        errores.append("El monto debe ser mayor que 0.")

    if errores:
        for e in errores:
            st.error(e)
    else:
        registrar_movimiento(tipo, concepto, monto)
        st.success("Movimiento registrado correctamente")

st.subheader("Registro de movimientos")
st.dataframe(st.session_state.data, use_container_width=True)

if not st.session_state.data.empty:
    ingresos = st.session_state.data[
    st.session_state.data["Tipo"] == "Ingreso"]["Monto"].sum()
    gastos = st.session_state.data[
    st.session_state.data["Tipo"] == "Gasto"]["Monto"].sum()
    balance = ingresos - gastos

    st.subheader("Resumen financiero")
    st.write(f" Ingresos: L. {ingresos:,.2f}")
    st.write(f" Gastos: L. {gastos:,.2f}")
    st.write(f" Balance: L. {balance:,.2f}")


    if balance < 0:
        st.error("⚠️ Estás gastando más de lo que ingresas. Deberías reducir gastos.")
    elif balance == 0:
        st.warning("⚠️ Estás justo, no te queda margen de ahorro.")
    else:
        st.success("Tienes un balance positivo. Vas por buen camino.")

if st.button("🧹 Limpiar registros"):
    st.session_state.data = pd.DataFrame(
        columns=["Tipo", "Concepto", "Monto"]
    )
    st.success("Registros eliminados correctamente.")