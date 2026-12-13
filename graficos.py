"""Funciones para generar gráficos."""


import pandas as pd
import matplotlib.pyplot as plt

from matplotlib.figure import Figure
from matplotlib.lines import Line2D

from configuracion import CATEGORIAS


COLORES_POR_CATEGORIA = {
    "Vivienda": "#EC725D",
    "Servicios": "#21AD60",
    "Supermercado": "#518CD8",
    "Transporte": "#FFCD60",
    "Salud": "#B78EF9",
    "Educación": "#54D4CC",
    "Otros": "#EB94C2"
}


def graficar_montos_por_categoria(df: pd.DataFrame) -> Figure:
    """
    Genera un gráfico de barras con los montos acumulados por categoría.  
    Si el DataFrame está vacío, muestra un mensaje informativo.

    Parámetros:
        df (pd.DataFrame): DataFrame con los gastos registrados.

    Retorna:
        Figure: Gráfico de barras.
    """

    fig, ax = plt.subplots(figsize=(6, 4.4), facecolor="#F2F2F2")
    ax.set_facecolor("#F2F2F2")

    # Compruebo si existen gastos para mostrar.
    if df.empty:
        ax.text(
            0.5, 0.5,
            "No hay gastos para mostrar.",
            ha="center",
            va="center",
            fontsize=16,
            color="#222222",
            transform=ax.transAxes
        )

        ax.set_xticks([])
        ax.set_yticks([])

        for borde in ax.spines.values():
            borde.set_visible(True)
            borde.set_color("#777777")
            borde.set_linewidth(0.8)

    else:
        montos_por_categoria = (
            # Agrupo los gastos por categoría y sumo sus montos.
            df.groupby("categoria")["monto"].sum()
            # Ordeno las categorías y elimino las que no tienen registros.
            .reindex(CATEGORIAS).dropna()
        )

        categorias = montos_por_categoria.index
        montos = montos_por_categoria.values

        # Asigno un color a cada categoría.
        colores = [
            COLORES_POR_CATEGORIA[categoria]
            for categoria in categorias
        ]

        barras = ax.bar(
            categorias,
            montos,
            width=0.75,
            color=colores
        )

        # Agrego los montos encima de cada barra.
        etiquetas = [
            f"${monto:,.0f}".replace(",", ".")
            for monto in montos
        ]

        ax.bar_label(
            barras,
            labels=etiquetas,
            padding=3,
            fontsize=8.5,
            color="#222222"
        )

        # Configuro el título del gráfico.
        ax.set_title(
            "Monto acumulado por categoría",
            fontsize=13,
            fontweight="bold",
            loc="left",
            pad=13,
            color="#222222"
        )

        # Configuro el tamaño, orientación y color de las etiquetas.
        ax.tick_params(
            axis="x",
            labelsize=9,
            rotation=30,
            colors="#222222"
        )

        ax.tick_params(
            axis="y",
            labelsize=8.5,
            colors="#222222"
        )

        # Agrego una cuadrícula horizontal.
        ax.set_axisbelow(True)
        ax.grid(
            axis="y",
            color="#D0D0D0",
            linewidth=0.7
        )

        # Configuro el marco del gráfico.
        for borde in ax.spines.values():
            borde.set_visible(True)
            borde.set_color("#777777")
            borde.set_linewidth(0.8)

        ax.margins(x=0.10, y=0.18)

    fig.tight_layout()

    return fig


def graficar_cantidad_por_categoria(df: pd.DataFrame) -> Figure:
    """
    Genera un gráfico de dona con la proporción y cantidad de gastos por categoría.  
    Si el DataFrame está vacío, muestra un mensaje informativo.

    Parámetros:
        df (pd.DataFrame): DataFrame con los gastos registrados.

    Retorna:
        Figure: Gráfico de dona.
    """

    fig, ax = plt.subplots(figsize=(6, 3.8), facecolor="#F2F2F2")
    ax.set_facecolor("#F2F2F2")

    if df.empty:
        ax.text(
            0.5, 0.5,
            "No hay gastos para mostrar.",
            ha="center",
            va="center",
            fontsize=12.5,
            color="#222222",
            transform=ax.transAxes
        )

        ax.set_xticks([])
        ax.set_yticks([])

        for borde in ax.spines.values():
            borde.set_visible(True)
            borde.set_color("#777777")
            borde.set_linewidth(0.8)

    else:
        cantidad_por_categoria = (
            # Agrupo los gastos por categoría y cuento sus registros.
            df.groupby("categoria").size()
            # Ordeno las categorías y elimino las que no tienen registros.
            .reindex(CATEGORIAS).dropna()
            .astype(int)
        )

        categorias = cantidad_por_categoria.index
        cantidades = cantidad_por_categoria.values

        colores = [
            COLORES_POR_CATEGORIA[categoria]
            for categoria in categorias
        ]

        # Genero el gráfico de dona y muestro los porcentajes.
        ax.pie(
            cantidades,
            colors=colores,
            autopct="%.0f%%",
            startangle=90,
            counterclock=False,
            pctdistance=0.79,
            radius=0.9,
            wedgeprops={
                "width": 0.39,
            },
            textprops={
                "fontsize": 8,
                "color": "#222222"
            }
        )

        # Creo los íconos circulares de la leyenda.
        iconos_leyenda = [
            Line2D(
                [],
                [],
                marker="o",
                linestyle="None",
                markerfacecolor=COLORES_POR_CATEGORIA[categoria],
                markeredgecolor="none",
                markersize=8,
                label=f"{categoria}: {cantidad}"
            )
            for categoria, cantidad in cantidad_por_categoria.items()
        ]

        # Configuro la leyenda del gráfico.
        ax.legend(
            handles=iconos_leyenda,
            loc="center left",
            bbox_to_anchor=(0.98, 0.5),
            frameon=False,
            fontsize=8.5,
            labelspacing=1.2,
            handletextpad=0.6
        )

        # Configuro el título del gráfico.
        ax.set_title(
            "Cantidad de gastos por categoría",
            fontsize=11,
            fontweight="bold",
            loc="center",
            color="#222222"
        )

        ax.set_aspect("equal")

        for borde in ax.spines.values():
            borde.set_visible(True)
            borde.set_color("#777777")
            borde.set_linewidth(0.8)

    return fig
