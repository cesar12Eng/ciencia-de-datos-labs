import gradio as gr
import pandas as pd

def cargar_datos():
    return pd.DataFrame({
        "Nombre": ["Ana", "Luis", "Carlos"],
        "Edad": [25, 30, 22]
    })

def procesar(df):
    df = pd.DataFrame(df)

    df["Edad"] = pd.to_numeric(df["Edad"], errors="coerce")

    if df["Edad"].isnull().all():
        return " No hay datos válidos en la columna Edad."

    promedio = df["Edad"].mean()
    maximo = df["Edad"].max()
    minimo = df["Edad"].min()

    return f"""
 Resultados:
- Promedio: {promedio:.2f}
- Edad máxima: {maximo}
- Edad mínima: {minimo}
"""

def agregar_fila(df):
    df = pd.DataFrame(df)

    nueva_fila = pd.DataFrame([{"Nombre": "Nuevo", "Edad": 0}])
    df = pd.concat([df, nueva_fila], ignore_index=True)

    return df.reset_index(drop=True)

def eliminar_fila(df):
    df = pd.DataFrame(df)

    if len(df) > 0:
        df = df.iloc[:-1]

    return df.reset_index(drop=True)

def resetear():
    return cargar_datos()

with gr.Blocks() as demo:
    gr.Markdown("##  Gestor de Datos Interactivo")

    tabla = gr.Dataframe(
        value=cargar_datos(),
        headers=["Nombre", "Edad"],
        datatype=["str", "number"],
        interactive=True
    )

    salida = gr.Textbox(label="Resultados")

    with gr.Row():
        btn_calcular = gr.Button(" Calcular estadísticas")
        btn_agregar = gr.Button(" Agregar fila")
        btn_eliminar = gr.Button(" Eliminar última fila")
        btn_reset = gr.Button(" Resetear tabla")

    btn_calcular.click(fn=procesar, inputs=tabla, outputs=salida)

    btn_agregar.click(
        fn=agregar_fila,
        inputs=tabla,
        outputs=tabla
    )

    btn_eliminar.click(
        fn=eliminar_fila,
        inputs=tabla,
        outputs=tabla
    )

    btn_reset.click(
        fn=resetear,
        inputs=None,
        outputs=tabla
    )

demo.launch()