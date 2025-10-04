#cited from https://web.archive.org/web/20200222233852/http://www.martinbroadhurst.com/greedy-set-cover-in-python.html
#on:
#by:
#CHANGELOG
#



from FilmPath import get_film_list, data_to_set

def main():
    print(
        "Find actor IDs on https://www.themoviedb.org/ by searching for the actor and checking the URL number at the end."
    )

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

