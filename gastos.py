"""Funciones para cargar, guardar y gestionar los gastos."""


import os
from os import strerror

import pandas as pd


RUTA_CSV = os.path.join(os.path.dirname(__file__), "gastos.csv")


def cargar_gastos() -> pd.DataFrame:
    """
    Carga los gastos desde el archivo CSV y devuelve un DataFrame.  
    Si el archivo no existe, lo crea con los encabezados correspondientes.  
    Si ocurre un error, muestra un mensaje y vuelve a lanzar la excepción.

    Retorna:
        pd.DataFrame: DataFrame con los gastos registrados.
    """

    columnas = ["id", "categoria", "descripcion", "monto", "medio_pago", "tipo"]

    try:
        if not os.path.exists(RUTA_CSV):
            with open(RUTA_CSV, "w", newline="", encoding="utf-8") as archivo:
                archivo.write(",".join(columnas) + "\n")

        df = pd.read_csv(RUTA_CSV, index_col="id")
        return df

    except pd.errors.EmptyDataError:
        print("Error: El archivo CSV está vacío o no contiene encabezados.")
        raise

    except pd.errors.ParserError:
        print("Error: El archivo CSV tiene un formato incorrecto.")
        raise

    except UnicodeDecodeError:
        print("Error: No se pudo interpretar la codificación del archivo CSV.")
        raise

    except IOError as e:
        print(f"Error al acceder al archivo CSV: {strerror(e.errno)}")
        raise

    except Exception as e:
        print(f"Error inesperado al cargar el archivo CSV: {e}")
        raise


def guardar_gastos(df: pd.DataFrame) -> None:
    """
    Guarda los gastos del DataFrame en el archivo CSV.  
    Si ocurre un error, muestra un mensaje y vuelve a lanzar la excepción.

    Parámetros:
        df (pd.DataFrame): DataFrame con los gastos registrados.

    Retorna:
        None
    """

    try:
        df.to_csv(RUTA_CSV, index=True, encoding="utf-8")

    except IOError as e:
        print(f"Error al guardar el archivo CSV: {strerror(e.errno)}")
        raise


def registrar_gasto(
    df: pd.DataFrame,
    categoria: str,
    descripcion: str,
    monto: float,
    medio_pago: str,
    tipo: str
) -> pd.DataFrame:
    """
    Registra un nuevo gasto y guarda los cambios en el archivo CSV.

    Parámetros:
        df (pd.DataFrame): DataFrame con los gastos registrados.
        categoria (str): Categoría del nuevo gasto.
        descripcion (str): Descripción del nuevo gasto.
        monto (float): Monto del nuevo gasto.
        medio_pago (str): Medio de pago utilizado.
        tipo (str): Tipo de gasto.

    Retorna:
        pd.DataFrame: DataFrame actualizado.
    """

    if df.empty:
        nuevo_id = 1
    else:
        nuevo_id = df.index.max() + 1

    descripcion = descripcion.strip().capitalize()

    nuevo_gasto = {
        "categoria": categoria,
        "descripcion": descripcion,
        "monto": monto,
        "medio_pago": medio_pago,
        "tipo": tipo
    }

    df.loc[nuevo_id] = nuevo_gasto

    guardar_gastos(df)

    return df


def modificar_gasto(
    df: pd.DataFrame,
    id_gasto: int,
    columna: str,
    nuevo_valor: str | float
) -> pd.DataFrame:
    """
    Modifica un campo de un gasto y guarda los cambios en el archivo CSV.

    Parámetros:
        df (pd.DataFrame): DataFrame con los gastos registrados.
        id_gasto (int): ID del gasto que se quiere modificar.
        columna (str): Nombre del campo que se quiere modificar.
        nuevo_valor (str | float): Nuevo valor del campo.

    Retorna:
        pd.DataFrame: DataFrame actualizado.
    """

    if columna == "descripcion":
        nuevo_valor = nuevo_valor.strip().capitalize()

    df.loc[id_gasto, columna] = nuevo_valor

    guardar_gastos(df)

    return df


def eliminar_gasto(df: pd.DataFrame, id_gasto: int) -> pd.DataFrame:
    """
    Elimina un gasto por su ID y guarda los cambios en el archivo CSV.

    Parámetros:
        df (pd.DataFrame): DataFrame con los gastos registrados.
        id_gasto (int): ID del gasto que se quiere eliminar.

    Retorna:
        pd.DataFrame: DataFrame actualizado.
    """

    df = df.drop(index=id_gasto)

    guardar_gastos(df)

    return df
