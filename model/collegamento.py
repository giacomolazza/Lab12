from dataclasses import dataclass

@dataclass
class Collegamento():
    m1 : int
    m2: int
    distanza : float
    tipo_strada : str
    anno : int

    def get_peso(self):
        fattore = None
        if self.tipo_strada == 'autostrada':
            fattore = 1
        if self.tipo_strada == 'statale':
            fattore = 1.5
        if self.tipo_strada == 'sterrata':
            fattore = 2
        return float(self.distanza) * float(fattore)