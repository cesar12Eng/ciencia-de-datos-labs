import gradio as gr

def operaciones(a, b, c):
    resultado1 = (a + b) ** c

    resultado2 = (a + b) - (b - c) ** 2

    numeros = sorted([a, b, c])
    mayor = numeros[2]
    intermedio = numeros[1]

    if intermedio == 0:
        resultado3 = "Error: división por cero"
    else:
        resultado3 = (mayor ** 3) / intermedio

    return resultado1, resultado2, resultado3


interface = gr.Interface(
    fn=operaciones,
    inputs=[
        gr.Number(label="Número A"),
        gr.Number(label="Número B"),
        gr.Number(label="Número C")
    ],
    outputs=[
        gr.Number(label="(A+B)^C"),
        gr.Number(label="(A+B) - (B-C)^2"),
        gr.Textbox(label="Mayor^3 / Intermedio")
    ],
    title="Problema 1: Operaciones Matemáticas",
    description="Ingrese 3 números para calcular las operaciones solicitadas"
)

interface.launch()