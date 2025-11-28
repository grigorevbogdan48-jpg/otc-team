MESSAGES = {
    'ru': {
        'start_message':
        "<b>Добро пожаловать в ELF OTC – надежный P2P-гарант</b>\n\n"
        "<b>💼 Покупайте и продавайте всё, что угодно – безопасно!</b>\n"
        "От Telegram-подарков и NFT до токенов и фиата – сделки проходят легко и без риска.\n\n"
        "🔹 Удобное управление кошельками\n"
        "🔹 Реферальная система\n\n"
        "<b>📖 Как пользоваться?</b>\n"
        "Ознакомьтесь с инструкцией — https://t.me/OTC_instructions\n\n"
        "Выберите нужный раздел ниже:",
        'add_wallet_button': '🪙 Добавить/изменить кошелёк',
        'create_deal_button': '📝 Создать сделку',
        'deposit_button': '💰 Пополнить баланс',
        'withdraw_button': '💸 Вывести баланс',
        'balance_button': '📊 Баланс',
        'referral_button': '🤝 Рефералка',
        'change_lang_button': '🌐 Язык',
        'admin_seller_sent_notification': '🔔 Продавец @{seller_username} подтвердил отправку менеджеру по сделке #{deal_id}. Ожидается подтверждение получения от покупателя (ID: {buyer_id}). Сумма: {amount} {valute}.',
        'support_button': '📞 Тех-Поддержка',
        'menu_button': '🏠 В главное меню',
        'admin_reply_button': 'Ответить пользователю',
        'admin_reply_message': '📞 Ответ от тех-поддержки:\n\n{message}',
        'admin_reply_message_sent': 'Сообщение пользователю отправлено.',
        'support_message_sent': 'Сообщение отправлено в тех-поддержку.',
        'broadcast_sent': 'Рассылка успешно отправлена.',
        'admin_balance_changed_message': 'Баланс пользователя {user_id} изменен на {amount} {valute}.',
        'balance_updated_message': 'Ваш баланс обновлен: {amount} {valute}.',
        'admin_successful_deals_changed_message': 'Количество успешных сделок пользователя {user_id} установлено в {count}.',
        'successful_deals_updated_message': 'Количество ваших успешных сделок обновлено: {count}.',
        'admin_threshold_changed_message': 'Порог вывода для пользователя {user_id} ({valute}) установлен в {threshold}.',
        'threshold_updated_message': 'Порог вывода для {currency} установлен на {threshold}.',
        'admin_deal_threshold_changed_message': 'Порог успешных сделок установлен в {threshold}.',
        'admin_promoted_success': 'Пользователь {user_id} назначен администратором.',
        'admin_promoted_message': 'Вы назначены администратором.',
        'admin_demoted_success': 'Пользователь {user_id} лишен прав администратора.',
        'admin_demoted_message': 'Вы лишены прав администратора.',
        'admin_reply_sent': 'Ответ отправлен пользователю {user_id}.',
        'invalid_page_number': 'Неверный номер страницы. Введите положительное число.',
        'admin_promote_super_admin_error': 'Нельзя назначить суперадминистратора повторно.',
        'admin_demote_super_admin_error': 'Нельзя снять права с суперадминистратора.',
        'admin_demote_not_admin': 'Пользователь не является администратором.',
        'seller_payment_confirmation_message': 'Покупатель оплатил сделку #{deal_id}. Отправьте подарок менеджеру @tritophia.',
        'admin_reply_no_user': 'Пользователь для ответа не найден.',
        'admin_reply_error': 'Ошибка при отправке ответа пользователю.',
        'wallet_menu_message': 'Выберите тип кошелька для добавления:',
        'add_ton_wallet_button': '➕ Добавить TON-кошелек',
        'add_card_button': '➕ Добавить карту (СБП)',
        'not_specified_wallet': 'Не указан',
        'not_specified_card': 'Не указана',
        'add_ton_wallet_message': '💳 Ваш текущий TON-кошелек: <code>{current_wallet}</code>\n\nВведите новый адрес TON-кошелька или вернитесь в меню:',
        'add_card_message': '💳 Ваша текущая карта: <code>{current_card}</code>\n\nВведите новые реквизиты карты (СБП) или вернитесь в меню:',
        'wallet_updated': '✅ {wallet_type} успешно обновлен: <code>{details}</code>',
        'no_requisites_message': '🚫 У вас не указаны реквизиты для получения платежей. Пожалуйста, добавьте кошелек или карту.',
        'choose_payment_method_message': '💰 Выберите метод получения оплаты:',
        'payment_ton_button': '💎 TON',
        'payment_sbp_button': '💳 Карта РФ',
        'payment_stars_button': '⭐ Звезды',
        'create_deal_message': 'Введите сумму сделки в {valute}:\n\nПример: <code>1.5</code>',
        'invalid_amount_message': '🚫 Сумма должна быть числом больше 0, а также не содержать буквенные символы, только цифры.',
        'buyer_confirm_received_notification': '✅ Покупатель (ID: {buyer_id}) подтвердил получение товара по сделке #{deal_id}. Сделка завершена.',
        'awaiting_description_message': 'Введите описание сделки:\n\nПример: <code>Кепочка и Мила</code>',
        'admin_buyer_received_notification': '✅ Покупатель (ID: {buyer_id}) подтвердил получение по сделке #{deal_id}. Продавец: @{seller_username}. Сумма: {amount} {valute}. Сделка завершена.',
        'deal_created_message': '✅ Сделка создана!\n\nСумма: {amount} {valute}\nОписание: {description}\n\nСсылка на сделку: {deal_link}',
        'deal_info_ton_message': (
            "💳 Информация о сделке #{deal_id}\n"
            "👤 Вы покупатель в сделке.\n"
            "📌 Продавец: @{seller_username}\n"
            "• Успешные сделки: {successful_deals}\n"
            "• Вы покупаете: {description}\n"
            "🏦 Адрес для оплаты (TON): <code>{wallet}</code>\n"
            "💰 Сумма к оплате: {amount} TON\n"
            "📝 Комментарий к платежу (мемо): <code>{deal_id}</code>\n"
            "⚠️ Убедитесь в правильности данных перед оплатой. Комментарий (мемо) обязателен!\n"
            "После оплаты ожидайте подтверждения администратором."
        ),
        'deal_info_sbp_message': (
            "💳 Информация о сделке #{deal_id}\n"
            "👤 Вы покупатель в сделке.\n"
            "📌 Продавец: @{seller_username}\n"
            "• Успешные сделки: {successful_deals}\n"
            "• Вы покупаете: {description}\n"
            "🏦 Адрес для оплаты: <code>{card}</code>\n"
            "💰 Сумма к оплате: {amount} RUB\n"
            "📝 Комментарий к платежу (мемо): <code>{deal_id}</code>\n"
            "⚠️ Убедитесь в правильности данных перед оплатой. Комментарий (мемо) обязателен!\n"
            "После оплаты ожидайте подтверждения администратором."
        ),
        'deal_info_stars_message': (
            "💳 Информация о сделке #{deal_id}\n"
            "👤 Вы покупатель в сделке.\n"
            "📌 Продавец: @{seller_username}\n"
            "• Успешные сделки: {successful_deals}\n"
            "• Вы покупаете: {description}\n"
            "🏦 Команда для оплаты (Звезды): <code>{command}</code>\n"
            "💰 Сумма к оплате: {amount} XTR\n"
            "📝 Комментарий к платежу (мемо): <code>{deal_id}</code>\n"
            "⚠️ Убедитесь в правильности данных перед оплатой. Комментарий (мемо) обязателен!\n"
            "После оплаты ожидайте подтверждения администратором."
        ),
        'pay_from_balance_button': '💰 Оплатить с баланса',
        'seller_notification_message': '🔔 Новый покупатель для сделки #{deal_id}!\nПокупатель: @{buyer_username} ({successful_deals} успешных сделок)',
        'payment_confirmed_message': '✅ Оплата по сделке #{deal_id} подтверждена! Ожидайте, пока продавец отправит товар менеджеру.',
        'payment_confirmed_seller_message': '✅ Оплата по сделке #{deal_id} получена!\nОписание: {description}\nПокупатель: @{buyer_username}\n\n⚠️ Отправьте подарок менеджеру @tritophia, а не покупателю!',
        'seller_confirm_sent_button': '✅ Я отправил подарок менеджеру',
        'seller_confirm_sent_message': '✅ Вы подтвердили отправку подарка менеджеру по сделке #{deal_id}. Ожидайте подтверждения получения от покупателя.',
        'seller_confirm_sent_notification': '🔔 Продавец (@{seller_username}) подтвердил отправку подарка менеджеру по сделке #{deal_id}. Пожалуйста, подтвердите получение товара/услуги.',
        'buyer_confirm_received_button': '✅ Подтвердить получение',
        'buyer_confirm_received_message': '✅ Вы подтвердили получение по сделке #{deal_id}. Сделка завершена!',
        'insufficient_balance_message': '🚫 Недостаточно средств на балансе. Требуется: {amount} {valute}, доступно: {balance} {valute}.',
        'deposit_amount_request': 'Введите сумму пополнения в {valute}:\n\n{deposit_info}',
        'deposit_amount_request_ton': 'Введите сумму пополнения в TON:\n\nАдрес для пополнения:\n<code>{ton_address}</code>',
        'deposit_amount_request_rub': 'Введите сумму пополнения в RUB:\n\nРеквизиты для пополнения (СБП):\n<code>{sbp_card}</code>',
        'deposit_amount_request_stars': 'Введите сумму пополнения в XTR:\n\nСледуйте инструкциям для пополнения через Telegram Stars.',
        'choose_deposit_currency': 'Выберите валюту для пополнения:',
        'invalid_deposit_amount_message': '🚫 Сумма пополнения должна быть числом больше 0.',
        'deposit_screenshot_request': '📸 Пожалуйста, отправьте скриншот перевода.',
        'deposit_screenshot_invalid': '🚫 Пожалуйста, отправьте фотографию (скриншот).',
        'deposit_screenshot_received': '✅ Скриншот получен и отправлен на проверку. Ожидайте подтверждения.',
        'deposit_confirmed_message': '✅ Пополнение на {amount} {valute} подтверждено!',
        'deposit_rejected_message': '🚫 Пополнение отклонено администратором.',
        'withdraw_amount_request': 'Выберите валюту для вывода:',
        'admin_payment_confirmation_message': 'Оплата по сделке #{deal_id} подтверждена.\nПродавец: @{seller_username}\nПокупатель: @{buyer_username}\nСумма: {amount} {valute}',
        'withdraw_amount_input': 'Введите сумму для вывода в {valute}:',
        'invalid_withdraw_amount_message': '🚫 Сумма вывода должна быть числом больше 0.',
        'withdraw_below_threshold_message': '🚫 Сумма вывода меньше минимального порога ({threshold} {valute}).',
        'withdraw_successful_deals_threshold_message': '🚫 Для вывода необходимо минимум {threshold} успешных сделок. У вас {successful_deals} сделок.',
        'withdraw_requisites_request': 'Введите {requisite_type} для вывода:',
        'withdraw_request_successful': '✅ Запрос на вывод отправлен на проверку администратору.',
        'withdraw_confirmed_message': '✅ Вывод на {amount} {valute} подтвержден!',
        'withdraw_rejected_message': '🚫 Запрос на вывод отклонен администратором.',
        'balance_message': '💰 Ваш баланс:\nТон: {ton}\nРубли: {rub}\nЗвезды: {stars}',
        'balance_menu_message': 'Ваш баланс и опции:',
        'support_message_request': '📞 Напишите ваше сообщение для тех-поддержки:',
        'support_message_sent': '✅ Ваше сообщение отправлено в тех-поддержку.',
        'support_response_message': '📞 Ответ тех-поддержки:\n\n{response}',
        'admin_panel_message': '🔧 Админ-панель:',
        'admin_broadcast_button': '📢 Рассылка',
        'admin_view_deals_button': '📋 Просмотр сделок',
        'admin_change_balance_button': '💰 Изменить баланс',
        'admin_change_successful_deals_button': '🏆 Изменить успешные сделки',
        'admin_change_valute_button': '💱 Изменить валюту',
        'admin_manage_admins_button': '👮 Управление админами',
        'admin_set_threshold_button': '🔧 Установить порог вывода',
        'admin_set_deal_threshold_button': '🏆 Установить порог сделок',
        'admin_list_button': '📜 Список админов',
        'admin_broadcast_message': 'Введите текст для рассылки всем пользователям:',
        'broadcast_success_message': '✅ Рассылка выполнена!\nУспешно: {success_count}\nНе отправлено: {fail_count}',
        'admin_view_deals_message': '📋 Активные сделки:\n{deals_list}',
        'no_active_deals_message': '🚫 Нет активных сделок.',
        'admin_view_deal_message': (
            '📝 Сделка #{deal_id}\n\n'
            'Продавец: @{seller_username} (ID: {seller_id}, {seller_successful_deals} успешных сделок)\n'
            'Покупатель: @{buyer_username} (ID: {buyer_id}, {buyer_successful_deals} успешных сделок)\n'
            'Описание: {description}\n'
            'Сумма: {amount} {valute}\n'
            'Реквизиты: {payment_details}\n'
            'Статус: {status}'
        ),
        'admin_confirm_deal_button': '✅ Подтвердить оплату',
        'admin_cancel_deal_button': '🚫 Отменить сделку',
        'admin_confirm_deal_message': '✅ Оплата по сделке #{deal_id} подтверждена!',
        'admin_cancel_deal_message': '🚫 Сделка #{deal_id} отменена.',
        'deal_cancelled_notification': '🚫 Сделка #{deal_id} была отменена администратором.',
        'admin_new_deal_notification': (
            '📝 Новая сделка #{deal_id}\n\n'
            'Продавец: @{seller_username} (ID: {seller_id})\n'
            'Покупатель: @{buyer_username} (ID: {buyer_id})\n'
            'Описание: {description}\n'
            'Сумма: {amount} {valute}'
        ),
        'admin_new_deposit_notification': (
            '📸 Новый запрос на пополнение\n\n'
            'Пользователь: @{username} ({full_name}, ID: {user_id})\n'
            'Сумма: {amount} {valute}\n\n'
            'Пожалуйста, проверьте скриншот транзакции.'
        ),
        'admin_deposit_confirmed_message': '✅ Пополнение для пользователя ID {user_id} на {amount} {valute} подтверждено.',
        'admin_deposit_rejected_message': '🚫 Пополнение для пользователя ID {user_id} отклонено.',
        'admin_withdraw_request_notification': (
            '💸 Новый запрос на вывод\n\n'
            'Пользователь: @{username} ({full_name}, ID: {user_id})\n'
            'Сумма: {amount} {currency}\n'
            'Реквизиты: <code>{requisites}</code>'
        ),
        'admin_withdraw_confirmed_message': '✅ Вывод для пользователя ID {user_id} на {amount} {valute} подтвержден.',
        'admin_withdraw_rejected_message': '🚫 Запрос на вывод для пользователя ID {user_id} отклонен.',
        'deal_status_active': 'Активна',
        'deal_status_confirmed': 'Подтверждена',
        'deal_status_sent': 'Отправлена',
        'deal_status_completed': 'Завершена',
        'deal_status_cancelled': 'Отменена',
        'deal_not_found_message': '🚫 Сделка #{deal_id} не найдена.',
        'payment_success_message': '✅ Оплата по сделке #{deal_id} на сумму {amount} {valute} успешно выполнена!',
        'payment_error_message': '🚫 Ошибка при обработке оплаты. Попробуйте снова или обратитесь в поддержку.',
        'admin_deal_confirmed_message': '✅ Сделка #{deal_id} успешно подтверждена.',
        'admin_deal_confirmation_error_message': '🚫 Не удалось подтвердить сделку. Попробуйте снова.',
        'seller_deal_completed_message': '✅ Сделка #{deal_id} завершена. Спасибо за сотрудничество!',
        'buyer_deal_completed_message': '✅ Сделка #{deal_id} завершена. Спасибо за покупку!',
        'referral_message': '🤝 Ваша реферальная ссылка:\n{referral_link}',
        'choose_lang_message': 'Выберите язык:',
        'lang_set_message': '✅ Язык изменен.',
        'unknown_callback_error': '🚫 Неизвестная команда. Пожалуйста, попробуйте еще раз или вернитесь в главное меню.',
        'contact_support_button': '📞 Связаться с поддержкой',
        'admin_reply_to_user_message': 'Введите сообщение для пользователя ID {user_id}:',
        'admin_reply_sent_message': '✅ Ответ пользователю отправлен.',
        'admin_change_balance_request': 'Введите ID пользователя и сумму (например: 12345 100 TON):',
        'admin_change_balance_success': '✅ Баланс пользователя ID {user_id} изменен: {amount} {currency}.',
        'admin_change_balance_error': '🚫 Ошибка при изменении баланса. Проверьте формат ввода.',
        'admin_change_successful_deals_request': 'Введите ID пользователя и количество успешных сделок (например: 12345 5):',
        'admin_change_successful_deals_success': '✅ Количество успешных сделок пользователя ID {user_id} изменено на {count}.',
        'admin_change_successful_deals_error': '🚫 Ошибка при изменении количества успешных сделок. Проверьте формат ввода.',
        'admin_set_threshold_request': 'Введите ID пользователя, валюту и сумму порога (например: 12345 TON 10):',
        'admin_set_threshold_success': '✅ Порог вывода для пользователя ID {user_id} ({currency}) установлен на {threshold}.',
        'admin_set_threshold_error': '🚫 Ошибка при установке порога вывода. Проверьте формат ввода.',
        'admin_set_deal_threshold_request': 'Введите минимальное количество успешных сделок для вывода (например: 3):',
        'admin_set_deal_threshold_success': '✅ Минимальное количество успешных сделок для вывода установлено на {threshold}.',
        'admin_set_deal_threshold_error': '🚫 Ошибка при установке порога успешных сделок. Введите число.',
        'admin_manage_admins_request': 'Введите ID пользователя для управления статусом администратора:',
        'admin_promote_button': '✨ Назначить админом',
        'admin_demote_button': '🚫 Разжаловать админа',
        'admin_user_promoted': '✅ Пользователь ID {user_id} назначен администратором.',
        'admin_user_demoted': '✅ Пользователь ID {user_id} разжалован из администраторов.',
        'admin_user_not_found': '🚫 Пользователь с ID {user_id} не найден.',
        'admin_self_demote_error': '🚫 Вы не можете разжаловать себя.',
        'admin_admin_list': '📜 Список администраторов:\n{admin_list}',
        'admin_add_admin_request': 'Введите ID пользователя, которого хотите назначить администратором:',
        'admin_remove_admin_request': 'Введите ID пользователя, которого хотите разжаловать из администраторов:',
        'admin_user_already_admin': '🚫 Пользователь ID {user_id} уже является администратором.',
        'admin_user_not_admin': '🚫 Пользователь ID {user_id} не является администратором.',
        'admin_deposit_confirm_button': '✅ Подтвердить',
        'admin_deposit_reject_button': '🚫 Отклонить',
        'admin_withdraw_confirm_button': '✅ Подтвердить',
        'admin_withdraw_reject_button': '🚫 Отклонить',
        'admin_deposit_notification_message': 'Получен запрос на пополнение от {username} ({user_id}) на сумму {amount} {valute}.',
        'admin_withdraw_notification_message': 'Получен запрос на вывод от {username} ({user_id}) на сумму {amount} {valute}.',
        'unknown_message_error': '🚫 Неизвестное сообщение. Пожалуйста, выберите действие из меню.',
        'error_message': '🚫 Произошла ошибка. Пожалуйста, попробуйте снова.'
    },
    'en': {
        'start_message':
        "<b>Welcome to ELF OTC – your reliable P2P guarantor</b>\n\n"
        "<b>💼 Buy and sell anything – safely!</b>\n"
        "From Telegram gifts and NFTs to tokens and fiat – transactions are easy and risk-free.\n\n"
        "🔹 Convenient wallet management\n"
        "🔹 Referral system\n\n"
        "<b>📖 How to use?</b>\n"
        "Check out the instructions — https://t.me/OTC_instructions\n\n"
        "Select the desired section below:",
        'add_wallet_button': '🪙 Add/Change Wallet',
        'create_deal_button': '📝 Create Deal',
        'deposit_button': '💰 Deposit Balance',
        'withdraw_button': '💸 Withdraw Balance',
        'balance_button': '📊 My Balance',
        'referral_button': '🤝 Referral Program',
        'change_lang_button': '🌐 Change Language',
        'support_button': '📞 Support',
        'menu_button': '🏠 Main Menu',
        'admin_seller_sent_notification': '🔔 Seller @{seller_username} confirmed sending to manager for deal #{deal_id}. Awaiting buyer (ID: {buyer_id}) receipt confirmation. Amount: {amount} {valute}.',
        'admin_reply_button': 'Reply to User',
        'admin_reply_message': '📞 Support response:\n\n{message}',
        'admin_reply_message_sent': 'Message sent to user.',
        'support_message_sent': 'Message sent to support.',
        'broadcast_sent': 'Broadcast successfully sent.',
        'admin_balance_changed_message': 'User {user_id} balance changed to {amount} {valute}.',
        'balance_updated_message': 'Your balance has been updated: {amount} {valute}.',
        'admin_successful_deals_changed_message': 'User {user_id} successful deals set to {count}.',
        'successful_deals_updated_message': 'Your successful deals count updated: {count}.',
        'admin_threshold_changed_message': 'Withdrawal threshold for user {user_id} ({valute}) set to {threshold}.',
        'threshold_updated_message': 'Withdrawal threshold for {currency} set to {threshold}.',
        'admin_deal_threshold_changed_message': 'Successful deals threshold set to {threshold}.',
        'admin_promoted_success': 'User {user_id} promoted to administrator.',
        'admin_promoted_message': 'You have been promoted to administrator.',
        'admin_demoted_success': 'User {user_id} demoted from administrator.',
        'admin_demoted_message': 'You have been demoted from administrator.',
        'admin_reply_sent': 'Response sent to user {user_id}.',
        'invalid_page_number': 'Invalid page number. Enter a positive number.',
        'admin_promote_super_admin_error': 'Cannot promote super admin again.',
        'admin_demote_super_admin_error': 'Cannot demote super admin.',
        'admin_demote_not_admin': 'User is not an administrator.',
        'seller_payment_confirmation_message': 'Buyer paid for deal #{deal_id}. Send the gift to manager @tritophia.',
        'admin_reply_no_user': 'User for reply not found.',
        'admin_reply_error': 'Error sending reply to user.',
        'wallet_menu_message': 'Select wallet type to add:',
        'add_ton_wallet_button': '➕ Add TON Wallet',
        'add_card_button': '➕ Add Card (SBP)',
        'not_specified_wallet': 'Not specified',
        'not_specified_card': 'Not specified',
        'add_ton_wallet_message': '💳 Your current TON wallet: <code>{current_wallet}</code>\n\nEnter new TON wallet address or return to menu:',
        'add_card_message': '💳 Your current card: <code>{current_card}</code>\n\nEnter new card details (SBP) or return to menu:',
        'wallet_updated': '✅ {wallet_type} successfully updated: <code>{details}</code>',
        'no_requisites_message': '🚫 You have not specified requisites for receiving payments. Please add a wallet or card.',
        'choose_payment_method_message': '💰 Choose payment method:',
        'payment_ton_button': '💎 TON',
        'payment_sbp_button': '💳 Card RU',
        'payment_stars_button': '⭐ Stars',
        'create_deal_message': 'Enter deal amount in {valute}:',
        'invalid_amount_message': '🚫 Amount must be a number greater than 0.',
        'buyer_confirm_received_notification': '✅ Buyer (ID: {buyer_id}) confirmed receipt for deal #{deal_id}. Deal completed.',
        'awaiting_description_message': 'Enter deal description:',
        'admin_buyer_received_notification': '✅ Buyer (ID: {buyer_id}) confirmed receipt for deal #{deal_id}. Seller: @{seller_username}. Amount: {amount} {valute}. Deal completed.',
        'deal_created_message': '✅ Deal created!\n\nAmount: {amount} {valute}\nDescription: {description}\n\nDeal link: {deal_link}',
        'deal_info_ton_message': (
            "💳 Deal #{deal_id} Info\n"
            "👤 You are the buyer in this deal.\n"
            "📌 Seller: @{seller_username}\n"
            "• Successful deals: {successful_deals}\n"
            "• You are buying: {description}\n"
            "🏦 Payment address (TON): <code>{wallet}</code>\n"
            "💰 Amount to pay: {amount} TON\n"
            "📝 Payment comment (memo): <code>{deal_id}</code>\n"
            "⚠️ Ensure all details are correct before paying. The memo is mandatory!\n"
            "Await admin confirmation after payment."
        ),
        'deal_info_sbp_message': (
            "💳 Deal #{deal_id} Info\n"
            "👤 You are the buyer in this deal.\n"
            "📌 Seller: @{seller_username}\n"
            "• Successful deals: {successful_deals}\n"
            "• You are buying: {description}\n"
            "🏦 Payment address (SBP): <code>{card}</code>\n"
            "💰 Amount to pay: {amount} RUB\n"
            "📝 Payment comment (memo): <code>{deal_id}</code>\n"
            "⚠️ Ensure all details are correct before paying. The memo is mandatory!\n"
            "Await admin confirmation after payment."
        ),
        'deal_info_stars_message': (
            "💳 Deal #{deal_id} Info\n"
            "👤 You are the buyer in this deal.\n"
            "📌 Seller: @{seller_username}\n"
            "• Successful deals: {successful_deals}\n"
            "• You are buying: {description}\n"
            "🏦 Payment command (Stars): <code>{command}</code>\n"
            "💰 Amount to pay: {amount} XTR\n"
            "📝 Payment comment (memo): <code>{deal_id}</code>\n"
            "⚠️ Ensure all details are correct before paying. The memo is mandatory!\n"
            "Await admin confirmation after payment."
        ),
        'pay_from_balance_button': '💰 Pay from Balance',
        'seller_notification_message': '🔔 New buyer for deal #{deal_id}!\nBuyer: @{buyer_username} ({successful_deals} successful deals)',
        'payment_confirmed_message': '✅ Payment for deal #{deal_id} confirmed! Wait for seller to send goods to manager.',
        'payment_confirmed_seller_message': '✅ Payment for deal #{deal_id} received!\nDescription: {description}\nBuyer: @{buyer_username}\n\n⚠️ Send the gift to manager @tritophia, not to the buyer!',
        'seller_confirm_sent_button': '✅ I sent gift to manager',
        'seller_confirm_sent_message': '✅ You confirmed sending gift to manager for deal #{deal_id}. Awaiting buyer\'s receipt confirmation.',
        'seller_confirm_sent_notification': '🔔 Seller (@{seller_username}) confirmed sending gift to manager for deal #{deal_id}. Please confirm receipt of goods/service.',
        'buyer_confirm_received_button': '✅ Confirm Received',
        'buyer_confirm_received_message': '✅ You confirmed receipt for deal #{deal_id}. Deal completed!',
        'insufficient_balance_message': '🚫 Insufficient balance. Required: {amount} {valute}, available: {balance} {valute}.',
        'deposit_amount_request': 'Enter deposit amount in {valute}:\n\n{deposit_info}',
        'deposit_amount_request_ton': 'Enter deposit amount in TON:\n\nDeposit address:\n<code>{ton_address}</code>',
        'deposit_amount_request_rub': 'Enter deposit amount in RUB:\n\nDeposit details (SBP):\n<code>{sbp_card}</code>',
        'deposit_amount_request_stars': 'Enter deposit amount in XTR:\n\nFollow instructions for depositing via Telegram Stars.',
        'choose_deposit_currency': 'Select currency for deposit:',
        'invalid_deposit_amount_message': '🚫 Deposit amount must be a number greater than 0.',
        'deposit_screenshot_request': '📸 Please send a screenshot of the transfer.',
        'deposit_screenshot_invalid': '🚫 Please send a photo (screenshot).',
        'deposit_screenshot_received': '✅ Screenshot received and sent for verification. Awaiting confirmation.',
        'deposit_confirmed_message': '✅ Deposit of {amount} {valute} confirmed!',
        'deposit_rejected_message': '🚫 Deposit rejected by administrator.',
        'withdraw_amount_request': 'Select currency for withdrawal:',
        'withdraw_amount_input': 'Enter amount to withdraw in {valute}:',
        'invalid_withdraw_amount_message': '🚫 Withdrawal amount must be a number greater than 0.',
        'withdraw_below_threshold_message': '🚫 Withdrawal amount is below minimum threshold ({threshold} {valute}).',
        'withdraw_successful_deals_threshold_message': '🚫 You need at least {threshold} successful deals for withdrawal. You have {successful_deals} deals.',
        'withdraw_requisites_request': 'Enter {requisite_type} for withdrawal:',
        'withdraw_request_successful': '✅ Withdrawal request sent for administrator review.',
        'withdraw_confirmed_message': '✅ Withdrawal of {amount} {valute} confirmed!',
        'withdraw_rejected_message': '🚫 Withdrawal request rejected by administrator.',
        'balance_message': '💰 Your balance:\nTon: {ton}\nRub: {rub}\nStars: {stars}',
        'balance_menu_message': 'Your balance and options:',
        'support_message_request': '📞 Write your message for support:',
        'support_message_sent': '✅ Your message sent to support.',
        'support_response_message': '📞 Support response:\n\n{response}',
        'admin_panel_message': '🔧 Admin Panel:',
        'admin_broadcast_button': '📢 Broadcast',
        'admin_view_deals_button': '📋 View Deals',
        'admin_change_balance_button': '💰 Change Balance',
        'admin_change_successful_deals_button': '🏆 Change Successful Deals',
        'admin_change_valute_button': '💱 Change Currency',
        'admin_manage_admins_button': '👮 Manage Admins',
        'admin_set_threshold_button': '🔧 Set Withdrawal Threshold',
        'admin_set_deal_threshold_button': '🏆 Set Deal Threshold',
        'admin_list_button': '📜 Admin List',
        'admin_broadcast_message': 'Enter text for broadcast to all users:',
        'broadcast_success_message': '✅ Broadcast successful!\nSuccessful: {success_count}\nFailed: {fail_count}',
        'admin_view_deals_message': '📋 Active De