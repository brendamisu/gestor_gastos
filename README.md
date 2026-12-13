# 💰 Gestor de gastos personales

Aplicación desarrollada en Python para registrar, gestionar y analizar gastos personales mediante una interfaz interactiva. Permite filtrar los gastos, consultar indicadores y visualizar gráficos para facilitar el seguimiento de las finanzas personales.

---

## ✨ Funcionalidades

- **Registrar gastos:** ingresar categoría, descripción, monto, medio de pago y tipo de gasto.
- **Gestionar gastos:** consultar, modificar y eliminar registros.
- **Aplicar filtros:** buscar gastos según categoría, medio de pago y tipo.
- **Analizar gastos:** consultar indicadores generales en un dashboard.
- **Visualizar gráficos:** representar los montos y la cantidad de gastos por categoría.

---

## 🛠️ Tecnologías utilizadas

- **Python:** lenguaje de programación utilizado para desarrollar el proyecto.
- **Pandas:** biblioteca utilizada para la gestión y el análisis de datos.
- **Matplotlib:** biblioteca utilizada para la generación de gráficos.
- **Streamlit:** biblioteca utilizada para el desarrollo de la interfaz interactiva.

---

## 💾 Almacenamiento de datos

Los gastos se almacenan en un archivo `gastos.csv`, que se crea automáticamente al iniciar el programa si no existe.

El programa utiliza un DataFrame de Pandas para trabajar con los gastos. Cada vez que se registra, modifica o elimina un gasto, el cambio se guarda en el archivo CSV. De esta manera, los registros siempre se conservan entre ejecuciones.

---

## 📁 Estructura del proyecto

```text
gestor_gastos/
│
├── main.py              # Interfaz y ejecución del programa
├── gastos.py            # Registro y gestión de gastos
├── analisis.py          # Cálculo de indicadores
├── graficos.py          # Generación de gráficos
├── configuracion.py     # Configuración del programa
│
├── requirements.txt     # Dependencias del proyecto
├── README.md            # Documentación
└── .gitignore           # Archivos excluidos de Git
```

---

## 🚀 Instalación y ejecución

### 1. Clonar el repositorio

```bash
git clone https://github.com/brendamisu/gestor_gastos
```

Ingresar a la carpeta del proyecto:

```bash
cd gestor_gastos
```

### 2. Crear y activar el entorno virtual

Crear el entorno virtual:

```bash
python -m venv .venv
```

Activarlo en Windows:

```bash
.venv\Scripts\Activate.bat
```

### 3. Instalar las dependencias

Con el entorno virtual activado, ejecutar:

```bash
pip install -r requirements.txt
```

### 4. Ejecutar la aplicación

```bash
streamlit run main.py
```

La aplicación se abrirá en el navegador y estará lista para utilizarse.

---

## 🧩 Módulos del proyecto

El programa está organizado en módulos propios, cada uno con una responsabilidad específica.

### `main.py` — Interfaz y ejecución

Contiene la interfaz desarrollada con Streamlit y coordina las operaciones del programa.

### `gastos.py` — Gestión de gastos

Se encarga de cargar, registrar, modificar y eliminar gastos, además de guardar los cambios en el archivo CSV.

| Función             | Descripción                                     |
| ------------------- | ----------------------------------------------- |
| `cargar_gastos()`   | Carga los gastos almacenados en el archivo CSV. |
| `guardar_gastos()`  | Guarda el DataFrame en el archivo CSV.          |
| `registrar_gasto()` | Incorpora un nuevo gasto.                       |
| `modificar_gasto()` | Modifica un campo de un gasto registrado.       |
| `eliminar_gasto()`  | Elimina un gasto registrado.                    |

### `analisis.py` — Análisis de datos

Contiene las funciones encargadas de calcular los indicadores del programa.

| Función                           | Descripción                                               |
| --------------------------------- | --------------------------------------------------------- |
| `monto_total()`                   | Calcula el monto total de los gastos.                     |
| `cantidad_gastos()`               | Cuenta los gastos registrados.                            |
| `monto_promedio()`                | Calcula el monto promedio por gasto.                      |
| `promedio_gastos_por_categoria()` | Calcula la cantidad promedio de gastos por categoría.     |
| `medio_pago_mayor_monto()`        | Identifica el medio de pago con mayor monto acumulado.    |
| `medio_pago_mas_usado()`          | Identifica el medio de pago más utilizado.                |
| `porcentaje_gastos_fijos()`       | Calcula el porcentaje correspondiente a gastos fijos.     |
| `porcentaje_gastos_variables()`   | Calcula el porcentaje correspondiente a gastos variables. |

### `graficos.py` — Visualización de datos

Contiene las funciones que generan los gráficos mediante Matplotlib.

| Función                             | Descripción                                                          |
| ----------------------------------- | -------------------------------------------------------------------- |
| `graficar_montos_por_categoria()`   | Genera un gráfico de barras con los montos acumulados por categoría. |
| `graficar_cantidad_por_categoria()` | Genera un gráfico de dona con la cantidad de gastos por categoría.   |

### `configuracion.py` — Configuración

Centraliza las opciones disponibles para el registro de gastos:

- Categorías.
- Medios de pago.
- Tipos de gasto.

---

## 📋 Requisitos

- Python 3.14
- Git
