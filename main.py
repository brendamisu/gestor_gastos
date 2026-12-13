"""Interfaz del gestor de gastos."""


import streamlit as st

from configuracion import CATEGORIAS, MEDIOS_DE_PAGO, TIPOS_DE_GASTO

from gastos import (
    cargar_gastos,
    registrar_gasto,
    modificar_gasto,
    eliminar_gasto
)

from analisis import (
    monto_total,
    cantidad_gastos,
    monto_promedio,
    promedio_gastos_por_categoria,
    medio_pago_mayor_monto,
    medio_pago_mas_usado,
    porcentaje_gastos_fijos,
    porcentaje_gastos_variables
)

from graficos import (
    graficar_montos_por_categoria,
    graficar_cantidad_por_categoria
)


st.set_page_config(
    page_title="Gestor de gastos",
    page_icon="💰",
    layout="wide",
)

# Cargo los gastos guardados en el archivo CSV.
df = cargar_gastos()

st.sidebar.title("¡Bienvenido!")
st.sidebar.write("¿Qué le gustaría hacer?")


# Establezco una sección inicial hasta que el usuario elija una.
if "seccion" not in st.session_state:
    st.session_state.seccion = None

if st.sidebar.button("Registrar un gasto", use_container_width=True):
    st.session_state.seccion = "registro"

if st.sidebar.button("Gestionar mis gastos", use_container_width=True):
    st.session_state.seccion = "gestion"

if st.sidebar.button("Analizar mis gastos", use_container_width=True):
    st.session_state.seccion = "analisis"

# Guardo la sección elegida por el usuario para mostrar su contenido.
seccion = st.session_state.seccion


if seccion == "registro":

    st.subheader("Registrar un gasto")
    st.markdown("**Complete los campos para registrar un nuevo gasto.**")
    st.write("")

    with st.form("formulario_registro"):

        categoria = st.selectbox("Categoría", CATEGORIAS)
        descripcion = st.text_input("Descripción", max_chars=100)
        monto = st.number_input("Monto", min_value=0, step=1000)
        medio_pago = st.selectbox("Medio de pago", MEDIOS_DE_PAGO)
        tipo = st.selectbox("Tipo de gasto", TIPOS_DE_GASTO)

        # Envío todos los campos del formulario para procesar el registro.
        enviar = st.form_submit_button("Registrar gasto")

    if enviar:

        # Evito que se registre una descripción vacía o compuesta sólo por espacios.
        if not descripcion.strip():
            st.error("La descripción es un campo obligatorio")
        else:
            df = registrar_gasto(
                df,
                categoria,
                descripcion,
                monto,
                medio_pago,
                tipo
            )
            st.success("¡Gasto registrado correctamente!")


if seccion == "gestion":

    st.subheader("Gestionar mis gastos")
    st.markdown("**Puede consultar, modificar o eliminar sus gastos registrados.**")
    st.write("")

    if df.empty:
        st.info("Todavía no hay gastos registrados")
    else:
        with st.expander("Modificar gasto"):

            id_modificar = st.number_input(
                "ID del gasto",
                min_value=1,
                step=1,
                key="id_modificar",
            )

            # Relaciono los nombres visibles con los nombres originales de las columnas.
            campos = {
                "Categoría": "categoria",
                "Descripción": "descripcion",
                "Monto": "monto",
                "Medio de pago": "medio_pago",
                "Tipo de gasto": "tipo"
            }

            campo_seleccionado = st.selectbox("Campo que desea modificar", campos.keys())
            columna = campos[campo_seleccionado]

            if columna == "categoria":
                nuevo_valor = st.selectbox("Nueva categoría", CATEGORIAS)
            elif columna == "descripcion":
                nuevo_valor = st.text_input("Nueva descripción", max_chars=100)
            elif columna == "monto":
                nuevo_valor = st.number_input("Nuevo monto", min_value=0, step=1000)
            elif columna == "medio_pago":
                nuevo_valor = st.selectbox("Nuevo medio de pago", MEDIOS_DE_PAGO)
            else:
                nuevo_valor = st.selectbox("Nuevo tipo de gasto", TIPOS_DE_GASTO)

            if st.button("Modificar gasto"):

                if id_modificar not in df.index:
                    st.error("No existe un gasto registrado con ese ID")
                
                elif columna == "descripcion" and not nuevo_valor.strip():
                    st.error("La descripción es un campo obligatorio")
                
                else:
                    # Normalizo la nueva descripción antes de compararla con el valor actual.
                    if columna == "descripcion":
                        nuevo_valor = nuevo_valor.strip().capitalize()

                    valor_actual = df.loc[id_modificar, columna]

                    if nuevo_valor == valor_actual:
                        st.info("El gasto ya tiene ese valor")
                    else:
                        df = modificar_gasto(
                            df,
                            id_modificar,
                            columna,
                            nuevo_valor
                        )
                        st.success("¡Gasto modificado correctamente!")

        with st.expander("Eliminar gasto"):

            id_eliminar = st.number_input(
                "ID del gasto",
                min_value=1,
                step=1,
                key="id_eliminar",
            )
            
            if st.button("Eliminar gasto"):

                if id_eliminar in df.index:
                    df = eliminar_gasto(df, id_eliminar)
                    st.success("¡Gasto eliminado correctamente!")
                else:
                    st.error("No existe un gasto registrado con ese ID")

        st.write("")
        st.markdown("**Filtros**")

        # Obtengo sólo las opciones que tienen gastos registrados.
        categorias_disponibles = [
            categoria for categoria in CATEGORIAS
            if categoria in df["categoria"].values
        ]
        medios_disponibles = [
            medio for medio in MEDIOS_DE_PAGO
            if medio in df["medio_pago"].values
        ]
        tipos_disponibles = [
            tipo for tipo in TIPOS_DE_GASTO
            if tipo in df["tipo"].values
        ]

        columna_categoria, columna_medio, columna_tipo = st.columns(3)

        with columna_categoria:
            categoria_seleccionada = st.selectbox("Categoría", ["Todas"] + categorias_disponibles)

        with columna_medio:
            medio_seleccionado = st.selectbox("Medio de pago", ["Todos"] + medios_disponibles)

        with columna_tipo:
            tipo_seleccionado = st.selectbox("Tipo de gasto", ["Todos"] + tipos_disponibles)

        df_filtrado = df.copy()

        # Aplico los filtros elegidos por el usuario sobre la copia del DataFrame.
        if categoria_seleccionada != "Todas":
            df_filtrado = df_filtrado[df_filtrado["categoria"] == categoria_seleccionada]
        
        if medio_seleccionado != "Todos":
            df_filtrado = df_filtrado[df_filtrado["medio_pago"] == medio_seleccionado]
        
        if tipo_seleccionado != "Todos":
            df_filtrado = df_filtrado[df_filtrado["tipo"] == tipo_seleccionado]

        st.write("")
        st.markdown("**Gastos registrados**")

        if df_filtrado.empty:
            st.info("No se encontraron gastos con los filtros seleccionados")
        else:
            # Renombro las columnas del DataFrame filtrado para mejorar la visualización de los datos.
            df_visualizacion = df_filtrado.rename(columns={
                "categoria": "Categoría",
                "descripcion": "Descripción",
                "monto": "Monto",
                "medio_pago": "Medio de pago",
                "tipo": "Tipo de gasto"
            })
            df_visualizacion.index.name = "ID"

            st.dataframe(df_visualizacion, use_container_width=True)


if seccion == "analisis":

    st.subheader("Analizar mis gastos")
    st.markdown("**Consulte un resumen de sus gastos mediante indicadores y gráficos.**")

    st.write("")
    st.markdown("**Indicadores principales**")

    columna1, columna2, columna3, columna4 = st.columns(4)

    with columna1:
        st.caption("Monto total")
        st.write(f"**$ {monto_total(df):,.0f}**".replace(",", "."))

    with columna2:
        st.caption("Monto promedio")
        st.write(f"**$ {monto_promedio(df):,.0f}**".replace(",", "."))

    with columna3:
        st.caption("Cantidad de gastos")
        st.write(f"**{cantidad_gastos(df)}**")

    with columna4:
        st.caption("Promedio gastos por categoría")
        st.write(f"**{promedio_gastos_por_categoria(df):.1f}**")

    st.write("")
    st.markdown("**Distribución de gastos**")

    columna1, columna2 = st.columns(2)

    with columna1:
        st.pyplot(graficar_montos_por_categoria(df), use_container_width=True)

    with columna2:
        st.pyplot(graficar_cantidad_por_categoria(df), use_container_width=True)

    st.write("")
    st.markdown("**Otros indicadores**")

    columna1, columna2, columna3, columna4 = st.columns(4)

    with columna1:
        st.caption("Medio de pago con mayor monto")
        st.write(f"**{medio_pago_mayor_monto(df)}**")

    with columna2:
        st.caption("Medio de pago más utilizado")
        st.write(f"**{medio_pago_mas_usado(df)}**")

    with columna3:
        st.caption("Porcentaje de gastos fijos")
        st.write(f"**{porcentaje_gastos_fijos(df)}**")

    with columna4:
        st.caption("Porcentaje de gastos variables")
        st.write(f"**{porcentaje_gastos_variables(df)}**")
