from dotenv import load_dotenv
import os
import requests

# Load environment variables from .env
load_dotenv()
API_Key = os.getenv("API_Key")
print(API_Key)  # keep this print as in your original code

FILM_LIST_PATH = "https://api.themoviedb.org/3/person"  # changed from discover/movie
CREDITS_LIST_PATH = "https://api.themoviedb.org/3/movie"
BACON_ID = "4724"
PAUL_ID = "781"
WHALB_ID = "13240"


def get_film_list(actor_id):
    url = f"{FILM_LIST_PATH}/{actor_id}/movie_credits"  # use movie_credits
    params = {"api_key": API_Key}
    r = requests.get(url, params=params)
    data = r.json()
    return data


def data_to_set(data):
    """Convert API data to a set of film titles"""
    film_set = set()
    for res in data.get('cast', []):  # use 'cast' instead of 'results'
        film_set.add(res['title'])
    return film_set
