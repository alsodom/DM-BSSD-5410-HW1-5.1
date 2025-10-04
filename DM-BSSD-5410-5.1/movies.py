from dotenv import load_dotenv
import os
import requests

# Load environment variables from .env
load_dotenv()
API_Key = os.getenv("API_Key")
print(API_Key)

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


def main():
    print(
        "Find actor IDs on https://www.themoviedb.org/ by searching for the actor and checking the URL number at the end.")

    actor1_id = input("Enter the first actor's ID: ")
    actor2_id = input("Enter the second actor's ID: ")

    actor1_films = data_to_set(get_film_list(actor1_id))
    actor2_films = data_to_set(get_film_list(actor2_id))

    shared_films = actor1_films & actor2_films  # set intersection

    if shared_films:
        print("Films in common:")
        for title in shared_films:
            print(title)
    else:
        print("No current films in common")


if __name__ == '__main__':
    main()
