from pyrogram.types import KeyboardButton, ReplyKeyboardMarkup, InlineKeyboardButton, InlineKeyboardMarkup #импортируем кнопки и emoji
from pyrogram import emoji

btn_info = KeyboardButton(f'{emoji.INFORMATION} Инфо')
btn_games = KeyboardButton(f'{emoji.VIDEO_GAME} Игры')
btn_profile = KeyboardButton(f'{emoji.PERSON} Профиль')
btn_time = KeyboardButton(f'{emoji.PERSON} Время')
kb_main = ReplyKeyboardMarkup(
    keyboard=[
                [btn_info, btn_profile],
                [btn_games, btn_time]
            ],
    resize_keyboard=True
)


btn_rps = KeyboardButton(f'{emoji.PLAY_BUTTON} Камень ножницы бумага')
btn_quest = KeyboardButton(f'{emoji.CITYSCAPE_AT_DUSK} Квест')
btn_back =  KeyboardButton(f'{emoji.BACK_ARROW} Назад')

kb_games = ReplyKeyboardMarkup(
    keyboard=[
                [btn_rps],
                [btn_quest, btn_back]
            ],
    resize_keyboard=True
)

btn_rock = KeyboardButton(f'{emoji.ROCK} Камень')
btn_scissors = KeyboardButton(f'{emoji.SCISSORS} Ножницы')
btn_paper =  KeyboardButton(f'{emoji.NOTEBOOK} Бумага')

kb_rps = ReplyKeyboardMarkup(
    keyboard=[
                [btn_rock, btn_paper, btn_scissors],
                [btn_back]
            ],
    resize_keyboard=True
)



inline_kb_choice_door = InlineKeyboardMarkup([
    [InlineKeyboardButton('Пройти квест', callback_data='start')]
    ])

inline_kb_choice_door = InlineKeyboardMarkup([
    [InlineKeyboardButton('Левая дверь', callback_data='left_door'),
     [InlineKeyboardButton('Правая дверь', callback_data='right_door')]]
    ])

inline_kb_left_door = InlineKeyboardMarkup([
    [InlineKeyboardButton('Левая дверь', callback_data='left_door'),
     [InlineKeyboardButton('Правая дверь', callback_data='right_door')]]
    ])


inline_kb_start_quest = InlineKeyboardMarkup([
    [InlineKeyboardButton('Пройти квест',
                          callback_data= 'start_quest')]
])

inline_kb_choice_door = InlineKeyboardMarkup([
    [InlineKeyboardButton(f'{emoji.LEFT_ARROW} Левая дверь', callback_data='left_door')],
    [InlineKeyboardButton(f'{emoji.RIGHT_ARROW} Правая дверь', callback_data='right_door')]
])

inline_kb_left_door = InlineKeyboardMarkup([
    [InlineKeyboardButton(f'{emoji.DRAGON} Сражаться с драконом', callback_data='dragon')],
    [InlineKeyboardButton(f'{emoji.RUNNING_SHOE}Убежать', callback_data='run')]
])

inline_kb_right_door = InlineKeyboardMarkup([
    [InlineKeyboardButton(f'{emoji.CROWN}Золотая корона', callback_data='gold_crown')],
    [InlineKeyboardButton(f'{emoji.DAGGER}Серебрянный кинжал', callback_data='silver_dagger')],
    [InlineKeyboardButton(f'{emoji.OPEN_BOOK}Старая книга', callback_data='old_book')]
])