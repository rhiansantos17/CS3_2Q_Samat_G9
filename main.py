
#17 Ablola Bien

from Santos import Song
from (insert Calix idk) import Playlist

playlist = Playlist()


# MAIN PROGRAM
while True:

    print("\n================================")
    print("       MUSIC PLAYLIST MANAGER")
    print("================================")
    print("1. Add Song")
    print("2. Find Song")
    print("3. View All Songs")
    print("4. Remove Song")
    print("5. Count Songs")
    print("6. Exit")
    print("================================")

    choice = input("Enter your choice: ")

    if choice == "1":

        print("\n--- ADD SONG ---")

        title = input("Song Title: ")
        artist = input("Artist: ")
        album = input("Album: ")
        duration = input("Duration: ")
        language = input("Language: ")

        song = Song(title, artist, album, duration, language)

        playlist.add(song)

        print("\nSong successfully added!")

    elif choice == "2":

        print("\n--- FIND SONG ---")

        title = input("Enter song title: ")

        result = playlist.getBy(title)

        if result is not None:

            print("\nSong Found!")
            print("Song:", result)
            print("Artist:", result.artist)
            print("Album:", result.album)
            print("Duration:", result.duration)
            print("Language:", result.language)

        else:
            print("\nSong not found.")

    elif choice == "3":

        print("\n--- YOUR PLAYLIST ---")

        songs = playlist.getAll()

        if len(songs) == 0:

            print("Your playlist is empty.")

        else:
            for number, song in enumerate(songs, start=1):
                print(f"{number}. {song}")
    elif choice == "4":

        print("\n--- REMOVE SONG ---")

        title = input("Enter song title to remove: ")

        removed = playlist.removeBy(title)

        if removed:
            print("\nSong successfully removed!")

        else:
            print("\nSong not found.")

    elif choice == "5":

        print("\n--- PLAYLIST COUNT ---")

        print("Total songs:", playlist.count())

    elif choice == "6":

        print("\nThank you for using Music Playlist Manager!")
        print("Goodbye!")

        break
    else:

        print("\nInvalid choice. Please enter a number from 1 to 6.")
        