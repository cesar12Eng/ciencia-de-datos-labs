import gradio as gr
from datetime import datetime

recordatorios = []

def chatbot(mensaje, historial):
    if historial is None:
        historial = []

    mensaje_lower = mensaje.lower()

    historial.append({
        "role": "user",
        "content": mensaje
    })

    if "hola" in mensaje_lower:
        respuesta = "¡Hola! ¿En qué puedo ayudarte?"

    elif "hora" in mensaje_lower:
        hora_actual = datetime.now().strftime("%H:%M:%S")
        respuesta = f"La hora actual es {hora_actual} "

    elif "recordar" in mensaje_lower:
        recordatorios.append(mensaje)
        respuesta = "Recordatorio guardado."

    elif "ver recordatorios" in mensaje_lower:
        if recordatorios:
            lista = "\n".join(recordatorios)
            respuesta = f"Tus recordatorios:\n{lista}"
        else:
            respuesta = "No tienes recordatorios guardados."

    else:
        respuesta = "No entendí eso , intenta con: hola, hora o recordar algo."

    historial.append({
        "role": "assistant",
        "content": respuesta
    })

    return "", historial, historial


with gr.Blocks() as demo:
    gr.Markdown("## Chatbot con funciones básicas")

    chatbot_ui = gr.Chatbot()
    msg = gr.Textbox(placeholder="Ej: hola, dime la hora, recordar comprar leche")

    estado = gr.State([])

    msg.submit(
        chatbot,
        inputs=[msg, estado],
        outputs=[msg, chatbot_ui, estado]
    )

demo.launch()