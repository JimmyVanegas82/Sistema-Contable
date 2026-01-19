import streamlit as st
from supabase import create_client

# Conexión a tu base de datos
URL = "https://flohbjfkdtdnzktmelys.supabase.co"
KEY = "b8a5fd23-9fb8-404f-b5af-74b7f3d4099d"
supabase = create_client(URL, KEY)

st.set_page_config(page_title="Contabilidad Nicaragua", layout="wide")
st.title("🇳🇮 Sistema Contable Robustec")

menu = st.sidebar.selectbox("Módulo", ["Nómina", "Catálogo de Cuentas"])

if menu == "Nómina":
    st.header("Cálculo de Nómina Mensual")
    salario = st.number_input("Salario Bruto (C$)", value=15000.0)
    inss = salario * 0.07
    st.metric("INSS Laboral (7%)", f"C$ {inss:,.2f}")
    st.success(f"Neto estimado: C$ {salario - inss:,.2f}")

elif menu == "Catálogo de Cuentas":
    st.header("Cuentas desde Supabase")
    try:
        res = supabase.table("CatalogoCuentas").select("*").execute()
        st.table(res.data)
    except Exception as e:
        st.error(f"Error al conectar: {e}")
