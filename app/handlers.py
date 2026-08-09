import os
import re
import logging
from random import choice

from aiogram import F, Router
from aiogram.filters import Command, CommandStart
from aiogram.types import Message, FSInputFile
from aiogram.filters.command import CommandObject

from app.downloader import download_video
from app.qr_generator import generate_qr


router = Router()

URL_PATTERN = re.compile(
    r'https?://(?:www\.|vm\.|vt\.)?'
    r'(?:tiktok\.com|youtube\.com/shorts|youtu\.be)\S+'
)


@router.message(CommandStart())
async def cmd_start(message: Message):
    await message.answer('Вассап')



@router.message(Command('qr'))
async def cmd_qr(message: Message, command: CommandObject):
    if not command.args:
        await message.reply('добавьте ссылку. Пример:\n\n/qr <ссылка>')
        return


    filepath = None
    try:
        filepath = generate_qr(command.args)
        photo = FSInputFile(filepath)
        await message.reply_photo(photo)
    finally:
        if filepath and os.path.exists(filepath):
            os.remove(filepath)





# --- Video downloader --- #

@router.message(F.text.regexp(URL_PATTERN))
async def handle_video_link(message: Message):
    url_match = URL_PATTERN.search(message.text)
    url = url_match.group(0)

    filepath = None
    try:
        filepath = await download_video(url)

        size_mb = os.path.getsize(filepath) / (1024 * 1024)
        if size_mb > 50:
            # отвечаем если видео весит более 50мб
            return  message.answer('Размер видео не должен превышать 50мб')

        video = FSInputFile(filepath)
        await message.reply_video(video)

    except Exception as e:
        logging.error(f'Не удалось скачать видео с {url}: {e}')

    finally:
        if filepath and os.path.exists(filepath):
            os.remove(filepath)


# --- твои старые хэндлеры ниже, без изменений ---

@router.message(F.text.cast(str).lower().contains('завтра'))
async def zavtra_word(message: Message):
    await message.reply('А ВЫ ЗНАЛИ ЧТО ЕСТЬ ТАКОЙ ИГРОК ZABTPA??')


@router.message(F.text.contains('67'))
async def six_seven_word(message: Message):
    reply_text = choice(['ААА SIX SEVEN', 'умри долбаёб чмошник чурка хуесос'])
    await message.reply(reply_text)


@router.message(F.text.contains('76'))
async def seven_six_word(message: Message):
    await message.reply('о сикс севен наоборот')