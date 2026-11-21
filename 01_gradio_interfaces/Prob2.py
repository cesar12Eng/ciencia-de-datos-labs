import gradio as gr
import matplotlib.pyplot as plt

def graficar(lista1, lista2):
    try:
        x = [float(i) for i in lista1.split(",")]
        y = [float(i) for i in lista2.split(",")]

        if len(x) != len(y):
            return "Error: Las listas deben tener la misma cantidad de elementos"
        
        if not (5 <= len(x) <= 8):
            return "Error: Las listas deben tener entre 5 y 8 elementos"

        plt.figure()
        plt.plot(x, y, marker='o')
        plt.xlabel("Lista X")
        plt.ylabel("Lista Y")
        plt.title("Gráfica X vs Y")
        plt.grid()

        return plt

    except:
        return "Error: Ingresa números separados por comas (ej: 1,2,3,4,5)"


interface = gr.Interface(
    fn=graficar,
    inputs=[
        gr.Textbox(label="Lista X (separada por comas)"),
        gr.Textbox(label="Lista Y (separada por comas)")
    ],
    outputs=gr.Plot(label="Gráfica"),
    title="Problema 2: Gráfica X vs Y",
    description="Ingrese dos listas de 5 a 8 números separadas por comas"
)

interface.launch()