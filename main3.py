import json, os ,sys

from pyrogram import Client, filters
import config, datetime, random
import keyboards3

bot = Client(
    api_id=config.API_ID,
    api_hash=config.API_HASH,
    bot_token=config.BOT_TOKEN,
    name="Newbot"
)
def button_filter(button):
    async def func(_, __, msg):
        return msg.text == button.text
    return filters.create(func, 'ButtonFilter', button=button)



@bot.on_message(filters.command("start"))
async def start(bot, message):
    await message.reply('Добро пожаловать!',
                        reply_markup = keyboards3.kb_main)
    if not os.path.exists("users.json"):
        with open("users.json", "w") as file:
            json.dump({}, file)

        # читаем файл
    with open("users.json", "r") as file:
        users = json.load(file)

        # добавляем пользователя
    if str(message.from_user.id) not in users:
        users[str(message.from_user.id)] = 100

        with open("users.json", "w") as file:
            json.dump(users, file, indent=4)


@bot.on_message(filters.command("info") | button_filter(keyboards3.btn_info))
async def info(bot, message):
    await message.reply('Привет! Тут описание что может этот бот и список команд')



@bot.on_message(filters.command("profile") | button_filter(keyboards3.btn_profile))
async def profile(bot, message):
     await message.reply('Здесь профиль')

@bot.on_message(filters.command("time") | button_filter(keyboards3.btn_time))
async def time(bot, message):
    await message.reply(f'Текущие дата и время: {datetime.datetime.now()}')


@bot.on_message(filters.command("games") | button_filter(keyboards3.btn_games))
async def games(bot, message):
    await message.reply('Выбери игру', reply_markup=keyboards3.kb_games)


@bot.on_message(filters.command("game") | button_filter(keyboards3.btn_rps))
async def game(bot, message):
    await message.reply('Твой ход', reply_markup=keyboards3.kb_rps)
    with open ("users.json", "r") as file:
        users = json.load(file)
    if users[str(message.from_user.id)] >= 10:
        await message.reply("Твой ход", reply_markup=keyboards3.kb_rps)
    else:
        await message.reply("Не хватает средств. На твоём счету {users[str(message.from_user.id)]}. Минимальная сумма для игры - 10")

@bot.on_message(button_filter(keyboards3.btn_rock) | button_filter(keyboards3.btn_scissors) | button_filter(keyboards3.btn_paper))
async def choice_rps(bot, message):

    with open("users.json", "r") as file:
        users = json.load(file)
    rock = keyboards3.btn_rock.text
    scissors = keyboards3.btn_scissors.text
    paper = keyboards3.btn_paper.text
    user = message.text
    pc = random.choice([rock, scissors, paper])
    if user == pc:
        await message.reply('Ничья')
    elif ((user == rock and pc == scissors) or (user == scissors and pc == paper) or (user == paper and pc == rock)):
        await message.reply(f'Ты выиграл. Бот выбрал {pc}', reply_markup=keyboards3.kb_games)
    else:
        await message.reply(f'Ты проиграл. Бот выбрал {pc}', reply_markup=keyboards3.kb_games)

    with open("users.json", "w") as file:
        json.dump(users, file)


@bot.on_message(filters.command("quest") | button_filter(keyboards3.btn_quest))
async def kvest(bot, message):
     await message.reply_text('Хотите ли вы отправиться в увлекательное путешествие полное приключений и загадок?', reply_markup=keyboards3.inline_kb_start_quest)



@bot.on_message(filters.command("back") | button_filter(keyboards3.btn_back))
async def back(bot, message):
    await message.reply('Возврат в главное меню', reply_markup=keyboards3.kb_main)

@bot.on_callback_query()
async def handle_query(bot, query):
    await query.message.delete()
    if query.data == 'start_quest':
        await bot.answer_callback_query(query.id, text="Добро пожаловать в квест под названием Поиски Затерянного сокровища!", show_alert=True)
        await query.message.reply_text('Ты стоишь перед двумя дверьми. Какую ты выберешь', reply_markup=keyboards3.inline_kb_choice_door)


    elif query.data == 'left_door':
        await query.message.reply_text('Ты входишь в комнату и видишь злого дракона! У тебя есть два варианта действий:',
                                       reply_markup=keyboards3.inline_kb_left_door)

    elif query.data == 'right_door':
        await query.message.reply_text('Ты входишь в комнату, наполненную сокровищами! Тебе нужно выбрать только одно сокровище:',
            reply_markup=keyboards3.inline_kb_right_door)

    elif query.data == 'dragon':
        await bot.answer_callback_query(query.id, text=
            'Ты сражаешься с драконом, но он оказывается слишком сильным.Ты погибаешь',
            show_alert=True)

    elif query.data == 'run':
        await bot.answer_callback_query(query.id, text=
        'Ты пытаешься убежать, но дракон догоняет тебя и съедает',
                                        show_alert=True)

    elif query.data == 'gold_crown':

        await bot.answer_callback_query(query.id, text=
        'Ты берешь золотую корону и выходишь из комнаты. Поздравляю! Ты выиграл игру',
                                        show_alert=True)

    elif query.data == 'silver_dagger':
        await bot.answer_callback_query(query.id, text=
        'Ты берешь серебрянный кинжал и выходишь из комнаты. К сожалению, кинжал ничего не стоит',
                                        show_alert=True)

    elif query.data == 'old_book':
        await bot.answer_callback_query(query.id, text=
        'Ты берешь старую книгу и выходишь из комнаты. Книга оказывается магической! Ты открываешь страницу и исчезаешь',
                                        show_alert=True)

bot.run()