from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import Updater, CommandHandler, MessageHandler, Filters, CallbackContext
from telegram import InlineKeyboardButton, InlineKeyboardMarkup
import logging
from pymongo import MongoClient
import time
from telegram.error import NetworkError

# MongoDB connection setup
MONGO_URI = "mongodb+srv://ashutoshchourasiaofficial:sRuD6Z224RyysiQr@cluster0.egimb7m.mongodb.net/?retryWrites=true&w=majority&appName=Cluster0"
client = MongoClient(MONGO_URI)
db = client.get_database('airdrop')
users_collection = db['users']

TOKEN = '7296003609:AAGZYrpCthQB52yDibr1GHTaUJGawXX9nXU'

# Set up logging
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s', level=logging.INFO
)
logger = logging.getLogger(__name__)

# Welcome message content
WELCOME_MESSAGE = (
    "What can this bot do?\n"
    "🚨 Airdrop: $TRUMP\n"
    "🔥 Prize Pool: $1000 USDT\n"
    "🏆 Winners: 100 Winners, 10 $USDT each\n"
    "📅 End Date: TBA\n"
    "🚀 Distribution Date: TGE\n\n"
    "📃 Information\n\n"
    "MAGA TRUMP is a revolutionary meme coin designed to celebrate and support the MAGA (Make America Great Again) movement.\n\n"
    "Disclaimer: Please conduct your own research before participating in any airdrop project; participation in airdrops is completely free.\n\n"
    "👋 Welcome {first_name}!\n"
    "To join the airdrop:\n"
    "✅ Join our Telegram group\n"
    "✅ Follow our Instagram channel\n"
    "✅ Submit your wallet address\n"
    "✅ Share your referral link\n"
    "\nSend /join when ready!"
)

# Start command handler
def start(update, context):
    user = update.effective_user
    try:
        update.message.reply_text(WELCOME_MESSAGE.format(first_name=user.first_name))
    except NetworkError as e:
        print(f"NetworkError occurred: {e}")
        time.sleep(2)  # wait 2 seconds before retrying
        try:
            update.message.reply_text(WELCOME_MESSAGE.format(first_name=user.first_name))
        except NetworkError as e:
            print(f"Retry failed: {e}")
            # Optionally, you can log or notify admin here


# Join link command handler
def join(update: Update, context: CallbackContext):
    keyboard = [
        [InlineKeyboardButton("💎 Join Telegram Channel", url="https://t.me/+fLL-Rlt2KRs2M2Jl")],
        [InlineKeyboardButton("💎 Join Instagram", url="https://www.instagram.com/quest_global_technologies?igsh=OTVhenNtbjJwamNv")],
    ]
         
    reply_markup = InlineKeyboardMarkup(keyboard)

    update.message.reply_text(
    "Please complete the following steps:\nSend /next when you complete the task!",
    reply_markup=reply_markup
    )


# Join command handler
def next(update: Update, context: CallbackContext):
    update.message.reply_text(
        "Please provide your wallet address (ERC20/BEP20):"
    )

# Capture wallet address and store it in MongoDB
def handle_wallet(update: Update, context: CallbackContext):
    wallet = update.message.text
    user = update.message.from_user

    # Save wallet to MongoDB
    user_data = {
        "user_id": user.id,
        "first_name": user.first_name,
        "last_name": user.last_name,
        "username": user.username,
        "wallet_address": wallet
    }

    # Insert data into MongoDB collection
    users_collection.insert_one(user_data)

    update.message.reply_text(
        f"✅ Wallet {wallet} saved!\n"
        f"Here’s your referral link:\n"
        f"https://t.me/Myyairdrop_bot?start={user.id}"
    )

# Error handler
def error_handler(update, context):
    logger.error(msg="Exception while handling an update:", exc_info=context.error)

# Main function
def main():
    updater = Updater(TOKEN, use_context=True)
    dp = updater.dispatcher

    dp.add_handler(CommandHandler("start", start))
    dp.add_handler(CommandHandler("join", join))
    dp.add_handler(CommandHandler("next", next))
    dp.add_handler(MessageHandler(Filters.text & ~Filters.command, handle_wallet))
    dp.add_error_handler(error_handler)

    updater.start_polling()
    updater.idle()

if __name__ == '__main__':
    main()