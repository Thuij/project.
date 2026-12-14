class Song:
    # Class attributes
    count = 0
    artists = []
    genres = []
    genre_count = {}
    artist_count = {}

    def __init__(self, name, artist, genre):
        # Instance attributes
        self.name = name
        self.artist = artist
        self.genre = genre

        # Update total song count
        Song.count += 1

        # Track unique artists
        if artist not in Song.artists:
            Song.artists.append(artist)

        # Track unique genres
        if genre not in Song.genres:
            Song.genres.append(genre)

        # Count songs by genre
        Song.genre_count[genre] = Song.genre_count.get(genre, 0) + 1

        # Count songs by artist
        Song.artist_count[artist] = Song.artist_count.get(artist, 0) + 1

    # Class methods
    @classmethod
    def get_count(cls):
        return cls.count

    @classmethod
    def get_artists(cls):
        return cls.artists

    @classmethod
    def get_genres(cls):
        return cls.genres

    @classmethod
    def get_genre_count(cls):
        return cls.genre_count

    @classmethod
    def get_artist_count(cls):
        return cls.artist_count