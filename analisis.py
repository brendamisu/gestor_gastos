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


def medio_pago_mayor_monto(df: pd.DataFrame) -> str | None:
    """
    Identifica el medio de pago con mayor monto acumulado.
    Si el DataFrame está vacío, devuelve None.
    """

    if df.empty:
        medio = None
    else:
        montos_por_medio = df.groupby("medio_pago", sort=False)["monto"].sum()
        medio = montos_por_medio.idxmax()

    return medio


def medio_pago_mas_usado(df: pd.DataFrame) -> str | None:
    """
    Identifica el medio de pago utilizado en más gastos registrados.
    Si el DataFrame está vacío, devuelve None.
    """

    if df.empty:
        medio = None
    else:
        cantidad_por_medio = df.groupby("medio_pago", sort=False).size()
        medio = cantidad_por_medio.idxmax()

    return medio


def porcentaje_gastos_fijos(df: pd.DataFrame) -> float | None:
    """
    Calcula qué porcentaje del monto total corresponde a gastos fijos.
    Si el DataFrame está vacío, devuelve None.
    """

    if df.empty:
        porcentaje = None
    else:
        monto_total = df["monto"].sum()
        monto_fijo = df.loc[df["tipo"] == "fijo", "monto"].sum()

        porcentaje = (monto_fijo / monto_total) * 100

    return porcentaje


def porcentaje_gastos_variables(df: pd.DataFrame) -> float | None:
    """
    Calcula qué porcentaje del monto total corresponde a gastos variables.
    Si el DataFrame está vacío, devuelve None.
    """

    if df.empty:
        porcentaje = None
    else:
        monto_total = df["monto"].sum()
        monto_variable = df.loc[df["tipo"] == "variable", "monto"].sum()

        porcentaje = (monto_variable / monto_total) * 100

    return porcentaje
