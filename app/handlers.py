import os
import logging

from random import choice
from aiogram import F, Router
from aiogram.filters import Command, CommandStart
from aiogram.types import Message, FSInputFile
from aiogram.filters.command import CommandObject
from urllib.parse import urlparse

from app.downloader import download_video
from app.qr_generator import generate_qr
from app.cat_api import get_random_cat


router = Router()


#проверка для скачивания видео

def video_valid_url(url: str) -> bool:
    if not url.startswith(('http://', 'https://')):
        return False

    allowed_domains = (
        'ticktock.com'
        'youtube.com'
        'youtu.be'
    )

    return any(domain in url for domain in allowed_domains)


# Проверка ссылки на qr-code

def qr_valid_url(url: str) -> bool:
    if not url.startswith(('http://', 'https://')):
        url = 'https://' + url

    try:
        result = urlparse(url)
        return bool(result.netloc and '.' in result.netloc)
    except Exception:
        return False


# Команда /start
@router.message(CommandStart())
async def cmd_start(message: Message):
    await message.answer('Вассап')


@router.message(Command('cat'))
async def cmd_cat(message: Message):
    cat_url = await get_random_cat()

    if cat_url:
        await message.reply_photo(photo=cat_url)
    else:
        await message.reply('Не удалось получить фото котика, попробуйте позже')


# Генератор QR-кодов
@router.message(Command('qr'))
async def cmd_qr(message: Message, command: CommandObject):
    if not command.args:
        await message.reply('Добавьте ссылку. Пример:\n\n/qr https://example.com')
        return

    user_url = command.args.strip()

    if not qr_valid_url(user_url):
        await message.reply('Некорректная ссылка. Пример:\n\n/qr https://example.com\nили\n\n/qr example.com')
        return

    filepath = None
    try:
        filepath = generate_qr(user_url)
        photo = FSInputFile(filepath)
        await message.reply_photo(photo)
    except Exception as e:
        logging.error(f'Ошибка при генерации QR: {e}')
        await message.reply('Не удалось сгенерировать QR-код.')
    finally:
        if filepath and os.path.exists(filepath):
            os.remove(filepath)

# Video downloader

@router.message(F.text, lambda message: video_valid_url(message.text.strip()))
async def handle_video_link(message: Message):

    url = message.text.strip()

    filepath = None

    try:
        filepath = await download_video(url)

        size_mb = os.path.getsize(filepath) / (1024 * 1024)
        if size_mb > 50:
            # отвечаем если видео весит более 50мб
            return await message.answer('Размер видео не должен превышать 50мб')

        video = FSInputFile(filepath)
        await message.reply_video(video)

    except Exception as e:
        logging.error(f'Не удалось скачать видео с {url}: {e}')

    finally:
        if filepath and os.path.exists(filepath):
            os.remove(filepath)


# Реакция бота на сообщения в беседе

@router.message(F.text.lower().contains('завтра'))
async def zavtra_word(message: Message):
    await message.reply('А ВЫ ЗНАЛИ ЧТО ЕСТЬ ТАКОЙ ИГРОК ZABTPA??')


@router.message(F.text.contains('67'))
async def six_seven_word(message: Message):
    reply_text = choice(['ААА SIX SEVEN', 'умри долбаёб чмошник чурка хуесос'])
    await message.reply(reply_text)


@router.message(F.text.contains('76'))
async def seven_six_word(message: Message):
    await message.reply('о сикс севен наоборот')