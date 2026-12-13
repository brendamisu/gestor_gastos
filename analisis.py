"""Funciones para calcular indicadores."""


import pandas as pd


def monto_total(df: pd.DataFrame) -> float:
    """
    Calcula el monto total de todos los gastos registrados.  
    Si el DataFrame está vacío, devuelve 0.

    Parámetros:
        df (pd.DataFrame): DataFrame con los gastos registrados.

    Retorna:
        float: Monto total.
    """

    if df.empty:
        total = 0
    else:
        total = df["monto"].sum()

    return total


def cantidad_gastos(df: pd.DataFrame) -> int:
    """
    Cuenta la cantidad de gastos registrados.  
    Si el DataFrame está vacío, devuelve 0.

    Parámetros:
        df (pd.DataFrame): DataFrame con los gastos registrados.

    Retorna:
        int: Cantidad total de gastos.
    """

    if df.empty:
        cantidad = 0
    else:
        cantidad = len(df)

    return cantidad


def monto_promedio(df: pd.DataFrame) -> float:
    """
    Calcula el monto promedio por gasto registrado.  
    Si el DataFrame está vacío, devuelve 0.

    Parámetros:
        df (pd.DataFrame): DataFrame con los gastos registrados.

    Retorna:
        float: Monto promedio por gasto.
    """

    if df.empty:
        promedio = 0
    else:
        promedio = df["monto"].mean()

    return promedio


def promedio_gastos_por_categoria(df: pd.DataFrame) -> float:
    """
    Calcula la cantidad promedio de gastos por categoría.  
    Si el DataFrame está vacío, devuelve 0.

    Parámetros:
        df (pd.DataFrame): DataFrame con los gastos registrados.

    Retorna:
        float: Cantidad promedio de gastos por categoría.
    """

    if df.empty:
        promedio = 0
    else:
        cantidad_categorias = df["categoria"].nunique()
        promedio = len(df) / cantidad_categorias

    return promedio


def medio_pago_mayor_monto(df: pd.DataFrame) -> str:
    """
    Identifica el medio de pago con mayor monto acumulado.  
    Si el DataFrame está vacío, devuelve el mensaje "Sin datos".

    Parámetros:
        df (pd.DataFrame): DataFrame con los gastos registrados.

    Retorna:
        str: Medio de pago con mayor monto acumulado.
    """

    if df.empty:
        resultado = "Sin datos"
    else:
        montos_por_medio = df.groupby("medio_pago", sort=False)["monto"].sum()
        resultado = montos_por_medio.idxmax()

    return resultado


def medio_pago_mas_usado(df: pd.DataFrame) -> str:
    """
    Identifica el medio de pago más utilizado en los gastos registrados.  
    Si el DataFrame está vacío, devuelve el mensaje "Sin datos".

    Parámetros:
        df (pd.DataFrame): DataFrame con los gastos registrados.

    Retorna:
        str: Medio de pago más utilizado.
    """

    if df.empty:
        resultado = "Sin datos"
    else:
        cantidad_por_medio = df.groupby("medio_pago", sort=False).size()
        resultado = cantidad_por_medio.idxmax()

    return resultado


def porcentaje_gastos_fijos(df: pd.DataFrame) -> str:
    """
    Calcula el porcentaje del monto total que le corresponde a los gastos fijos.  
    Si el DataFrame está vacío, devuelve el mensaje "Sin datos".

    Parámetros:
        df (pd.DataFrame): DataFrame con los gastos registrados.

    Retorna:
        str: Porcentaje de gastos fijos.
    """

    if df.empty or monto_total(df) == 0:
        resultado = "Sin datos"
    else:
        monto_fijo = df.loc[df["tipo"] == "Fijo", "monto"].sum()
        porcentaje = (monto_fijo / monto_total(df)) * 100
        resultado = f"{porcentaje:.1f}%"

    return resultado


def porcentaje_gastos_variables(df: pd.DataFrame) -> str:
    """
    Calcula el porcentaje del monto total que le corresponde a los gastos variables.  
    Si el DataFrame está vacío, devuelve el mensaje "Sin datos".

    Parámetros:
        df (pd.DataFrame): DataFrame con los gastos registrados.

    Retorna:
        str: Porcentaje de gastos variables.
    """

    if df.empty or monto_total(df) == 0:
        resultado = "Sin datos"
    else:
        monto_variable = df.loc[df["tipo"] == "Variable", "monto"].sum()
        porcentaje = (monto_variable / monto_total(df)) * 100
        resultado = f"{porcentaje:.1f}%"

    return resultado
