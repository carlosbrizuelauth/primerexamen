import streamlit as st
import pandas as pd
from datetime import date

st.title("Examen I parcial tienda de electrodomesticos")

st.header("Catalogo de productos")

productos = [
    {"nombre": "Refrigerador", "precio": 15000, "categoria": "Linea Blanca"},
    {"nombre": "Lavadora", "precio": 12000, "categoria": "Linea Blanca"},
    {"nombre": "Microondas", "precio": 3500, "categoria": "Cocina"},
    {"nombre": "Licuadora", "precio": 1500, "categoria": "Cocina"},
    {"nombre": "Aire acondicionado", "precio": 18000, "categoria": "Climatizacion"},
    {"nombre": "Plancha", "precio": 800, "categoria": "Hogar"},
    {"nombre": "Televisor", "precio": 10000, "categoria": "Entretenimiento"},
    {"nombre": "Cafetera", "precio": 2000, "categoria": "Cocina"}
]

df_productos = pd.DataFrame(productos)

st.subheader("Lista de productos disponibles")
st.dataframe(df_productos)

st.subheader("Filtro por precio")

precio_max = st.slider("Mostrar productos con precio menor o igual a:", 0, 20000, 20000)

df_filtrado = df_productos[df_productos["precio"] <= precio_max]

st.dataframe(df_filtrado)

st.header("Seleccion de compra")

nombres_productos = df_productos["nombre"].tolist()

producto_seleccionado = st.selectbox("Seleccione un producto:", nombres_productos)

datos_producto = df_productos[df_productos["nombre"] == producto_seleccionado].iloc[0]

precio_unitario = datos_producto["precio"]

cantidad = st.number_input("Cantidad:", min_value=1, value=1)

subtotal = precio_unitario * cantidad

st.write("Precio unitario: Lps.", precio_unitario)
st.write("Subtotal del producto: Lps.", subtotal)

st.header("Datos del cliente")

nombre_cliente = st.text_input("Nombre del cliente:")
identidad = st.text_input("RTN o Identidad:")
fecha = st.date_input("Fecha:", date.today())

st.header("Resumen de facturacion")

if st.button("Generar factura"):

    if nombre_cliente == "" or identidad == "":
        st.error("Debe ingresar los datos del cliente")
    else:
        impuesto = subtotal * 0.15
        total = subtotal + impuesto

        resumen = {
            "Producto": producto_seleccionado,
            "Cantidad": cantidad,
            "Precio unitario": precio_unitario,
            "Subtotal": subtotal
        }

        df_resumen = pd.DataFrame([resumen])

        st.subheader("Detalle de compra")
        st.table(df_resumen)

        st.subheader("Datos del cliente")
        st.write("Cliente:", nombre_cliente)
        st.write("Identidad o RTN:", identidad)
        st.write("Fecha:", fecha)

        st.subheader("Totales")

        st.write("Subtotal general: Lps.", subtotal)
        st.write("ISV 15%: Lps.", impuesto)
        st.write("Total a pagar: Lps.", total)