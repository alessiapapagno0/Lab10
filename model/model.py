from database.dao import DAO
import networkx as nx

class Model:
    def __init__(self):
        self._nodes = None
        self._edges = None
        self.G = nx.Graph()
    def costruisci_grafo(self, threshold):
        """
        Costruisce il grafo (self.G) inserendo tutte le Filiali (i nodi) presenti e filtrando i Collegamenti con
        importo medio per bonifico >= threshold (euro)
        """
        dao=DAO()
        filiali = dao.get_all_filiali() #con la funzione del dao creo i nodi del grafo
        #a ogni nome di una filiale corrisponderà un nodo
        self.G.add_nodes_from(filiali)
        collegamenti = dao.get_info_from_db(threshold) #dall'altra funzione del dao estraggo le informazioni necessarie
        #per costruire gli archi mi serve solo il nome di origine, il nome di destinazione e l'importo medio per il peso
        for collegamento in collegamenti:
            origine = collegamento[0]
            destinazione = collegamento[2]
            media = collegamento[4]
            self.G.add_edge(origine, destinazione,weight=media)
        return self.G,collegamenti #collegamenti mi servirà nel controller per poter stampare le informazioni delle filiali considerate
    def get_num_edges(self):
        """
        Restituisce il numero di Collegamenti (edges) del grafo
        :return: numero di edges del grafo
        """
        return self.G.number_of_edges()

    def get_num_nodes(self):
        """
        Restituisce il numero di Filiali (nodi) del grafo
        :return: numero di nodi del grafo
        """
        return self.G.number_of_nodes()

    def get_all_edges(self):
        """
        Restituisce tutti i Collegamenti (gli edges) con i corrispondenti pesi
        :return: gli edges del grafo con gli attributi (il weight)
        """
        return self.G.edges(data=True)
