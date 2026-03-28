MENU_PROMPT = "\n Enter 'a' to add a movie , 'l' to see movie , 'f' to find movie by title , or 'q' to quit :"
movies = []
def add_Movie():
    title = input("Enter the title of movie : ")
    director = input("Enter the director of movie : ")
    year = input("Enter the release year of movie : ")

    movies.append({"title" : title , "director" : director , "year" : year})

def show_movie():
    for movie in movies :
        print_movie(movie)

def print_movie(movie):
    print(f"Title : {movie['title']}")
    print(f"Director : {movie['director']}")
    print(f"Year : {movie['year']}")

def find_movie():
    search_title = input("Enter movie title you're looking for : ")
    for movie in movies :
        if movie['title'] == search_title :
            print_movie(movie)

user_option = {
    "a" : add_Movie,
    "l" : show_movie,
    "f" : find_movie
}
def menu() :
    selection = input(MENU_PROMPT)
    while selection != 'q' :
        if selection in user_option :
            selection_function = user_option[selection]
            selection_function()
        else :
            print("Please enter a valid option")
        selection = input(MENU_PROMPT)
menu()
