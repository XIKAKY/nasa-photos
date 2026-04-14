import os
import requests
from dotenv import load_dotenv
from pathlib import Path

load_dotenv()
token = os.getenv("MY_TOKEN")

def main():
    params = {
        'api_key': token,
        'limit': 3
    }
    url = 'https://api.thecatapi.com/v1/images/search?'
    response = requests.get(url, params=params)
    response.raise_for_status()
    cats_data = response.json()

    folder = Path('images') #создание папки
    folder.mkdir(exist_ok=True)

    print(f"Папка для сохранения: {folder.absolute()}")



    photo_urls = [] #создание списка url
    for i in cats_data:
        photo_urls.append(i['url'])

    print(f'Найдено фото: {photo_urls}')

    for i, url in enumerate(photo_urls):
        response = requests.get(url)
        response.raise_for_status()

        file_path = folder / f'cat_{i + 1}.jpg'

        with open(file_path, 'wb') as f:
            f.write(response.content)

        print(f"  Сохранено в: {file_path}")

    print(f"Готово! Сохранено {len(photo_urls)} фото в папку {folder.absolute()}")










if __name__ == '__main__':
    main()