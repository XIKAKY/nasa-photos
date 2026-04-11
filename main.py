import os
import requests
from dotenv import load_dotenv

load_dotenv()
token = os.getenv("MY_TOKEN")

def main():
    params = {
        'api_key': token,  # ← ИСПРАВЛЕНО! было access_token
        'count': 5
    }
    url = 'https://api.nasa.gov/planetary/apod'
    response = requests.get(url, params=params)
    response.raise_for_status()
    response.data = response.json()
    print(response.json())

if __name__ == '__main__':
    main()