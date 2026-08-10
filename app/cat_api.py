import os 
import logging
import aiohttp

CAT_API_KEY = os.getenv('CAT_API_KEY')
CAT_API_URL = 'https://api.thecatapi.com/v1/images/search'


async def get_random_cat() -> str | None:
    headers = {}
    if CAT_API_KEY:
        headers['x-api-key'] = CAT_API_KEY
    try:
        async with aiohttp.ClientSession() as session:
            async with session.get(CAT_API_URL, headers=headers) as response:
                if response.status == 200:
                    data = await response.json()
                    if data and isinstance(data, list):
                        return data[0]['url']
                    else:
                        logging.error(f'CatAPI вернул статус {response.status}')
    except Exception as e:
        logging.error(f'Ошибка при обращении к CatAPI: {e}')

    return None