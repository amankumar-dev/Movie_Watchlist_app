from database import create_tables,conn,cursor,add_admin,add_movie,is_auth,view_all_movie,view_upcoming_movie,add_user,watch_movie,view_watch_movie,add_users,search_movie
from datetime import datetime

# Menu list for selecting the operation
menu='''
Please choose the option
1 : Add new movie.
2 : View upcoming movies.
3 : View all movies.
4 : Watch a movie.
5 : View watched movies.
6 : Add user to the app.
7 : Search for a movie.
8 : Exit.

Your Selection: '''

print("Welcome to the Movie Watchlist App")

# Creating all the tables when app run
create_tables(conn,cursor)

# Adding the admin username and password
add_admin(conn,cursor)

# Add movie detail input
def add_movie_prompt():
    print('-----Admin Login-----')
    username=input("Enter the admin username: ")
    password=input("Enter the admin password: ")
    print('---------------------')
    if is_auth(conn,cursor,username,password):
        movie_title=input("Please enter the title of movie: ")
        release_date_str=input("Enter release date (YYYY-MM-DD): ")
        release_date = datetime.strptime(release_date_str, "%Y-%m-%d").date()
        add_movie(conn,cursor,movie_title,release_date)
        print("Movie is added successfully :) ")
    else:
        print("Authentication failed")
        
# View all movie input
def view_all_movie_prompt():
    print('-----Admin Login-----')
    username=input("Enter the admin username: ")
    password=input("Enter the admin password: ")
    print('---------------------')
    if is_auth(conn,cursor,username,password):
        movie_data=view_all_movie(conn,cursor)
        if not movie_data:
            print('No Movie found')
        else:
            for data in movie_data:
                print(f"id:{data[0]},name:{data[1]},date:{data[2]}")
    else:
        print('Authentication failed.')
        
# View all upcoming movies
def view_upcoming_movie_prompt():
    upcoming_movie_data=view_upcoming_movie(conn,cursor)
    if not upcoming_movie_data:
        print('No movie found')
    else:
        for upcoming_movie in upcoming_movie_data:
            print(f"id:{upcoming_movie[0]},name:{upcoming_movie[1]},date:{upcoming_movie[2]}")
            
# Creating a user
def add_user_prompt():
    print('-----Admin Login-----')
    username=input("Enter the admin username: ")
    password=input("Enter the admin password: ")
    print('---------------------')
    
    if is_auth(conn,cursor,username,password):
        user_username=input("Enter the username: ")
        add_user(conn,cursor,user_username)
    else:
        print('You are not authenticated')
        
# Watch movie 
def watch_movie_prompt():
    username=input('Enter the username: ')
    moviename=input('Enter the movie name: ')
    watch_movie(conn,cursor,username,moviename)

# Watch user filter by username
def view_watch_movie_prompt():
    username=input('Enter the username: ')
    movies_data=view_watch_movie(conn,cursor,username)
    if not movies_data:
        print(f"No watch data available for {username}")
    else:
        print(f"\nFollowing movie is watched by {username}")
        for data in movies_data:
            print(data[0])

# Add user to the application
def add_users_prompt():
    print('-----Admin Login-----')
    username=input("Enter the admin username: ")
    password=input("Enter the admin password: ")
    print('---------------------')
    if is_auth(conn,cursor,username,password):
        user_name=input("Enter the username to add: ")
        add_users(conn,cursor,user_name)
    else:
        print('Invalid credentials')

# Search movie feature
def search_movie_prompt():
    print()
    prompt=input("Enter the search keyword: ")
    search_data=search_movie(conn,cursor,prompt)
    if search_data:
        for data in search_data:
            print(data[0])
    else:
        print('Data not found')

# Ending the application with exit msg
def exit_msg():
    print("Thank you for using this app :) ")

# Running the loop and asking the selection until user hit 8 to exit
while (user_input:=input(menu)) != "8":
    if user_input=='1':
        add_movie_prompt()
    elif user_input=='2':
        view_upcoming_movie_prompt()
    elif user_input=='3':
        view_all_movie_prompt()
    elif user_input=='4':
        watch_movie_prompt()
    elif user_input=='5':
        view_watch_movie_prompt()
    elif user_input=='6':
        add_users_prompt()
    elif user_input=='7':
        search_movie_prompt()
    elif user_input=='8':
        exit_msg()
    else:   
        print('Invalid selection...')

