import flet as ft
from UI.view import View
from model.model import Model


class Controller:
    def __init__(self, view: View, model: Model):
        self._view = view
        self._model = model

    def mostra_collegamenti(self, e):
        """
        Funzione che controlla prima se il valore dell'importo inserito sia valido (es. non deve essere una stringa) e
        poi popola "self._view.lista_visualizzazione" con le seguenti info
        * Numero di Filiali presenti
        * Numero di Collegamenti
        * Lista di Collegamenti che superano l'importo indicato come soglia
        """
        #chiamo la funzione della soglia minima della view che recupera il valore inserito dall'utente
        soglia_minima = self._view.importo_medio_minimo.value
        try:
            soglia_minima = float(soglia_minima) #converto in float, perchè viene inserito come stringa
        except ValueError: #controllo gli errori, per esempio se viene inserita una parola anzichè un numero
            self._view.show_alert("Inserire un importo valido")
            return
        if soglia_minima < 0 : #controllo se viene inserito un numero negativo
            self._view.show_alert("Inserire un importo valido")
            return

        grafo,collegamenti = self._model.costruisci_grafo(soglia_minima) #chiamo la funzione del model che si occupa di costruire il grafo
        n_nodi = self._model.get_num_nodes()
        n_archi = self._model.get_num_edges()

        testo1=f"Numero di filiali: {n_nodi}\nNumero di collegamenti: {n_archi}"
        self._view.lista_visualizzazione.controls.clear()
        self._view.lista_visualizzazione.controls.append(ft.Text(testo1))
        i=0
        #uso collegamenti per la stampa finale
        for arco in collegamenti:
            i+=1
            origine = arco[0]
            prov_origine = arco[1]
            destinazione = arco[2]
            prov_destinazione = arco[3]
            media = arco[4]
            testo2=f"{i}) {origine} ({prov_origine})--> {destinazione} ({prov_destinazione}) -- Importo medio per bonifico: €{media:.2f}"
            self._view.lista_visualizzazione.controls.append(ft.Text(testo2))

        self._view.update()