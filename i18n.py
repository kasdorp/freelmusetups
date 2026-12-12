"""English / Russian texts for the bot UI."""

TEXTS: dict[str, dict[str, str]] = {
    "en": {
        "choose_lang": "👋 Welcome to <b>LMU Setup Bot</b>!\n\nChoose your language:",
        "lang_saved": "✅ Language set: English",
        "main_menu": (
            "🏁 <b>Free setups for Le Mans Ultimate and iRacing</b>\n\n"
            "Pick your game below, then just tap through: car → track → setup. "
            "The file arrives in seconds.\n"
            "{version_line}\n"
            "🏎 <b>Le Mans Ultimate:</b> {n_setups} setups • {n_cars} cars • {n_tracks} tracks\n"
            "🏁 <b>iRacing:</b> {ir_setups} setups • {ir_cars} cars • {ir_tracks} tracks\n\n"
            "⭐ The bot is free. If it helps you, you can support it with Telegram Stars — button below."
        ),
        "version_line": "\n🎮 Le Mans Ultimate version: <b>{v}</b>\n",
        "btn_get": "🏎 Le Mans Ultimate setups",
        "btn_ir": "🏁 iRacing setups",
        "btn_help": "📥 How to install",
        "btn_about": "ℹ️ About",
        "btn_lang": "🌐 Language",
        "btn_back": "⬅️ Back",
        "btn_home": "🏠 Main menu",
        "choose_class": "🚗 <b>Step 1/4.</b> Choose a car class:",
        "choose_car": "🚗 <b>Step 2/4.</b> Choose your car ({cls}):",
        "choose_track": "📍 <b>Step 3/4.</b> Choose a track for <b>{car}</b>:",
        "choose_author": "👨‍🔧 <b>Step 4/4.</b> Choose a setup maker for <b>{car}</b> @ <b>{track}</b>:",
        "choose_file": (
            "📄 Setups by <b>{author}</b> — <b>{car}</b> @ <b>{track}</b>\n\n"
            "⏱ = qualifying • 🏁 = race\nTap one to download:"
        ),
        "file_caption": (
            "🏎 <b>{car}</b>\n📍 {track}\n👨‍🔧 {author}\n\n"
            "📥 Put this file into:\n<code>...\\Le Mans Ultimate\\UserData\\player\\Settings\\{track_folder}\\</code>\n"
            "then in game: Garage → Setup → load it. GL &amp; HF! 🏁\n\n"
            "🎮 My LMU overlays — t.me/simpleinputs"
        ),
        "no_setups": "😔 Nothing here yet — new setups are added regularly, check back soon!",
        "empty_library": "😔 The setup library is empty right now. Check back soon!",
        "menu_outdated": "♻️ This menu is outdated (library was updated). Here is a fresh one:",
        "install_help": (
            "📥 <b>How to install a setup</b>\n\n"
            "🏎 <b>Le Mans Ultimate</b>\n"
            "1️⃣ Download the <code>.svm</code> file from this bot\n"
            "2️⃣ Copy it to the track folder:\n"
            "<code>C:\\Program Files (x86)\\Steam\\steamapps\\common\\Le Mans Ultimate\\UserData\\player\\Settings\\&lt;Track&gt;\\</code>\n"
            "   (the bot tells you the exact track folder with every file)\n"
            "3️⃣ Launch LMU, enter a session on that track\n"
            "4️⃣ Garage → <b>Setup</b> → select the setup → <b>Load</b>\n\n"
            "💡 The folder for a track appears after you visit it once in game — "
            "or just create it yourself with exactly the same name.\n\n"
            "🏁 <b>iRacing</b>\n"
            "1️⃣ Download the <code>.sto</code> file from this bot\n"
            "2️⃣ Copy it to your car's folder:\n"
            "<code>Documents\\iRacing\\setups\\&lt;car&gt;\\</code>\n"
            "   (the bot tells you the exact folder with every file)\n"
            "3️⃣ In iRacing enter a session → <b>Garage</b> → <b>My Setups</b>\n"
            "4️⃣ Select the setup → <b>Load</b> → <b>Apply</b>\n\n"
            "💡 Can't see it? Leave the garage and come back — iRacing re-reads the folder."
        ),
        "about": (
            "ℹ️ <b>LMU Setup Bot</b>\n\n"
            "Free community setups for Le Mans Ultimate and iRacing.\n"
            "{version_line}\n"
            "🏎 <b>Le Mans Ultimate</b>\n"
            "📦 Setups: <b>{n_setups}</b>\n🚗 Cars: <b>{n_cars}</b>\n📍 Tracks: <b>{n_tracks}</b>\n"
            "👨‍🔧 Setup makers: <b>{n_authors}</b>\n\n"
            "🏁 <b>iRacing</b>\n"
            "📦 Setups: <b>{ir_setups}</b>\n🚗 Cars: <b>{ir_cars}</b>\n📍 Tracks: <b>{ir_tracks}</b>\n\n"
            "The library updates automatically — new files appear in the bot instantly.\n\n"
            "💬 Ideas, suggestions, new setups — dev: @unjsxx128"
        ),
        "btn_contact": "💬 Message the developer",
        "newsetups_header": "🆕 <b>New/updated setups added!</b>",
        "newsetups_more": "…and {n} more",
        "newsetups_new_title": "🆕 <b>New:</b>",
        "newsetups_upd_title": "🔄 <b>Updated:</b>",
        "newsetups_footer": "\nGrab them via /menu 🏁",
        "btn_schedule": "📅 LMU races this week",
        "schedule_header": "📅 <b>This week in LMU — online races</b>",
        "difficulty_beginner": "Beginner",
        "difficulty_intermediate": "Intermediate",
        "difficulty_advanced": "Advanced",
        "schedule_weekly": "📆 Weekly Race",
        "schedule_special": "🎉 Special Event",
        "schedule_classes": "Classes",
        "schedule_footer": "Source: lmuschedule.com",
        "schedule_unavailable": "⚠️ Couldn't load the schedule right now — try again in a bit.",
        "subscribe_required": (
            "I'm building my own LMU overlays — SimpleInputs. Free during beta — "
            "subscribe and follow the updates: t.me/simpleinputs. Hope to hear from you."
        ),
        "btn_subscribe": "📡 Subscribe to the channel",
        "btn_check_sub": "✅ I've subscribed",
        "sub_still_missing": "⚠️ Still not seeing a subscription — try again after subscribing.",
        "btn_donate": "⭐ Support the bot",
        "donate_text": (
            "⭐ <b>Support the developer</b>\n\n"
            "The bot is free. If it helped you, you can support it with Telegram Stars. "
            "Choose an amount:"
        ),
        "donate_title": "Donation ⭐{n}",
        "donate_desc": "Thank you for supporting LMU Setup Bot!",
        "donate_thanks": "💛 Thank you for the support! Received ⭐{n}.",
        "backup_bot": (
            "🛟 Backup bot: @freelmusetups2bot — if this bot gets blocked, that one takes over. "
            "It isn't running right now, since there's no need for it yet."
        ),
        # ---- iRacing ----
        "ir_title": "🏁 <b>iRacing setups</b>",
        "ir_choose_cat": "What do you drive? Choose a car type:",
        "ir_choose_car": "🚗 Choose your car:",
        "ir_choose_track": "📍 Choose a track:",
        "ir_choose_when": (
            "📅 Choose a season week. <b>The newest is at the top — take that one if unsure.</b>\n"
            "🏆 = setups for special events."
        ),
        "ir_choose_author": "👨‍🔧 Choose who made the setup. All are good — try any:",
        "ir_choose_file": (
            "📄 Tap a setup to download it.\n\n"
            "⏱ <b>Qualifying</b> — one or two fast laps\n"
            "🏁 <b>Race</b> — a normal race\n"
            "🔋 <b>Long race</b> — endurance, lots of fuel\n"
            "🌧 <b>Wet</b> — only when it rains\n\n"
            "⚡ fast = quickest, but harder to drive\n"
            "🛡 stable = a bit slower, much easier\n\n"
            "💡 <b>New to it? Take “🏁 Race · 🛡 stable”.</b>"
        ),
        "ir_choose_file_oval": (
            "📄 Tap a setup to download it.\n\n"
            "⏱ <b>Qualifying</b> — one or two fast laps\n"
            "🏁 <b>Race</b> — comes in three versions:\n"
            "⚖️ balanced = start with this one\n"
            "↩️ looser = turns in more, if the car won't turn\n"
            "🧱 tighter = holds the rear, if the car keeps spinning"
        ),
        "ir_extra_hint": (
            "🔎 In brackets: which race series it is for (IMSA, GT Sprint) or which version "
            "(v2 is newer than v1). Same name without brackets = the usual one."
        ),
        "ir_season": "Season {season} {year}",
        "ir_week": "Season {season} {year} · week {week}",
        "ir_kind_Q": "⏱ Qualifying",
        "ir_kind_R": "🏁 Race",
        "ir_kind_E": "🔋 Long race",
        "ir_wet": "Wet",
        "ir_wet_Q": "🌧 Wet qualifying",
        "ir_wet_R": "🌧 Wet race",
        "ir_wet_E": "🌧 Wet long race",
        "ir_fast": "⚡ fast",
        "ir_safe": "🛡 stable",
        "ir_oval_loose": "↩️ looser",
        "ir_oval_tight": "🧱 tighter",
        "ir_oval_balanced": "⚖️ balanced",
        "ir_caption": (
            "🏁 <b>iRacing</b>\n🚗 <b>{car}</b>\n📍 {track}\n{when}\n👨‍🔧 {author}\n{kind}\n"
            "📥 Put this file into:\n<code>Documents\\iRacing\\setups\\{folder}\\</code>\n"
            "then in game: Garage → My Setups → select it → Load. GL &amp; HF! 🏁"
        ),
        "newsetups_ir_first": (
            "🏁 <b>iRacing is here!</b>\nThe bot now has {n} free iRacing setups: "
            "{cars} cars, {tracks} tracks. GT3, GTP, GT4, MX-5, Formula, NASCAR and more."
        ),
        "newsetups_ir": "🏁 <b>iRacing:</b> {n} new setups",
        "newsetups_ir_line": "{when} — {cars} cars",
    },
    "ru": {
        "choose_lang": "👋 Добро пожаловать в <b>LMU Setup Bot</b>!\n\nВыберите язык:",
        "lang_saved": "✅ Язык выбран: Русский",
        "main_menu": (
            "🏁 <b>Бесплатные сетапы для Le Mans Ultimate и iRacing</b>\n\n"
            "Выбери свою игру ниже, а дальше просто нажимай: машина → трасса → сетап. "
            "Файл придёт за секунды.\n"
            "{version_line}\n"
            "🏎 <b>Le Mans Ultimate:</b> сетапов {n_setups} • машин {n_cars} • трасс {n_tracks}\n"
            "🏁 <b>iRacing:</b> сетапов {ir_setups} • машин {ir_cars} • трасс {ir_tracks}\n\n"
            "⭐ Бот бесплатный. Если он тебе помогает — поддержи его звёздами Telegram, кнопка ниже."
        ),
        "version_line": "\n🎮 Версия Le Mans Ultimate: <b>{v}</b>\n",
        "btn_get": "🏎 Сетапы Le Mans Ultimate",
        "btn_ir": "🏁 Сетапы iRacing",
        "btn_help": "📥 Как установить",
        "btn_about": "ℹ️ О боте",
        "btn_lang": "🌐 Язык",
        "btn_back": "⬅️ Назад",
        "btn_home": "🏠 Главное меню",
        "choose_class": "🚗 <b>Шаг 1/4.</b> Выберите класс машины:",
        "choose_car": "🚗 <b>Шаг 2/4.</b> Выберите машину ({cls}):",
        "choose_track": "📍 <b>Шаг 3/4.</b> Выберите трассу для <b>{car}</b>:",
        "choose_author": "👨‍🔧 <b>Шаг 4/4.</b> Выберите автора сетапа — <b>{car}</b> @ <b>{track}</b>:",
        "choose_file": (
            "📄 Сетапы от <b>{author}</b> — <b>{car}</b> @ <b>{track}</b>\n\n"
            "⏱ = квалификация • 🏁 = гонка\nНажмите, чтобы скачать:"
        ),
        "file_caption": (
            "🏎 <b>{car}</b>\n📍 {track}\n👨‍🔧 {author}\n\n"
            "📥 Положите файл в папку:\n<code>...\\Le Mans Ultimate\\UserData\\player\\Settings\\{track_folder}\\</code>\n"
            "затем в игре: Гараж → Настройки (Setup) → загрузить. Удачи на трассе! 🏁\n\n"
            "🎮 Мои оверлеи для LMU — t.me/simpleinputs"
        ),
        "no_setups": "😔 Тут пока пусто — новые сетапы добавляются регулярно, загляните позже!",
        "empty_library": "😔 Библиотека сетапов пока пуста. Загляните позже!",
        "menu_outdated": "♻️ Это меню устарело (библиотека обновилась). Вот свежее:",
        "install_help": (
            "📥 <b>Как установить сетап</b>\n\n"
            "🏎 <b>Le Mans Ultimate</b>\n"
            "1️⃣ Скачайте файл <code>.svm</code> из этого бота\n"
            "2️⃣ Скопируйте его в папку трассы:\n"
            "<code>C:\\Program Files (x86)\\Steam\\steamapps\\common\\Le Mans Ultimate\\UserData\\player\\Settings\\&lt;Трасса&gt;\\</code>\n"
            "   (точное имя папки бот присылает вместе с каждым файлом)\n"
            "3️⃣ Запустите LMU и зайдите в сессию на этой трассе\n"
            "4️⃣ Гараж → <b>Setup</b> → выберите сетап → <b>Load</b>\n\n"
            "💡 Папка трассы появляется после первого захода на неё в игре — "
            "или просто создайте её вручную с точно таким же названием.\n\n"
            "🏁 <b>iRacing</b>\n"
            "1️⃣ Скачайте файл <code>.sto</code> из этого бота\n"
            "2️⃣ Скопируйте его в папку своей машины:\n"
            "<code>Документы\\iRacing\\setups\\&lt;машина&gt;\\</code>\n"
            "   (точное имя папки бот присылает вместе с каждым файлом)\n"
            "3️⃣ В iRacing зайдите в сессию → <b>Garage</b> → <b>My Setups</b>\n"
            "4️⃣ Выберите сетап → <b>Load</b> → <b>Apply</b>\n\n"
            "💡 Не видно файла? Выйдите из гаража и зайдите снова — iRacing перечитает папку."
        ),
        "about": (
            "ℹ️ <b>LMU Setup Bot</b>\n\n"
            "Бесплатные сетапы сообщества для Le Mans Ultimate и iRacing.\n"
            "{version_line}\n"
            "🏎 <b>Le Mans Ultimate</b>\n"
            "📦 Сетапов: <b>{n_setups}</b>\n🚗 Машин: <b>{n_cars}</b>\n📍 Трасс: <b>{n_tracks}</b>\n"
            "👨‍🔧 Авторов: <b>{n_authors}</b>\n\n"
            "🏁 <b>iRacing</b>\n"
            "📦 Сетапов: <b>{ir_setups}</b>\n🚗 Машин: <b>{ir_cars}</b>\n📍 Трасс: <b>{ir_tracks}</b>\n\n"
            "Библиотека обновляется автоматически — новые файлы появляются в боте мгновенно.\n\n"
            "💬 Идеи, предложения, новые сетапы — dev: @unjsxx128"
        ),
        "btn_contact": "💬 Написать разработчику",
        "newsetups_header": "🆕 <b>Добавлены/обновлены новые сетапы!</b>",
        "newsetups_more": "…и ещё {n}",
        "newsetups_new_title": "🆕 <b>Новые:</b>",
        "newsetups_upd_title": "🔄 <b>Обновлены:</b>",
        "newsetups_footer": "\nЗабрать можно через /menu 🏁",
        "btn_schedule": "📅 Гонки LMU на этой неделе",
        "schedule_header": "📅 <b>Эта неделя в LMU — онлайн-гонки</b>",
        "difficulty_beginner": "Новичок",
        "difficulty_intermediate": "Средний",
        "difficulty_advanced": "Продвинутый",
        "schedule_weekly": "📆 Недельная гонка",
        "schedule_special": "🎉 Специальное событие",
        "schedule_classes": "Классы",
        "schedule_footer": "Источник: lmuschedule.com",
        "schedule_unavailable": "⚠️ Не удалось загрузить расписание — попробуйте чуть позже.",
        "subscribe_required": (
            "Я создаю свои оверлеи для LMU - SimpleInputs. В период беты - абсолютно бесплатно, "
            "подписывайтесь и следите за обновлениями - t.me/simpleinputs. Надеюсь на ваш отклик."
        ),
        "btn_subscribe": "📡 Подписаться на канал",
        "btn_check_sub": "✅ Я подписался",
        "sub_still_missing": "⚠️ Подписка пока не видна — попробуйте ещё раз после подписки.",
        "btn_donate": "⭐ Поддержать бота",
        "donate_text": (
            "⭐ <b>Поддержать разработчика</b>\n\n"
            "Бот бесплатный. Если он помог — можно поддержать звёздами Telegram. "
            "Выберите сумму:"
        ),
        "donate_title": "Донат ⭐{n}",
        "donate_desc": "Спасибо за поддержку LMU Setup Bot!",
        "donate_thanks": "💛 Спасибо за поддержку! Получено ⭐{n}.",
        "backup_bot": (
            "🛟 Запасной бот: @freelmusetups2bot — в случае блокировки этого бота работу на себя "
            "возьмёт он. На данный момент он не работает, поскольку ситуация того не требует."
        ),
        # ---- iRacing ----
        "ir_title": "🏁 <b>Сетапы iRacing</b>",
        "ir_choose_cat": "На чём ездишь? Выбери тип машины:",
        "ir_choose_car": "🚗 Выбери машину:",
        "ir_choose_track": "📍 Выбери трассу:",
        "ir_choose_when": (
            "📅 Выбери неделю сезона. <b>Сверху самая свежая — если не уверен, бери её.</b>\n"
            "🏆 = сетапы для особых гонок."
        ),
        "ir_choose_author": "👨‍🔧 Выбери автора сетапа. Все хорошие — попробуй любого:",
        "ir_choose_file": (
            "📄 Нажми на сетап, чтобы скачать.\n\n"
            "⏱ <b>Квалификация</b> — один-два быстрых круга\n"
            "🏁 <b>Гонка</b> — обычная гонка\n"
            "🔋 <b>Длинная гонка</b> — на выносливость, много топлива\n"
            "🌧 <b>Дождь</b> — только для мокрой трассы\n\n"
            "⚡ быстрый = самый быстрый, но управлять труднее\n"
            "🛡 стабильный = чуть медленнее, зато намного проще\n\n"
            "💡 <b>Новичок? Бери «🏁 Гонка · 🛡 стабильный».</b>"
        ),
        "ir_choose_file_oval": (
            "📄 Нажми на сетап, чтобы скачать.\n\n"
            "⏱ <b>Квалификация</b> — один-два быстрых круга\n"
            "🏁 <b>Гонка</b> — есть три варианта:\n"
            "⚖️ сбалансированный = начни с него\n"
            "↩️ поворотливее = если машина не хочет поворачивать\n"
            "🧱 устойчивее = если машину разворачивает"
        ),
        "ir_extra_hint": (
            "🔎 В скобках — для какой серии гонок сетап (IMSA, GT Sprint) или какая это версия "
            "(v2 новее, чем v1). Без скобок — обычный вариант."
        ),
        "ir_season": "Сезон {season} {year}",
        "ir_week": "Сезон {season} {year} · неделя {week}",
        "ir_kind_Q": "⏱ Квалификация",
        "ir_kind_R": "🏁 Гонка",
        "ir_kind_E": "🔋 Длинная гонка",
        "ir_wet": "Дождь",
        "ir_wet_Q": "🌧 Квалификация в дождь",
        "ir_wet_R": "🌧 Гонка в дождь",
        "ir_wet_E": "🌧 Длинная гонка в дождь",
        "ir_fast": "⚡ быстрый",
        "ir_safe": "🛡 стабильный",
        "ir_oval_loose": "↩️ поворотливее",
        "ir_oval_tight": "🧱 устойчивее",
        "ir_oval_balanced": "⚖️ сбалансированный",
        "ir_caption": (
            "🏁 <b>iRacing</b>\n🚗 <b>{car}</b>\n📍 {track}\n{when}\n👨‍🔧 {author}\n{kind}\n"
            "📥 Положи файл в папку:\n<code>Документы\\iRacing\\setups\\{folder}\\</code>\n"
            "затем в игре: Garage → My Setups → выбери его → Load. Удачи на трассе! 🏁"
        ),
        "newsetups_ir_first": (
            "🏁 <b>Теперь и iRacing!</b>\nВ боте появились бесплатные сетапы для iRacing: {n} шт., "
            "машин — {cars}, трасс — {tracks}. GT3, GTP, GT4, MX-5, формулы, NASCAR и другие."
        ),
        "newsetups_ir": "🏁 <b>iRacing:</b> новых сетапов — {n}",
        "newsetups_ir_line": "{when} — машин: {cars}",
    },
}


def t(lang: str, key: str, **kwargs) -> str:
    lang = lang if lang in TEXTS else "en"
    text = TEXTS[lang].get(key) or TEXTS["en"].get(key, key)
    return text.format(**kwargs) if kwargs else text
