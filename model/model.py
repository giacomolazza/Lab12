import networkx as nx
from database.dao import DAO

class Model:
    def __init__(self):
        """Definire le strutture dati utili"""
        self._nodes = None
        self._edges = None
        self.G = nx.Graph()

    def build_weighted_graph(self, year: int):
        """
        Costruisce il grafo pesato dei magazzini considerando solo le rotte con campo `anno` <= year passato
        come argomento.
        Il peso del grafo è dato dal prodotto "distanza * fattore_strada"
        """
        self.G.clear()

        self._nodes = DAO.get_all_magazzini()
        self._edges = DAO.get_all_collegamenti()

        #self.G.add_nodes_from(self._nodes.values())

        for edge in self._edges:
            if edge.anno <= year:
                m1 = self._nodes[edge.m1]
                m2 = self._nodes[edge.m2]
                peso = edge.get_peso()
                self.G.add_edge(m1, m2, weight=peso)



    def get_edges_weight_min_max(self):
        """
        Restituisce min e max peso degli archi nel grafo
        :return: il peso minimo degli archi nel grafo
        :return: il peso massimo degli archi nel grafo
        """
        pesomax = None
        pesomin = None
        for edge in list(self.G.edges(data="weight")):
            peso = edge[2]
            if pesomin is None or pesomin > peso:
                pesomin = peso
            if pesomax is None or pesomax < peso:
                pesomax = peso

        return pesomin, pesomax


    def count_edges_by_threshold(self, soglia):
        """
        Conta il numero di archi con peso < soglia e > soglia
        :param soglia: soglia da considerare nel conteggio degli archi
        :return minori: archi con peso < soglia
        :return maggiori: archi con peso > soglia
        """
        undersoglia = 0
        oversoglia = 0
        for edge in list(self.G.edges(data="weight")):
            peso = edge[2]
            if peso < soglia:
                undersoglia += 1
            if peso > soglia:
                oversoglia += 1
        return undersoglia, oversoglia

    """Implementare la parte di ricerca del cammino minimo"""
    def get_cammino_minimo(self, soglia):
        cammino_migliore = None
        peso_migliore = 10000

        def ricorsione(cammino, peso_tot):
            nonlocal cammino_migliore, peso_migliore

            if peso_tot >= peso_migliore:
                return

            if len(cammino) >= 3:
                cammino_migliore = cammino.copy()
                peso_migliore = peso_tot
                return

            ultimo = cammino[-1]

            for vicino in self.G.neighbors(ultimo):
                peso = self.G[ultimo][vicino]["weight"]

                if vicino not in cammino and peso > soglia:
                    cammino.append(vicino)
                    ricorsione(cammino, peso_tot + peso)
                    cammino.pop()

        for start in self.G.nodes():
            ricorsione([start],0)

        return cammino_migliore
