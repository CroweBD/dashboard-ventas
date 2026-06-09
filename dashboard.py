import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from dash import Dash, dcc, html, Input, Output
import os
import sys


# ---- carga de datos ----

def cargar_datos(ruta="ventas.csv"):
    if not os.path.exists(ruta):
        print(f"No encuentro el archivo {ruta}")
        sys.exit(1)

    df = pd.read_csv(ruta)
    df["fecha"] = pd.to_datetime(df["fecha"])
    df["mes"] = df["fecha"].dt.month
    df["mes_nombre"] = df["fecha"].dt.strftime("%b")   # Ene, Feb, Mar...
    df["anio"] = df["fecha"].dt.year
    df["total_venta"] = df["cantidad"] * df["precio_unitario"]

    return df


df = cargar_datos()
anios_disponibles = sorted(df["anio"].unique())

# ---- app ----

app = Dash(__name__)
app.title = "Dashboard de Ventas"

# colores que uso en todo el dashboard
AZUL       = "#0F3460"
AZUL_CLARO = "#1976D2"
FONDO      = "#F0F4F8"
BLANCO     = "#FFFFFF"
GRIS       = "#6B7280"


# ---- layout ----

app.layout = html.Div(style={"backgroundColor": FONDO, "minHeight": "100vh", "fontFamily": "Segoe UI, Arial, sans-serif"}, children=[

    # encabezado
    html.Div(style={"backgroundColor": AZUL, "padding": "20px 32px", "marginBottom": "24px"}, children=[
        html.H1("Dashboard de Ventas", style={"color": BLANCO, "margin": 0, "fontSize": "24px"}),
        html.P("Análisis de ventas por mes, producto y categoría", style={"color": "#90CAF9", "margin": "4px 0 0 0", "fontSize": "13px"}),
    ]),

    # filtro de año
    html.Div(style={"padding": "0 32px 16px"}, children=[
        html.Label("Filtrar por año:", style={"fontWeight": "bold", "color": AZUL, "marginRight": "10px"}),
        dcc.Dropdown(
            id="filtro-anio",
            options=[{"label": str(a), "value": a} for a in anios_disponibles] + [{"label": "Todos", "value": 0}],
            value=0,
            clearable=False,
            style={"width": "160px", "display": "inline-block", "verticalAlign": "middle"}
        ),
    ]),

    # tarjetas de resumen arriba
    html.Div(id="tarjetas", style={"display": "flex", "gap": "16px", "padding": "0 32px 24px", "flexWrap": "wrap"}),

    # fila de graficas
    html.Div(style={"display": "flex", "gap": "16px", "padding": "0 32px", "flexWrap": "wrap"}, children=[

        html.Div(style={"flex": "2", "minWidth": "400px", "backgroundColor": BLANCO, "borderRadius": "8px",
                        "padding": "16px", "boxShadow": "0 1px 4px rgba(0,0,0,0.1)"}, children=[
            dcc.Graph(id="grafica-ventas-mes"),
        ]),

        html.Div(style={"flex": "1", "minWidth": "280px", "backgroundColor": BLANCO, "borderRadius": "8px",
                        "padding": "16px", "boxShadow": "0 1px 4px rgba(0,0,0,0.1)"}, children=[
            dcc.Graph(id="grafica-categorias"),
        ]),
    ]),

    html.Div(style={"height": "16px"}),

    html.Div(style={"display": "flex", "gap": "16px", "padding": "0 32px 32px", "flexWrap": "wrap"}, children=[

        html.Div(style={"flex": "1", "minWidth": "320px", "backgroundColor": BLANCO, "borderRadius": "8px",
                        "padding": "16px", "boxShadow": "0 1px 4px rgba(0,0,0,0.1)"}, children=[
            dcc.Graph(id="grafica-top-productos"),
        ]),

        html.Div(style={"flex": "1", "minWidth": "320px", "backgroundColor": BLANCO, "borderRadius": "8px",
                        "padding": "16px", "boxShadow": "0 1px 4px rgba(0,0,0,0.1)"}, children=[
            dcc.Graph(id="grafica-vendedores"),
        ]),
    ]),

])


# ---- callbacks ----

def filtrar(anio):
    if anio == 0:
        return df
    return df[df["anio"] == anio]


@app.callback(
    Output("tarjetas", "children"),
    Input("filtro-anio", "value")
)
def actualizar_tarjetas(anio):
    datos = filtrar(anio)

    total_ventas    = datos["total_venta"].sum()
    total_unidades  = datos["cantidad"].sum()
    ticket_promedio = datos["total_venta"].mean()
    num_transacc    = len(datos)

    def tarjeta(titulo, valor, color_icono):
        return html.Div(style={
            "flex": "1", "minWidth": "180px", "backgroundColor": BLANCO,
            "borderRadius": "8px", "padding": "16px 20px",
            "boxShadow": "0 1px 4px rgba(0,0,0,0.1)",
            "borderLeft": f"4px solid {color_icono}"
        }, children=[
            html.P(titulo, style={"color": GRIS, "fontSize": "12px", "margin": "0 0 6px 0", "fontWeight": "600", "textTransform": "uppercase"}),
            html.H3(valor, style={"color": AZUL, "margin": 0, "fontSize": "22px"}),
        ])

    return [
        tarjeta("Ventas totales",      f"${total_ventas:,.0f}".replace(",", "."),     AZUL),
        tarjeta("Unidades vendidas",   f"{total_unidades:,}".replace(",", "."),       "#10B981"),
        tarjeta("Ticket promedio",     f"${ticket_promedio:,.0f}".replace(",", "."),  "#F59E0B"),
        tarjeta("Transacciones",       str(num_transacc),                             "#8B5CF6"),
    ]


@app.callback(
    Output("grafica-ventas-mes", "figure"),
    Input("filtro-anio", "value")
)
def grafica_ventas_mes(anio):
    datos = filtrar(anio)

    # agrupo por mes y año para no mezclar los meses de distintos años
    agrupado = datos.groupby(["anio", "mes", "mes_nombre"])["total_venta"].sum().reset_index()
    agrupado = agrupado.sort_values(["anio", "mes"])
    agrupado["etiqueta"] = agrupado["mes_nombre"] + " " + agrupado["anio"].astype(str)

    fig = px.line(
        agrupado,
        x="etiqueta",
        y="total_venta",
        title="Ventas por mes",
        markers=True,
        color_discrete_sequence=[AZUL_CLARO]
    )
    fig.update_layout(
        plot_bgcolor=BLANCO,
        paper_bgcolor=BLANCO,
        yaxis_title="Total vendido ($)",
        xaxis_title="",
        hovermode="x unified",
        margin=dict(t=40, b=20, l=10, r=10),
    )
    fig.update_traces(line_width=2.5)
    return fig


@app.callback(
    Output("grafica-categorias", "figure"),
    Input("filtro-anio", "value")
)
def grafica_categorias(anio):
    datos = filtrar(anio)
    agrupado = datos.groupby("categoria")["total_venta"].sum().reset_index()

    fig = px.pie(
        agrupado,
        names="categoria",
        values="total_venta",
        title="Ventas por categoría",
        hole=0.4,
        color_discrete_sequence=px.colors.qualitative.Set2
    )
    fig.update_layout(
        paper_bgcolor=BLANCO,
        margin=dict(t=40, b=10, l=10, r=10),
        legend=dict(orientation="h", yanchor="bottom", y=-0.2)
    )
    return fig


@app.callback(
    Output("grafica-top-productos", "figure"),
    Input("filtro-anio", "value")
)
def grafica_top_productos(anio):
    datos = filtrar(anio)
    top = datos.groupby("producto")["total_venta"].sum().nlargest(5).reset_index()
    top = top.sort_values("total_venta")   # orden ascendente para que el mayor quede arriba

    fig = px.bar(
        top,
        x="total_venta",
        y="producto",
        orientation="h",
        title="Top 5 productos por ventas",
        color_discrete_sequence=[AZUL_CLARO]
    )
    fig.update_layout(
        plot_bgcolor=BLANCO,
        paper_bgcolor=BLANCO,
        xaxis_title="Total vendido ($)",
        yaxis_title="",
        margin=dict(t=40, b=20, l=10, r=10),
    )
    return fig


@app.callback(
    Output("grafica-vendedores", "figure"),
    Input("filtro-anio", "value")
)
def grafica_vendedores(anio):
    datos = filtrar(anio)
    agrupado = datos.groupby("vendedor")["total_venta"].sum().reset_index()

    fig = px.bar(
        agrupado,
        x="vendedor",
        y="total_venta",
        title="Ventas por vendedor",
        color="vendedor",
        color_discrete_sequence=px.colors.qualitative.Pastel
    )
    fig.update_layout(
        plot_bgcolor=BLANCO,
        paper_bgcolor=BLANCO,
        yaxis_title="Total vendido ($)",
        xaxis_title="",
        showlegend=False,
        margin=dict(t=40, b=20, l=10, r=10),
    )
    return fig


# ---- arranque ----

if __name__ == "__main__":
    print("Dashboard corriendo en http://localhost:8050")
    print("Presiona Ctrl+C para detenerlo")
    app.run(debug=False)
