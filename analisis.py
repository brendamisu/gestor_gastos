import pandas as pd


def monto_total(df: pd.DataFrame) -> float:
    """
    Calcula el monto total de todos los gastos registrados.
    Si el DataFrame está vacío, devuelve 0.
    """

    if df.empty:
        total = 0
    else:
        total = df["monto"].sum()

    return total


def cantidad_gastos(df: pd.DataFrame) -> int:
    """
    Cuenta la cantidad total de gastos registrados.
    Si el DataFrame está vacío, devuelve 0.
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
    Si el DataFrame está vacío, devuelve un mensaje.
    """

    if df.empty:
        resultado = "Sin datos"
    else:
        montos_por_medio = df.groupby("medio_pago", sort=False)["monto"].sum()
        resultado = montos_por_medio.idxmax()

    return resultado


def medio_pago_mas_usado(df: pd.DataFrame) -> str:
    """
    Identifica el medio de pago utilizado en más gastos registrados.
    Si el DataFrame está vacío, devuelve un mensaje.
    """

    if df.empty:
        resultado = "Sin datos"
    else:
        cantidad_por_medio = df.groupby("medio_pago", sort=False).size()
        resultado = cantidad_por_medio.idxmax()

    return resultado


def porcentaje_gastos_fijos(df: pd.DataFrame) -> str:
    """
    Calcula qué porcentaje del monto total corresponde a gastos fijos.
    Si el DataFrame está vacío, devuelve un mensaje.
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
    Calcula qué porcentaje del monto total corresponde a gastos variables.
    Si el DataFrame está vacío, devuelve un mensaje.
    """

    if df.empty or monto_total(df) == 0:
        resultado = "Sin datos"
    else:
        monto_variable = df.loc[df["tipo"] == "Variable", "monto"].sum()
        porcentaje = (monto_variable / monto_total(df)) * 100
        resultado = f"{porcentaje:.1f}%"

    return resultado
