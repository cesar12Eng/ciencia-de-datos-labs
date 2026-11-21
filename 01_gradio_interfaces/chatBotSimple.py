import gradio as gr

def chatbot(mensaje, historial):
    if historial is None:
        historial = []

    respuesta = f"Echo: {mensaje}"

    historial.append((mensaje, respuesta))
    return "", historial

with gr.Blocks() as demo:
    gr.Markdown("## Chatbot sencillo con Gradio")

    chatbot_ui = gr.Chatbot()
    msg = gr.Textbox(placeholder="Escribe tu mensaje aquí...")

    estado = gr.State([])

    msg.submit(chatbot, [msg, estado], [msg, chatbot_ui])

demo.launch()