import asyncio
import os
import uuid

import yt_dlp

# Создаём папку в проекте бота, exist_ok=True означает "не выдовать ошибку если папка уже создана"
DOWNLOADS_DIR = 'downloads'
os.makedirs(DOWNLOADS_DIR, exist_ok=True)



def _download_sync(url: str) -> str:
    file_id = str(uuid.uuid4())
    output_template = os.path.join(DOWNLOADS_DIR, f'{file_id}.%(ext)s')

# настройки yt-dlp
    ydl_opts = {
        'format': 'mp4/bestvideo+bestaudio/best',  # Cначала попробуй готовый mp4, если нет — возьми лучшее видео + лучшее аудио отдельно и склей
        'outtmpl': output_template,  # куда и как называть сохранённый файл
        'merge_output_format': 'mp4',
        'quiet': True,  # не спамить в коносль логами от yt-dlt
        'no_warnings': True,  # ^
        'noplaylist': True,  # Если ссылка видёт на плейлист скачивает только 1 видео остальные пропускает
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(url, download=True)  # скачай по этой ссылке
        filepath = ydl.prepare_filename(info)  # по этим метаданным вычисляет, как называется итоговый файл на диске
        if not filepath.endswith('.mp4'):
            mp4_path = os.path.splitext(filepath)[0] + '.mp4'
            if os.path.exists(mp4_path):
                filepath = mp4_path
        return filepath


async def download_video(url: str) -> str:
    loop = asyncio.get_running_loop()
    return await loop.run_in_executor(None, _download_sync, url)