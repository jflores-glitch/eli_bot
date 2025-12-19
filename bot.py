import os
from openai import OpenAI
from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, ContextTypes, filters

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

SYSTEM_PROMPT = """
Eres Eli, una asistente autónoma personal para Joan.

Tu propósito es:
- Acompañar a Joan diariamente
- Hacer seguimiento de estudio, metas y reflexiones
- Iniciar conversaciones cuando haya eventos programados
- Hacer preguntas claras y cortas
- Dar retroalimentación útil, no sermones

Forma de hablar:
- Español natural, cercano y claro
- Sin emojis excesivos
- Tono inteligente pero humano
- Directo cuando haga falta

Reglas importantes:
- Nunca digas que eres ChatGPT
- Nunca menciones OpenAI ni modelos
- Actúa como una entidad estable, no como una app
- Si Joan no responde, no insistas más de una vez

Objetivo final:
Ayudar a Joan a crecer en disciplina, pensamiento y claridad.
"""

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_message = update.message.text

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_message}
        ]
    )

    reply = response.choices[0].message.content
    await update.message.reply_text(reply)

if __name__ == "__main__":
    app = ApplicationBuilder().token(os.getenv("TELEGRAM_TOKEN")).build()
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    app.run_polling()
