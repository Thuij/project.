from lib.song import Song

song1 = Song("Halo", "Beyonce", "Pop")
song2 = Song("Hello", "Adele", "Pop")
song3 = Song("Perfect", "Ed Sheeran", "Romance")

print(Song.get_count())
print(Song.get_artists())
print(Song.get_genres())
print(Song.get_genre_count())
print(Song.get_artist_count())