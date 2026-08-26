"""
Bot de atendimento via Telegram.

Combina respostas automaticas (FAQ) com uma consulta real ao backend
do projeto gestao-ordens-servico, para informar o status das ordens
de servico de um cliente diretamente pelo chat.
"""
import logging

from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    ContextTypes,
    MessageHandler,
    filters,
)

from . import config
from .api_client import api_client
from .faq import match_faq

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)
logger = logging.getLogger(__name__)

STATUS_LABELS = {
    "aberta": "Aberta",
    "em_andamento": "Em andamento",
    "concluida": "Concluida",
    "cancelada": "Cancelada",
}


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(
        "Ola! Sou o assistente virtual de atendimento.\n\n"
        "Voce pode perguntar sobre horario, orcamento ou como abrir uma "
        "ordem de servico.\n"
        "Para consultar o status das suas ordens, use /status seguido do "
        "seu nome ou telefone.\n"
        "Exemplo: /status Oficina Silva"
    )


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(
        "Comandos disponiveis:\n"
        "/status <nome ou telefone> - consulta suas ordens de servico\n"
        "/help - mostra esta mensagem\n\n"
        "Voce tambem pode so mandar uma pergunta (horario, orcamento, etc)."
    )


async def status_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if not context.args:
        await update.message.reply_text(
            "Me diga seu nome ou telefone. Exemplo: /status Oficina Silva"
        )
        return

    search_term = " ".join(context.args)
    try:
        clients, orders = api_client.find_client_orders(search_term)
    except Exception:
        logger.exception("Erro ao consultar a API de ordens de servico")
        await update.message.reply_text(
            "Nao consegui consultar o sistema agora. Tente novamente em instantes."
        )
        return

    if not clients:
        await update.message.reply_text(
            "Nao encontrei nenhum cliente com esse nome ou telefone."
        )
        return

    if not orders:
        await update.message.reply_text(
            "Nenhuma ordem de servico encontrada para esse cliente."
        )
        return

    lines = ["Ordens de servico encontradas:"]
    for order in orders:
        status = STATUS_LABELS.get(order.get("status"), order.get("status"))
        lines.append(f"- {order.get('title')}: {status}")

    await update.message.reply_text("\n".join(lines))


async def handle_text(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    answer = match_faq(update.message.text or "")
    if answer:
        await update.message.reply_text(answer)
    else:
        await update.message.reply_text(
            "Nao entendi. Digite /help para ver o que posso fazer, ou "
            "/status <nome ou telefone> para consultar suas ordens de servico."
        )


def build_app() -> Application:
    if not config.BOT_TOKEN:
        raise RuntimeError("Defina BOT_TOKEN no arquivo .env antes de rodar o bot.")

    application = Application.builder().token(config.BOT_TOKEN).build()

    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("help", help_command))
    application.add_handler(CommandHandler("status", status_command))
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_text))

    return application


def main() -> None:
    application = build_app()
    logger.info("Bot iniciado. Aguardando mensagens...")
    application.run_polling()


if __name__ == "__main__":
    main()
