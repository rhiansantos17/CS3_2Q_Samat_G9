# Name: <Calix Kiel A. Abad>

class Playlist:
    def __init__(self, name):
        self.name = name
        self.songs = []

    def add(self, song):
        self.songs.append(song)

    def getBy(self, title):
        for song in self.songs:
            if song.title.lower() == title.lower():
                return song
        return None

    def getAll(self):
        return self.songs

    def removeBy(self, title):
        for i, song in enumerate(self.songs):
            if song.title.lower() == title.lower():
                removed = self.songs.pop(i)
                return removed
        return None

    def count(self):
        return len(self.songs)
        