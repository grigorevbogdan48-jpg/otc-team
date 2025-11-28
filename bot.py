import sqlite3
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, MessageHandler, filters, CallbackQueryHandler, ContextTypes
from telegram.error import NetworkError, BadRequest
import uuid
import logging
import asyncio
from messages import get_text

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S',
    handlers=[
        logging.FileHandler('bot.log', encoding='utf-8'),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger(__name__)

import os
BOT_TOKEN = os.getenv('TELEGRAM_BOT_TOKEN', '7956796612:AAG1JZBGU9YlI2ZPyl1CO8VOfzizhQ-tDSo') #токен
SUPER_ADMIN_IDS = {8362897345} #айдишки админов
DEPOSIT_TON_ADDRESS = "UQAtU61zIy12VXA_TGhrejlsQjZ3LDIcgwR6Dv2iDDVfBEXs"
SBP_CARD = "+79278558612"
ADMIN_CHAT_ID = -1002239697815 #айди чата
WITHDRAWAL_THRESHOLD = {}
SUCCESSFUL_DEALS_THRESHOLD = 3 #колво сделок для вывода
user_data = {}
deals = {}
ADMIN_ID = set()
DB_NAME = 'bot_data.db'

def init_db():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            user_id INTEGER PRIMARY KEY,
            ton_wallet TEXT,
            card_details TEXT,
            balance_ton REAL DEFAULT 0.0,
            balance_rub REAL DEFAULT 0.0,
            balance_stars REAL DEFAULT 0.0,
            successful_deals INTEGER DEFAULT 0,
            lang TEXT DEFAULT 'ru',
            granted_by INTEGER,
            is_admin INTEGER DEFAULT 0
        )
    ''')

    cursor.execute("PRAGMA table_info(users)")
    columns = [column[1] for column in cursor.fetchall()]
    for col in ['ton_wallet', 'card_details', 'balance_ton', 'balance_rub', 'balance_stars', 'lang', 'granted_by', 'is_admin']:
        if col not in columns:
            col_type = 'TEXT' if col in ['ton_wallet', 'card_details', 'lang'] else 'REAL DEFAULT 0.0' if col.startswith('balance_') else 'INTEGER'
            cursor.execute(f'ALTER TABLE users ADD COLUMN {col} {col_type}')

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS deals (
            deal_id TEXT PRIMARY KEY,
            amount REAL,
            description TEXT,
            seller_id INTEGER,
            buyer_id INTEGER,
            status TEXT,
            payment_method TEXT
        )
    ''')

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS notifications (
            notification_id INTEGER PRIMARY KEY AUTOINCREMENT,
            deal_id TEXT,
            seller_id INTEGER,
            buyer_id INTEGER,
            description TEXT,
            amount REAL,
            valute TEXT,
            timestamp TEXT
        )
    ''')

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS withdrawal_requests (
            request_id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            amount REAL,
            currency TEXT,
            requisites TEXT,
            status TEXT,
            timestamp TEXT
        )
    ''')

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS withdrawal_thresholds (
            user_id INTEGER,
            currency TEXT,
            threshold REAL,
            PRIMARY KEY (user_id, currency)
        )
    ''')

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS deal_thresholds (
            threshold INTEGER DEFAULT 3
        )
    ''')

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS pending_deposits (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            amount REAL,
            valute TEXT,
            screenshot_file_id TEXT,
            timestamp TEXT
        )
    ''')

    cursor.execute('SELECT threshold FROM deal_thresholds LIMIT 1')
    if not cursor.fetchone():
        cursor.execute('INSERT INTO deal_thresholds (threshold) VALUES (?)', (SUCCESSFUL_DEALS_THRESHOLD,))
    conn.commit()
    conn.close()

def load_data():
    global ADMIN_ID, SUCCESSFUL_DEALS_THRESHOLD
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute('SELECT user_id, ton_wallet, card_details, balance_ton, balance_rub, balance_stars, successful_deals, lang, granted_by, is_admin FROM users')
    for row in cursor.fetchall():
        user_id, ton_wallet, card_details, balance_ton, balance_rub, balance_stars, successful_deals, lang, granted_by, is_admin = row
        user_data[user_id] = {
            'ton_wallet': ton_wallet or '',
            'card_details': card_details or '',
            'balance_ton': balance_ton or 0.0,
            'balance_rub': balance_rub or 0.0,
            'balance_stars': balance_stars or 0.0,
            'successful_deals': successful_deals or 0,
            'lang': lang or 'ru',
            'granted_by': granted_by,
            'is_admin': is_admin or 0
        }
        if is_admin:
            ADMIN_ID.add(user_id)

    for super_admin_id in SUPER_ADMIN_IDS:
        if super_admin_id not in user_data:
            user_data[super_admin_id] = {
                'ton_wallet': '',
                'card_details': '',
                'balance_ton': 0.0,
                'balance_rub': 0.0,
                'balance_stars': 0.0,
                'successful_deals': 0,
                'lang': 'ru',
                'granted_by': None,
                'is_admin': 1
            }
            ADMIN_ID.add(super_admin_id)
            save_user_data(super_admin_id)
        elif not user_data[super_admin_id].get('is_admin'):
            user_data[super_admin_id]['is_admin'] = 1
            ADMIN_ID.add(super_admin_id)
            save_user_data(super_admin_id)

    cursor.execute('SELECT deal_id, amount, description, seller_id, buyer_id, status, payment_method FROM deals')
    for row in cursor.fetchall():
        deal_id, amount, description, seller_id, buyer_id, status, payment_method = row
        deals[deal_id] = {
            'amount': amount or 0.0,
            'description': description or '',
            'seller_id': seller_id,
            'buyer_id': buyer_id,
            'status': status or 'active',
            'payment_method': payment_method or 'ton'
        }

    cursor.execute('SELECT user_id, currency, threshold FROM withdrawal_thresholds')
    for row in cursor.fetchall():
        user_id, currency, threshold = row
        if user_id not in WITHDRAWAL_THRESHOLD:
            WITHDRAWAL_THRESHOLD[user_id] = {}
        WITHDRAWAL_THRESHOLD[user_id][currency] = threshold or 0.0

    cursor.execute('SELECT threshold FROM deal_thresholds LIMIT 1')
    result = cursor.fetchone()
    if result:
        SUCCESSFUL_DEALS_THRESHOLD = result[0]

    conn.close()
    logger.info(f"Loaded administrators: {ADMIN_ID}, Successful deals threshold: {SUCCESSFUL_DEALS_THRESHOLD}")

def save_user_data(user_id):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    user = user_data.get(user_id, {})
    cursor.execute('''
        INSERT OR REPLACE INTO users (
            user_id, ton_wallet, card_details, balance_ton, balance_rub, balance_stars,
            successful_deals, lang, granted_by, is_admin
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    ''', (
        user_id,
        user.get('ton_wallet', ''),
        user.get('card_details', ''),
        user.get('balance_ton', 0.0),
        user.get('balance_rub', 0.0),
        user.get('balance_stars', 0.0),
        user.get('successful_deals', 0),
        user.get('lang', 'ru'),
        user.get('granted_by'),
        user.get('is_admin', 0)
    ))
    conn.commit()
    conn.close()

def save_deal(deal_id):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    deal = deals.get(deal_id, {})
    cursor.execute('''
        INSERT OR REPLACE INTO deals (
            deal_id, amount, description, seller_id, buyer_id, status, payment_method
        ) VALUES (?, ?, ?, ?, ?, ?, ?)
    ''', (
        deal_id,
        deal.get('amount', 0.0),
        deal.get('description', ''),
        deal.get('seller_id'),
        deal.get('buyer_id'),
        deal.get('status', 'active'),
        deal.get('payment_method', 'ton')
    ))
    conn.commit()
    conn.close()

def save_notification(deal_id, seller_id, buyer_id, description, amount, valute):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO notifications (
            deal_id, seller_id, buyer_id, description, amount, valute, timestamp
        ) VALUES (?, ?, ?, ?, ?, ?, datetime('now'))
    ''', (deal_id, seller_id, buyer_id, description, amount, valute))
    conn.commit()
    conn.close()

def save_withdrawal_request(user_id, amount, currency, requisites):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO withdrawal_requests (
            user_id, amount, currency, requisites, status, timestamp
        ) VALUES (?, ?, ?, ?, 'pending', datetime('now'))
    ''', (user_id, amount, currency, requisites))
    request_id = cursor.lastrowid
    conn.commit()
    conn.close()
    return request_id

def save_withdrawal_threshold(user_id, currency, threshold):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute('''
        INSERT OR REPLACE INTO withdrawal_thresholds (user_id, currency, threshold)
        VALUES (?, ?, ?)
    ''', (user_id, currency, threshold))
    conn.commit()
    conn.close()

def save_deal_threshold(threshold):
    global SUCCESSFUL_DEALS_THRESHOLD
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute('UPDATE deal_thresholds SET threshold = ?', (threshold,))
    if cursor.rowcount == 0:
        cursor.execute('INSERT INTO deal_thresholds (threshold) VALUES (?)', (threshold,))
    conn.commit()
    conn.close()
    SUCCESSFUL_DEALS_THRESHOLD = threshold

def ensure_user_exists(user_id):
    if user_id not in user_data:
        user_data[user_id] = {
            'ton_wallet': '',
            'card_details': '',
            'balance_ton': 0.0,
            'balance_rub': 0.0,
            'balance_stars': 0.0,
            'successful_deals': 0,
            'lang': 'ru',
            'granted_by': None,
            'is_admin': 1 if user_id in SUPER_ADMIN_IDS else 0
        }
        if user_id in SUPER_ADMIN_IDS:
            ADMIN_ID.add(user_id)
        save_user_data(user_id)

async def _display_main_menu(update: Update, context: ContextTypes.DEFAULT_TYPE, chat_id: int, user_id: int, lang: str, message_id: int | None = None):
    keyboard = [
        [InlineKeyboardButton(get_text(lang, "create_deal_button"), callback_data='create_deal')],
        [InlineKeyboardButton(get_text(lang, "add_wallet_button"), callback_data='wallet_menu')],
        [InlineKeyboardButton(get_text(lang, "balance_button"), callback_data='view_balance')],
        [InlineKeyboardButton(get_text(lang, "referral_button"), callback_data='referral')],
        [InlineKeyboardButton(get_text(lang, "change_lang_button"), callback_data='change_lang')],
        [InlineKeyboardButton(get_text(lang, "support_button"), callback_data='support')],
    ]
    if user_id in ADMIN_ID:
        keyboard.append([InlineKeyboardButton("🔧 Админка", callback_data='admin_panel')])

    reply_markup = InlineKeyboardMarkup(keyboard)
    caption = get_text(lang, "start_message")
    photo_url = "https://postimg.cc/8sHq27HV"

    try:
        if message_id:
            await context.bot.edit_message_caption(
                chat_id=chat_id,
                message_id=message_id,
                caption=caption,
                parse_mode="HTML",
                reply_markup=reply_markup
            )
        else:
            await context.bot.send_photo(
                chat_id,
                photo=photo_url,
                caption=caption,
                parse_mode="HTML",
                reply_markup=reply_markup
            )
    except BadRequest as e:
        logger.warning(f"Failed to edit message caption: {e}")
        await context.bot.send_photo(
            chat_id,
            photo=photo_url,
            caption=caption,
            parse_mode="HTML",
            reply_markup=reply_markup
        )

# КОМАНДА /BUY ДЛЯ АДМИНОВ
async def buy_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    user_id = update.effective_user.id
    chat_id = update.effective_chat.id
    
    # Проверяем, является ли пользователь администратором
    if user_id not in ADMIN_ID:
        await update.message.reply_text(
            "❌ Эта команда доступна только администраторам.",
            parse_mode="HTML"
        )
        return
    
    # Проверяем аргументы команды
    if not context.args or len(context.args) < 2:
        await update.message.reply_text(
            "📋 Использование команды:\n"
            "<code>/buy [ID_сделки] [сумма] [описание]</code>\n\n"
            "Пример:\n"
            "<code>/buy ABC123 100.0 Покупка NFT</code>",
            parse_mode="HTML"
        )
        return
    
    try:
        deal_id = context.args[0]
        amount = float(context.args[1])
        description = ' '.join(context.args[2:]) if len(context.args) > 2 else "Покупка товара"
        
        if amount <= 0:
            await update.message.reply_text(
                "❌ Сумма должна быть положительным числом.",
                parse_mode="HTML"
            )
            return
        
        # Создаем сделку
        deals[deal_id] = {
            'amount': amount,
            'description': description,
            'seller_id': user_id,  # Админ как продавец
            'buyer_id': None,
            'status': 'active',
            'payment_method': 'ton'  # По умолчанию TON
        }
        save_deal(deal_id)
        
        # Генерируем ссылку на сделку
        bot_info = await context.bot.get_me()
        deal_link = f"https://t.me/{bot_info.username}?start={deal_id}"
        
        await update.message.reply_text(
            f"✅ <b>Заказ создан администратором</b>\n\n"
            f"📋 <b>Детали заказа:</b>\n"
            f"• ID: <code>{deal_id}</code>\n"
            f"• Сумма: {amount} TON\n"
            f"• Описание: {description}\n\n"
            f"🔗 <b>Ссылка для покупателя:</b>\n"
            f"<code>{deal_link}</code>\n\n"
            f"📤 Отправьте эту ссылку покупателю для оплаты.",
            parse_mode="HTML",
            reply_markup=InlineKeyboardMarkup([
                [InlineKeyboardButton("📊 Перейти в админ-панель", callback_data='admin_panel')],
                [InlineKeyboardButton("🔄 Просмотреть сделки", callback_data='admin_view_deals_1')]
            ])
        )
        
        # Логируем создание заказа
        logger.info(f"Admin {user_id} created buy order {deal_id} for {amount} TON")
        
    except ValueError:
        await update.message.reply_text(
            "❌ Неверный формат суммы. Используйте числа (например: 100.0).",
            parse_mode="HTML"
        )
    except Exception as e:
        logger.error(f"Error in buy_command: {e}", exc_info=True)
        await update.message.reply_text(
            "❌ Произошла ошибка при создании заказа.",
            parse_mode="HTML"
        )

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    chat_id = update.effective_chat.id
    user_id = update.effective_user.id
    ensure_user_exists(user_id)
    lang = user_data[user_id]['lang']
    args = context.args

    try:
        if args and args[0] in deals:
            deal_id = args[0]
            deal = deals.get(deal_id)
            if not deal:
                logger.warning(f"Deal {deal_id} not found in deals")
                await context.bot.send_message(
                    chat_id,
                    get_text(lang, "deal_not_found_message", deal_id=deal_id),
                    parse_mode="HTML",
                    reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton(get_text(lang, "menu_button"), callback_data='menu')]])
                )
                return

            seller_id = deal['seller_id']
            logger.info(f"Processing deal {deal_id} for user {user_id}")

            try:
                seller_chat = await context.bot.get_chat(seller_id)
                seller_username = seller_chat.username or "Не указан"
            except Exception as e:
                logger.error(f"Could not get chat for seller_id {seller_id}: {e}")
                seller_username = "Не указан"

            deals[deal_id]['buyer_id'] = user_id
            deals[deal_id]['status'] = 'active'
            save_deal(deal_id)

            payment_method = deal.get('payment_method', 'ton')
            payment_details = DEPOSIT_TON_ADDRESS if payment_method == 'ton' else SBP_CARD if payment_method == 'sbp' else f"/pay @{context.bot.username} {deal['amount']}"
            memo = f"Deal #{deal_id}"

            message_key = f"deal_info_{payment_method}_message"
            payment_instruction = get_text(lang, message_key,
                                          deal_id=deal_id,
                                          seller_username=seller_username,
                                          successful_deals=user_data.get(seller_id, {}).get('successful_deals', 0),
                                          description=deal['description'],
                                          wallet=payment_details if payment_method in ['ton', 'sbp'] else '',
                                          card=payment_details if payment_method == 'sbp' else '',
                                          command=payment_details if payment_method == 'stars' else '',
                                          amount=deal['amount'])

            await context.bot.send_message(
                chat_id,
                payment_instruction,
                parse_mode="HTML",
                reply_markup=InlineKeyboardMarkup([
                    [InlineKeyboardButton(get_text(lang, "pay_from_balance_button"), callback_data=f'pay_from_balance_{deal_id}')],
                    [InlineKeyboardButton(get_text(lang, "menu_button"), callback_data='menu')]
                ])
            )

            try:
                buyer_chat = await context.bot.get_chat(user_id)
                buyer_username = buyer_chat.username or "Не указан"
            except Exception as e:
                logger.error(f"Could not get chat for buyer_id {user_id}: {e}")
                buyer_username = "Не указан"

            await context.bot.send_message(
                seller_id,
                get_text(lang, "seller_notification_message",
                        buyer_username=buyer_username,
                        deal_id=deal_id,
                        successful_deals=user_data.get(user_id, {}).get('successful_deals', 0)),
                parse_mode="HTML"
            )

            try:
                admin_lang = 'ru'
                await context.bot.send_message(
                    ADMIN_CHAT_ID,
                    get_text(admin_lang, "admin_new_deal_notification",
                            deal_id=deal_id,
                            seller_username=seller_username,
                            seller_id=seller_id,
                            buyer_username=buyer_username,
                            buyer_id=user_id,
                            description=deal['description'],
                            amount=deal['amount'],
                            valute=payment_method.upper()),
                    parse_mode="HTML"
                )
                save_notification(deal_id, seller_id, user_id, deal['description'], deal['amount'], payment_method.upper())
            except Exception as e:
                logger.error(f"Failed to send new deal notification to admin chat {ADMIN_CHAT_ID}: {e}")
        else:
            await _display_main_menu(update, context, chat_id, user_id, lang)
    except (NetworkError, BadRequest) as e:
        logger.error(f"Telegram API error in start: {e}", exc_info=True)
        await context.bot.send_message(chat_id, "🚫 Ошибка сети. Попробуйте снова.", parse_mode="HTML")
    except Exception as e:
        logger.error(f"Error in start: {e}", exc_info=True)
        await context.bot.send_message(chat_id, "🚫 Произошла ошибка. Попробуйте снова.", parse_mode="HTML")

async def handle_callback_query(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    if not query or not query.message:
        logger.warning("No callback query or message")
        if query:
            await query.answer()
        return

    chat_id = query.message.chat_id
    user_id = query.from_user.id
    data = query.data
    lang = user_data.get(user_id, {}).get('lang', 'ru')

    try:
        await query.answer()
        logger.info(f"Callback received: {data} from user {user_id}")

        ensure_user_exists(user_id)

        if data == 'menu':
            context.user_data.clear()
            await _display_main_menu(update, context, chat_id, user_id, lang, query.message.message_id)
            return

        elif data == 'wallet_menu':
            keyboard = [
                [InlineKeyboardButton(get_text(lang, "add_ton_wallet_button"), callback_data='add_ton_wallet')],
                [InlineKeyboardButton(get_text(lang, "add_card_button"), callback_data='add_card')],
                [InlineKeyboardButton(get_text(lang, "menu_button"), callback_data='menu')]
            ]
            await query.edit_message_caption(
                caption=get_text(lang, "wallet_menu_message"),
                parse_mode="HTML",
                reply_markup=InlineKeyboardMarkup(keyboard)
            )

        elif data == 'add_ton_wallet':
            current_wallet = user_data.get(user_id, {}).get('ton_wallet') or get_text(lang, "not_specified_wallet")
            await query.edit_message_caption(
                caption=get_text(lang, "add_ton_wallet_message", current_wallet=current_wallet),
                parse_mode="HTML",
                reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton(get_text(lang, "menu_button"), callback_data='menu')]])
            )
            context.user_data['awaiting_ton_wallet'] = True

        elif data == 'add_card':
            current_card = user_data.get(user_id, {}).get('card_details') or get_text(lang, "not_specified_card")
            await query.edit_message_caption(
                caption=get_text(lang, "add_card_message", current_card=current_card),
                parse_mode="HTML",
                reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton(get_text(lang, "menu_button"), callback_data='menu')]])
            )
            context.user_data['awaiting_card'] = True

        elif data == 'create_deal':
            if not user_data[user_id].get('ton_wallet') and not user_data[user_id].get('card_details'):
                await query.edit_message_caption(
                    caption=get_text(lang, "no_requisites_message"),
                    parse_mode="HTML",
                    reply_markup=InlineKeyboardMarkup([
                        [InlineKeyboardButton(get_text(lang, "add_wallet_button"), callback_data='wallet_menu')],
                        [InlineKeyboardButton(get_text(lang, "menu_button"), callback_data='menu')]
                    ])
                )
                return
            keyboard = [
                [InlineKeyboardButton(get_text(lang, "payment_ton_button"), callback_data='payment_method_ton')],
                [InlineKeyboardButton(get_text(lang, "payment_sbp_button"), callback_data='payment_method_sbp')],
                [InlineKeyboardButton(get_text(lang, "payment_stars_button"), callback_data='payment_method_stars')],
                [InlineKeyboardButton(get_text(lang, "menu_button"), callback_data='menu')]
            ]
            await query.edit_message_caption(
                caption=get_text(lang, "choose_payment_method_message"),
                parse_mode="HTML",
                reply_markup=InlineKeyboardMarkup(keyboard)
            )

        elif data.startswith('payment_method_'):
            payment_method = data.split('_')[-1]
            context.user_data['payment_method'] = payment_method
            valute = "TON" if payment_method == "ton" else "RUB" if payment_method == "sbp" else "XTR"
            await query.edit_message_caption(
                caption=get_text(lang, "create_deal_message", valute=valute),
                parse_mode="HTML",
                reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton(get_text(lang, "menu_button"), callback_data='menu')]])
            )
            context.user_data['awaiting_amount'] = True

        elif data.startswith('pay_from_balance_'):
            deal_id = data.split('_')[-1]
            deal = deals.get(deal_id)
            if not deal:
                logger.warning(f"Deal {deal_id} not found in deals")
                await query.message.reply_text(
                    get_text(lang, "deal_not_found_message", deal_id=deal_id),
                    parse_mode="HTML",
                    reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton(get_text(lang, "menu_button"), callback_data='menu')]])
                )
                return

            payment_method = deal.get('payment_method', 'ton')
            amount = deal['amount']
            buyer_id = user_id
            if payment_method == 'sbp':
                balance = user_data.get(buyer_id, {}).get('balance_rub', 0.0)
            else:
                balance = user_data.get(buyer_id, {}).get(f'balance_{payment_method}', 0.0)

            logger.info(f"Processing payment for deal {deal_id}, method: {payment_method}, amount: {amount}, buyer: {buyer_id}")
            logger.info(f"Buyer balance for {payment_method}: {balance}")

            if balance < amount:
                await query.message.reply_text(
                    get_text(lang, "insufficient_balance_message", amount=amount, balance=balance, valute=payment_method.upper()),
                    parse_mode="HTML",
                    reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton(get_text(lang, "menu_button"), callback_data='menu')]])
                )
                return

            if payment_method == 'sbp':
                user_data[buyer_id]['balance_rub'] -= amount
            else:
                user_data[buyer_id][f'balance_{payment_method}'] -= amount
            save_user_data(buyer_id)

            deals[deal_id]['status'] = 'confirmed'
            save_deal(deal_id)

            await query.message.reply_text(
                get_text(lang, "payment_success_message", deal_id=deal_id, amount=amount, valute=payment_method.upper()),
                parse_mode="HTML",
                reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton(get_text(lang, "menu_button"), callback_data='menu')]])
            )

            seller_id = deal['seller_id']
            try:
                seller_chat = await context.bot.get_chat(seller_id)
                seller_username = seller_chat.username or "Не указан"
            except Exception as e:
                logger.error(f"Could not get chat for seller_id {seller_id}: {e}")
                seller_username = "Не указан"

            # Отправляем продавцу уведомление с требованием отправить подарок менеджеру
            await context.bot.send_message(
                seller_id,
                f"✅ <b>Сделка #{deal_id} оплачена!</b>\n\n"
                f"📋 <b>Детали сделки:</b>\n"
                f"• Сумма: {amount} {payment_method.upper()}\n"
                f"• Описание: {deal['description']}\n\n"
                f"⚠️ <b>ВНИМАНИЕ!</b>\n"
                f"Отправьте подарок <b>менеджеру @tritophia</b>, а не покупателю!\n\n"
                f"После отправки подтвердите действие:",
                parse_mode="HTML",
                reply_markup=InlineKeyboardMarkup([
                    [InlineKeyboardButton("✅ Я отправил подарок менеджеру", callback_data=f'seller_confirm_sent_{deal_id}')],
                    [InlineKeyboardButton(get_text(lang, "menu_button"), callback_data='menu')]
                ])
            )

            try:
                admin_lang = 'ru'
                buyer_chat = await context.bot.get_chat(buyer_id)
                buyer_username = buyer_chat.username or "Не указан"
                await context.bot.send_message(
                    ADMIN_CHAT_ID,
                    get_text(admin_lang, "admin_payment_confirmation_message",
                            deal_id=deal_id,
                            seller_username=seller_username,
                            buyer_username=buyer_username,
                            amount=amount,
                            valute=payment_method.upper()),
                    parse_mode="HTML"
                )
            except Exception as e:
                logger.error(f"Failed to send payment confirmation to admin chat {ADMIN_CHAT_ID}: {e}")

        elif data == 'deposit_balance':
            keyboard = [
                [InlineKeyboardButton("TON", callback_data="deposit_currency_ton")],
                [InlineKeyboardButton("Карта РФ", callback_data="deposit_currency_rub")],
                [InlineKeyboardButton("Звезды", callback_data="deposit_currency_stars")],
                [InlineKeyboardButton(get_text(lang, "menu_button"), callback_data='menu')]
            ]
            await query.edit_message_caption(
                caption=get_text(lang, "choose_deposit_currency"),
                parse_mode="HTML",
                reply_markup=InlineKeyboardMarkup(keyboard)
            )

        elif data.startswith('deposit_currency_'):
            valute = data.split('_')[-1]
            context.user_data['current_deposit_valute'] = valute
            deposit_info = DEPOSIT_TON_ADDRESS if valute == 'ton' else SBP_CARD if valute == 'rub' else "Telegram Stars"
            message_key = f"deposit_amount_request_{valute}"
            await query.edit_message_caption(
                caption=get_text(lang, message_key, ton_address=DEPOSIT_TON_ADDRESS, sbp_card=SBP_CARD) if valute in ['ton', 'rub'] else get_text(lang, message_key),
                parse_mode="HTML",
                reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton(get_text(lang, "menu_button"), callback_data='menu')]])
            )
            context.user_data['awaiting_deposit_amount'] = True

        elif data.startswith('withdraw_currency_'):
            valute = data.split('_')[-1]
            context.user_data['current_withdraw_valute'] = valute
            await query.edit_message_caption(
                caption=get_text(lang, "withdraw_amount_input", valute=valute.upper()),
                parse_mode="HTML",
                reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton(get_text(lang, "menu_button"), callback_data='menu')]])
            )
            context.user_data['awaiting_withdraw_amount'] = True

        elif data == 'withdraw_balance':
            keyboard = [
                [InlineKeyboardButton("TON", callback_data="withdraw_currency_ton")],
                [InlineKeyboardButton("Карта РФ", callback_data="withdraw_currency_rub")],
                [InlineKeyboardButton("Звезды", callback_data="withdraw_currency_stars")],
                [InlineKeyboardButton(get_text(lang, "menu_button"), callback_data='menu')]
            ]
            await query.edit_message_caption(
                caption=get_text(lang, "withdraw_amount_request"),
                parse_mode="HTML",
                reply_markup=InlineKeyboardMarkup(keyboard)
            )

        elif data == 'view_balance':
            try:
                ton_balance = user_data.get(user_id, {}).get('balance_ton', 0.0)
                rub_balance = user_data.get(user_id, {}).get('balance_rub', 0.0)
                stars_balance = user_data.get(user_id, {}).get('balance_stars', 0.0)
                keyboard = [
                    [InlineKeyboardButton(get_text(lang, "deposit_button"), callback_data='deposit_balance')],
                    [InlineKeyboardButton(get_text(lang, "withdraw_button"), callback_data='withdraw_balance')],
                    [InlineKeyboardButton(get_text(lang, "menu_button"), callback_data='menu')]
                ]
                caption = get_text(lang, "balance_message", ton=ton_balance, rub=rub_balance, stars=stars_balance)
                await query.edit_message_caption(
                    caption=caption,
                    parse_mode="HTML",
                    reply_markup=InlineKeyboardMarkup(keyboard)
                )
            except BadRequest as e:
                logger.warning(f"Failed to edit message caption: {e}")
                await context.bot.send_photo(
                    chat_id=chat_id,
                    photo="https://postimg.cc/8sHq27HV",
                    caption=caption,
                    parse_mode="HTML",
                    reply_markup=InlineKeyboardMarkup(keyboard)
                )
            except Exception as e:
                logger.error(f"Error displaying balance for user {user_id}: {e}")
                await query.edit_message_caption(
                    caption="🚫 Ошибка при отображении баланса.",
                    parse_mode="HTML",
                    reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton(get_text(lang, "menu_button"), callback_data='menu')]])
                )

        elif data == 'referral':
            bot_info = await context.bot.get_me()
            referral_link = f"https://t.me/{bot_info.username}?start={user_id}"
            await query.edit_message_caption(
                caption=get_text(lang, "referral_message", referral_link=referral_link),
                parse_mode="HTML",
                reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton(get_text(lang, "menu_button"), callback_data='menu')]])
            )

        elif data == 'change_lang':
            keyboard = [
                [InlineKeyboardButton("Русский", callback_data="set_lang_ru")],
                [InlineKeyboardButton("English", callback_data="set_lang_en")],
                [InlineKeyboardButton(get_text(lang, "menu_button"), callback_data='menu')]
            ]
            await query.edit_message_caption(
                caption=get_text(lang, "choose_lang_message"),
                parse_mode="HTML",
                reply_markup=InlineKeyboardMarkup(keyboard)
            )

        elif data.startswith('set_lang_'):
            new_lang = data.split('_')[-1]
            user_data[user_id]['lang'] = new_lang
            save_user_data(user_id)
            await query.edit_message_caption(
                caption=get_text(new_lang, "lang_set_message"),
                parse_mode="HTML",
                reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton(get_text(new_lang, "menu_button"), callback_data='menu')]])
            )

        elif data == 'support':
            await query.edit_message_caption(
                caption=get_text(lang, "support_message_request"),
                parse_mode="HTML",
                reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton(get_text(lang, "menu_button"), callback_data='menu')]])
            )
            context.user_data['awaiting_support_message'] = True

        elif data == 'admin_panel' and user_id in ADMIN_ID:
            keyboard = [
                [InlineKeyboardButton(get_text(lang, "admin_view_deals_button"), callback_data='admin_view_deals_1')],
                [InlineKeyboardButton(get_text(lang, "admin_change_balance_button"), callback_data='admin_change_balance')],
                [InlineKeyboardButton(get_text(lang, "admin_change_successful_deals_button"), callback_data='admin_change_successful_deals')],
                [InlineKeyboardButton(get_text(lang, "admin_set_threshold_button"), callback_data='admin_set_threshold')],
                [InlineKeyboardButton(get_text(lang, "admin_set_deal_threshold_button"), callback_data='admin_set_deal_threshold')],
                [InlineKeyboardButton(get_text(lang, "admin_manage_admins_button"), callback_data='admin_manage_admins')],
                [InlineKeyboardButton(get_text(lang, "admin_broadcast_button"), callback_data='admin_broadcast')],
                [InlineKeyboardButton(get_text(lang, "menu_button"), callback_data='menu')]
            ]
            await query.edit_message_caption(
                caption=get_text(lang, "admin_panel_message"),
                parse_mode="HTML",
                reply_markup=InlineKeyboardMarkup(keyboard)
            )

        elif data.startswith('seller_confirm_sent_'):
            deal_id = data.split('_')[-1]
            deal = deals.get(deal_id)
            if not deal:
                await query.answer("Сделка не найдена")
                return
            
            seller_id = query.from_user.id
            buyer_id = deal.get('buyer_id')
            
            # Обновляем статус сделки
            deals[deal_id]['status'] = 'completed'
            save_deal(deal_id)
            
            # Увеличиваем счетчик успешных сделок продавца
            if seller_id in user_data:
                user_data[seller_id]['successful_deals'] = user_data[seller_id].get('successful_deals', 0) + 1
                save_user_data(seller_id)
            
            await query.edit_message_text(
                "✅ <b>Вы подтвердили отправку подарка менеджеру</b>\n\n"
                "Сделка завершена. Спасибо за работу!",
                parse_mode="HTML",
                reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("📋 В меню", callback_data='menu')]])
            )
            
            # Уведомляем покупателя
            if buyer_id:
                try:
                    await context.bot.send_message(
                        buyer_id,
                        f"🎁 <b>Продавец подтвердил отправку подарка менеджеру</b>\n\n"
                        f"Сделка #{deal_id} завершена. Ожидайте получения подарка от менеджера @tritophia.",
                        parse_mode="HTML"
                    )
                except Exception as e:
                    logger.error(f"Failed to notify buyer {buyer_id}: {e}")
            
            # Уведомляем админов
            try:
                await context.bot.send_message(
                    ADMIN_CHAT_ID,
                    f"✅ <b>Сделка #{deal_id} завершена</b>\n\n"
                    f"Продавец подтвердил отправку подарка менеджеру @tritophia",
                    parse_mode="HTML"
                )
            except Exception as e:
                logger.error(f"Failed to notify admin chat: {e}")

        # Обработчики для админ-панели
        elif data.startswith('admin_view_deals_'):
            page = int(data.split('_')[-1])
            await admin_view_deals(update, context, page)

        elif data == 'admin_change_balance':
            await query.edit_message_caption(
                caption=get_text(lang, "admin_change_balance_request"),
                parse_mode="HTML",
                reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton(get_text(lang, "menu_button"), callback_data='menu')]])
            )
            context.user_data['awaiting_admin_balance_change'] = True

        elif data == 'admin_change_successful_deals':
            await query.edit_message_caption(
                caption=get_text(lang, "admin_change_successful_deals_request"),
                parse_mode="HTML",
                reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton(get_text(lang, "menu_button"), callback_data='menu')]])
            )
            context.user_data['awaiting_admin_successful_deals_change'] = True

        elif data == 'admin_set_threshold':
            await query.edit_message_caption(
                caption=get_text(lang, "admin_set_threshold_request"),
                parse_mode="HTML",
                reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton(get_text(lang, "menu_button"), callback_data='menu')]])
            )
            context.user_data['awaiting_admin_threshold'] = True

        elif data == 'admin_set_deal_threshold':
            await query.edit_message_caption(
                caption=get_text(lang, "admin_set_deal_threshold_request"),
                parse_mode="HTML",
                reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton(get_text(lang, "menu_button"), callback_data='menu')]])
            )
            context.user_data['awaiting_admin_deal_threshold'] = True

        elif data == 'admin_manage_admins':
            keyboard = [
                [InlineKeyboardButton(get_text(lang, "admin_promote_button"), callback_data='admin_promote')],
                [InlineKeyboardButton(get_text(lang, "admin_demote_button"), callback_data='admin_demote')],
                [InlineKeyboardButton(get_text(lang, "admin_list_button"), callback_data='admin_list')],
                [InlineKeyboardButton(get_text(lang, "menu_button"), callback_data='menu')]
            ]
            await query.edit_message_caption(
                caption=get_text(lang, "admin_manage_admins_request"),
                parse_mode="HTML",
                reply_markup=InlineKeyboardMarkup(keyboard)
            )

        elif data == 'admin_broadcast':
            await query.edit_message_caption(
                caption=get_text(lang, "admin_broadcast_message"),
                parse_mode="HTML",
                reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton(get_text(lang, "menu_button"), callback_data='menu')]])
            )
            context.user_data['awaiting_admin_broadcast'] = True

        else:
            await query.edit_message_caption(
                caption=get_text(lang, "unknown_callback_error"),
                parse_mode="HTML",
                reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton(get_text(lang, "menu_button"), callback_data='menu')]])
            )

    except Exception as e:
        logger.error(f"Error in callback handler: {e}", exc_info=True)
        try:
            await query.edit_message_caption(
                caption=get_text(lang, "error_message"),
                parse_mode="HTML",
                reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton(get_text(lang, "menu_button"), callback_data='menu')]])
            )
        except Exception:
            await context.bot.send_message(
                chat_id,
                get_text(lang, "error_message"),
                parse_mode="HTML",
                reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton(get_text(lang, "menu_button"), callback_data='menu')]])
            )

async def admin_view_deals(update: Update, context: ContextTypes.DEFAULT_TYPE, page: int = 1):
    query = update.callback_query
    user_id = query.from_user.id
    lang = user_data.get(user_id, {}).get('lang', 'ru')
    
    if user_id not in ADMIN_ID:
        await query.answer("Доступ запрещен")
        return

    active_deals = {k: v for k, v in deals.items() if v.get('status') in ['active', 'confirmed']}
    
    if not active_deals:
        await query.edit_message_caption(
            caption=get_text(lang, "no_active_deals_message"),
            parse_mode="HTML",
            reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton(get_text(lang, "menu_button"), callback_data='menu')]])
        )
        return

    deals_per_page = 5
    total_pages = (len(active_deals) + deals_per_page - 1) // deals_per_page
    page = max(1, min(page, total_pages))
    
    start_idx = (page - 1) * deals_per_page
    end_idx = start_idx + deals_per_page
    page_deals = list(active_deals.items())[start_idx:end_idx]
    
    deals_list = ""
    for deal_id, deal in page_deals:
        seller_username = "Не указан"
        buyer_username = "Не указан"
        
        try:
            seller_chat = await context.bot.get_chat(deal['seller_id'])
            seller_username = seller_chat.username or "Не указан"
        except:
            pass
            
        try:
            if deal.get('buyer_id'):
                buyer_chat = await context.bot.get_chat(deal['buyer_id'])
                buyer_username = buyer_chat.username or "Не указан"
        except:
            pass
            
        deals_list += f"📝 #{deal_id} - {deal['amount']} {deal.get('payment_method', 'ton').upper()}\n"
        deals_list += f"👤 Продавец: @{seller_username}\n"
        deals_list += f"👤 Покупатель: @{buyer_username}\n"
        deals_list += f"📄 {deal['description'][:50]}...\n"
        deals_list += f"📊 Статус: {deal['status']}\n\n"
    
    keyboard = []
    if page > 1:
        keyboard.append([InlineKeyboardButton("⬅️ Назад", callback_data=f'admin_view_deals_{page-1}')])
    if page < total_pages:
        if keyboard:
            keyboard[-1].append(InlineKeyboardButton("Вперед ➡️", callback_data=f'admin_view_deals_{page+1}'))
        else:
            keyboard.append([InlineKeyboardButton("Вперед ➡️", callback_data=f'admin_view_deals_{page+1}')])
    
    keyboard.append([InlineKeyboardButton(get_text(lang, "menu_button"), callback_data='menu')])
    
    await query.edit_message_caption(
        caption=f"📋 Активные сделки (Страница {page}/{total_pages}):\n\n{deals_list}",
        parse_mode="HTML",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat_id = update.effective_chat.id
    user_id = update.effective_user.id
    message_text = update.message.text
    lang = user_data.get(user_id, {}).get('lang', 'ru')
    
    ensure_user_exists(user_id)
    
    try:
        # Обработка добавления TON кошелька
        if context.user_data.get('awaiting_ton_wallet'):
            context.user_data.pop('awaiting_ton_wallet', None)
            user_data[user_id]['ton_wallet'] = message_text
            save_user_data(user_id)
            await update.message.reply_text(
                get_text(lang, "wallet_updated", wallet_type="TON кошелек", details=message_text),
                parse_mode="HTML",
                reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton(get_text(lang, "menu_button"), callback_data='menu')]])
            )
            return

        # Обработка добавления карты
        elif context.user_data.get('awaiting_card'):
            context.user_data.pop('awaiting_card', None)
            user_data[user_id]['card_details'] = message_text
            save_user_data(user_id)
            await update.message.reply_text(
                get_text(lang, "wallet_updated", wallet_type="Карта", details=message_text),
                parse_mode="HTML",
                reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton(get_text(lang, "menu_button"), callback_data='menu')]])
            )
            return

        # Обработка создания сделки - сумма
        elif context.user_data.get('awaiting_amount'):
            try:
                amount = float(message_text)
                if amount <= 0:
                    await update.message.reply_text(
                        get_text(lang, "invalid_amount_message"),
                        parse_mode="HTML",
                        reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton(get_text(lang, "menu_button"), callback_data='menu')]])
                    )
                    return
                
                context.user_data['deal_amount'] = amount
                context.user_data.pop('awaiting_amount', None)
                context.user_data['awaiting_description'] = True
                
                await update.message.reply_text(
                    get_text(lang, "awaiting_description_message"),
                    parse_mode="HTML",
                    reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton(get_text(lang, "menu_button"), callback_data='menu')]])
                )
            except ValueError:
                await update.message.reply_text(
                    get_text(lang, "invalid_amount_message"),
                    parse_mode="HTML",
                    reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton(get_text(lang, "menu_button"), callback_data='menu')]])
                )

        # Обработка создания сделки - описание
        elif context.user_data.get('awaiting_description'):
            description = message_text
            amount = context.user_data.get('deal_amount')
            payment_method = context.user_data.get('payment_method')
            
            context.user_data.pop('awaiting_description', None)
            context.user_data.pop('deal_amount', None)
            context.user_data.pop('payment_method', None)
            
            deal_id = str(uuid.uuid4())[:8].upper()
            deals[deal_id] = {
                'amount': amount,
                'description': description,
                'seller_id': user_id,
                'buyer_id': None,
                'status': 'active',
                'payment_method': payment_method
            }
            save_deal(deal_id)
            
            bot_info = await context.bot.get_me()
            deal_link = f"https://t.me/{bot_info.username}?start={deal_id}"
            
            valute = "TON" if payment_method == "ton" else "RUB" if payment_method == "sbp" else "XTR"
            
            await update.message.reply_text(
                get_text(lang, "deal_created_message", amount=amount, valute=valute, description=description, deal_link=deal_link),
                parse_mode="HTML",
                reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton(get_text(lang, "menu_button"), callback_data='menu')]])
            )

        # Обработка сообщения в поддержку
        elif context.user_data.get('awaiting_support_message'):
            context.user_data.pop('awaiting_support_message', None)
            
            try:
                user_chat = await context.bot.get_chat(user_id)
                username = user_chat.username or "Не указан"
                full_name = user_chat.first_name or "" + " " + (user_chat.last_name or "")
                
                await context.bot.send_message(
                    ADMIN_CHAT_ID,
                    f"📞 <b>Новое сообщение в поддержку</b>\n\n"
                    f"👤 Пользователь: @{username} ({full_name}, ID: {user_id})\n"
                    f"💬 Сообщение:\n{message_text}",
                    parse_mode="HTML",
                    reply_markup=InlineKeyboardMarkup([
                        [InlineKeyboardButton(get_text(lang, "admin_reply_button"), callback_data=f'admin_reply_{user_id}')]
                    ])
                )
                
                await update.message.reply_text(
                    get_text(lang, "support_message_sent"),
                    parse_mode="HTML",
                    reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton(get_text(lang, "menu_button"), callback_data='menu')]])
                )
            except Exception as e:
                logger.error(f"Failed to send support message: {e}")
                await update.message.reply_text(
                    "🚫 Ошибка при отправке сообщения в поддержку.",
                    parse_mode="HTML",
                    reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton(get_text(lang, "menu_button"), callback_data='menu')]])
                )

        else:
            await update.message.reply_text(
                get_text(lang, "unknown_message_error"),
                parse_mode="HTML",
                reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton(get_text(lang, "menu_button"), callback_data='menu')]])
            )

    except Exception as e:
        logger.error(f"Error in message handler: {e}", exc_info=True)
        await update.message.reply_text(
            get_text(lang, "error_message"),
            parse_mode="HTML",
            reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton(get_text(lang, "menu_button"), callback_data='menu')]])
        )

def main():
    init_db()
    load_data()
    
    application = Application.builder().token(BOT_TOKEN).build()
    
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("buy", buy_command))
    application.add_handler(CallbackQueryHandler(handle_callback_query))
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    
    logger.info("Bot started")
    application.run_polling()

if __name__ == '__main__':
    main()