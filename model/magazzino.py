from dataclasses import dataclass

@dataclass
class Magazzino():
    id : int
    nome : str
    citta : str
    superficie : float
    capienza : float
    attivo : int

    def __hash__(self):
        return hash(self.id)

    def __eq__(self, other):
        return self.id == other.id

    def __str__(self):
        return f"id:{self.id}, nome:{self.nome}"