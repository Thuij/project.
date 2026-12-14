from song import Song

song1 = Song("Blinding Lights", "The Weeknd", "Pop")
song2 = Song("Shape of You", "Ed Sheeran", "Pop")
song3 = Song("One Dance", "Drake", "Hip-Hop")
song4 = Song("Starboy", "The Weeknd", "Pop")

print("Total Songs:", Song.get_count())
print("Artists:", Song.get_artists())
print("Genres:", Song.get_genres())
print("Songs by Genre:", Song.get_genre_count())
print("Songs by Artist:", Song.get_artist_count())