class Playlist:
    def __init__(self, owner: str) -> None:
        self.owner = owner
        self.tracks = []
        print(f"Playlist yaratildi: {self.owner}")

    def add_track(self, title: str, artist: str) -> None:
        self.tracks.append((title, artist))

    def remove_last(self):
        if self.tracks:
            return self.tracks.pop()
        return None

    def total_tracks(self) -> int:
        return len(self.tracks)

    def unique_tracks(self):
        unique = []
        for music in self.tracks:
            if music not in unique:
                unique.append(music)
        return unique

    def search_by_title(self, title: str):
        result = []
        for t in self.tracks:
            if t[0] == title:
                result.append(t)
        return result

    def filter_by_artist(self, artist: str):
        result = []
        for t in self.tracks:
            if t[1] == artist:
                result.append(t)
        return result
    

pl = Playlist("Abubakir")

print(pl.total_tracks())

pl.add_track("Lose your self", "Eminem")
pl.add_track("Gulim", "Yulduz Usmonova")
pl.add_track("Yomg'irlar", "Shahzoda")
pl.add_track("Xayr edi", "Lola")
pl.add_track("Kel", "Ulug'bek Rahmatullayev")
pl.add_track("Mockingbird", "Eminem")
print(pl.total_tracks())
print(pl.unique_tracks())
print(pl.remove_last())
print(pl.total_tracks())
print(pl.search_by_title("Yomg'irlar"))
print(pl.filter_by_artist("Eminem"))