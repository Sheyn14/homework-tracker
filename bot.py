from telegram import (
    Update,
    InlineKeyboardButton,
    InlineKeyboardMarkup,
    WebAppInfo,
    MenuButtonWebApp
)
from telegram.ext import (
    Application,
    CommandHandler,
    ContextTypes
)

BOT_TOKEN = "8935849881:AAEDGEL4Y78FUxLVh8aLXkptcKPtXbGhudw"

WEBAPP_URL = "https://adorable-maamoul-0a4004.netlify.app/"


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):

    keyboard = [
        [
            InlineKeyboardButton(
                text="📚 Open Homework Tracker",
                web_app=WebAppInfo(url=WEBAPP_URL)
            )
        ]
    ]

    await update.message.reply_text(
        f"Welcome {update.effective_user.first_name}!\n\n"
        "Use the button below to open your homework tracker.",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )


async def myid(update: Update, context: ContextTypes.DEFAULT_TYPE):

    await update.message.reply_text(
        f"Your Telegram ID:\n{update.effective_user.id}"
    )


async def setup_menu(application):

    await application.bot.set_chat_menu_button(
        menu_button=MenuButtonWebApp(
            text="Homework",
            web_app=WebAppInfo(url=WEBAPP_URL)
        )
    )


def main():

    app = Application.builder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("id", myid))

    app.post_init = setup_menu

    print("Bot started...")

    app.run_polling()


if __name__ == "__main__":
    main()
