from dataclasses import dataclass


@dataclass
class DirectorMapping:
    movie_id: str
    name_id: str

    def __hash__(self):
        return hash((self.movie_id, self.name_id))

    def __eq__(self, other):
        return (self.movie_id, self.name_id)==(other.movie_id, other.name_id)

    def __str__(self):
        return f"{self.movie_id} -- {self.name_id}"
