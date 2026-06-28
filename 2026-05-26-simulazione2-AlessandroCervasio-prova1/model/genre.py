from dataclasses import dataclass


@dataclass
class Genre:
    movie_id: str
    genre: str

    def __hash__(self):
        return hash((self.movie_id, self.genre))

    def __eq__(self, other):
        return (self.movie_id, self.genre)==(other.movie_id, other.genre)

    def __str__(self):
        return f"{self.movie_id} --- {self.genre}"
