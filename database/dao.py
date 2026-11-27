from database.DB_connect import DBConnect

class DAO:
    """
        Implementare tutte le funzioni necessarie a interrogare il database.
        """
    def get_info_from_db(self,soglia_minima):
        cnx = DBConnect.get_connection()
        collegamenti={}

        if cnx is None:
            print("❌ Errore di connessione al database.")
            return None

        cursor = cnx.cursor()
        #scrivo una query che mi permette di prendere le informazioni necessarie dal database
        #faccio un join su due copie della tabella filiale
        query = """ SELECT f1.id,f2.id,f1.nome,f2.nome,b.importo,f1.provincia,f2.provincia
                    FROM bonifico b, filiale f1,filiale f2
                    WHERE f1.id=b.id_filiale_origine AND f2.id=b.id_filiale_destinazione
                    """
        try:
            cursor.execute(query)
            dati = cursor.fetchall()
            #inserisco i dati all'interno di un dizionario
            for row in dati:
                id_origine = row[0]
                id_destinazione = row[1]
                nome_origine = row[2]
                nome_destinazione = row[3]
                importo = row[4]
                provincia_origine = row[5]
                provincia_destinazione = row[6]
                #se la coppia è gia all'interno del dizionario aggiorno le informazioni
                if (id_origine,id_destinazione) in collegamenti:
                    collegamenti[(id_origine,id_destinazione)][4]+=importo
                    collegamenti[(id_origine,id_destinazione)][5]+=1
                #faccio la stessa cosa invertendo gli id, così da considerare entrambi i versi delle transazioni
                elif (id_destinazione,id_origine) in collegamenti:
                    collegamenti[(id_destinazione,id_origine)][4]+=importo
                    collegamenti[(id_destinazione,id_origine)][5]+=1
                #se la coppia non è presente la aggiungo al dizionario
                else:
                    n_bonifici = 1
                    collegamenti[(id_origine,id_destinazione)] = [nome_origine,provincia_origine,
                                                                  nome_destinazione,provincia_destinazione,
                                                                  importo,n_bonifici]
            risultato = []
            #per ogni coppia calcolo la media
            for coppia in collegamenti:
                media = (collegamenti[coppia][4])/(collegamenti[coppia][5])
            #salvo il nome e la provincia della coppia di filiali, e poi l'importo medio
                if media >= soglia_minima:
                    risultato.append([collegamenti[coppia][0],collegamenti[coppia][1],
                                      collegamenti[coppia][2],collegamenti[coppia][3],media])

        except Exception as e:
            print(f"Errore durante la query get_punti_interesse: {e}")
            risultato = None
        finally:
            cursor.close()
            cnx.close()
        #la lista risultato conterrà a sua volta delle liste, con le coppie e l'importo medio (lista di liste)
        return risultato


    def get_all_filiali(self): #funzione che mi serve a costruire il grafico
        cnx = DBConnect.get_connection()
        filiali=[]
        if cnx is None:
            print("❌ Errore di connessione al database.")
            return None
    #prendo tutte le filiali dal database, cosi che posso costruire i nodi del grafo
        cursor = cnx.cursor()
        query = """ SELECT nome FROM  filiale  """
        try:
            cursor.execute(query)
            dati = cursor.fetchall()
            for nome in dati:
                filiali.append(nome[0])
        except Exception as e:
            print(f"Errore durante la query get_punti_interesse: {e}")
            filiali = None
        finally:
            cursor.close()
            cnx.close()
#questa funzione avrà come risultato una lista contenente tutti i nomi delle filiali
        return filiali


