# Dashboard de Ventas

Dashboard interactivo hecho con Python, Dash y Plotly que analiza las ventas de una tienda. Se corre local y se abre directo en el navegador, sin necesidad de instalar nada raro.

Lo hice para practicar visualización de datos y porque quería algo más visual que un Excel.

---

## Vista previa

![preview del dashboard](assets/preview.png)

---

## Qué muestra

- **Ventas por mes** — gráfica de línea con la evolución mensual
- **Ventas por categoría** — dona con la proporción de cada categoría
- **Top 5 productos** — los productos que más plata generaron
- **Ventas por vendedor** — comparativo entre vendedores
- **Filtro por año** — todo el dashboard se actualiza solo al cambiar el año
- **Tarjetas de resumen** — total vendido, unidades, ticket promedio y número de transacciones

---

## Requisitos

```
Python 3.8 o superior
```

Instalar dependencias:

```bash
pip install -r requirements.txt
```

---

## Cómo correrlo

```bash
python dashboard.py
```

Luego abrir el navegador en:

```
http://localhost:8050
```

---

## Formato del CSV

El archivo `ventas.csv` debe tener estas columnas:

| Columna | Descripción |
|---|---|
| fecha | Fecha de la venta (YYYY-MM-DD) |
| producto | Nombre del producto |
| categoria | Categoría del producto |
| cantidad | Unidades vendidas |
| precio_unitario | Precio por unidad |
| vendedor | Nombre del vendedor |
| ciudad | Ciudad de la venta |

Hay un archivo de ejemplo incluido para probarlo de una.

---

## Tecnologías

- Python 3
- pandas — procesamiento de datos
- Plotly — gráficas interactivas
- Dash — framework para el dashboard en el navegador

---

## Autor

Omar Gómez — [omargomezbd@gmail.com](mailto:omargomezbd@gmail.com)
