import json

class Rubrica :
    '''Rappresenta la nostra rubrica'''
    
    #scrivo "dizionario_dati = None" per far capire che se non "passo nulla", di default
    #la rubrica non è ancora aperta
    def __init__(self, dizionario_dati = None):
        '''Inizializza la nuova istanza(la rubrica) con un dizionario'''
        #passando un dizionario non vuoto, viene salvato, altrimenti ritorna "None"
        self.contatti = dizionario_dati

    @classmethod
    def inizializza__con_json(cls, nome_file):
        '''Metodo della classe che inizializza la rubrica con un file json'''
    
        with open(nome_file, 'r') as file_json:
            
            #uso il metodo load del modulo json per leggere un file json
            dati = json.load(file_json)
        
        return cls(dati)

    
    @classmethod
    def inizializza_con_testo(cls, nome_file):
        '''Metodo della classe che inizializza la rubrica con un file di testo'''
        
        #a differenza dell'inizializzazione con json, nel caso del file di testo devo per forza passare per un diziaionario
        #ausiliario perchè l'istanta non è ancora definita e dunque non saprei dove salvare il contenuto del file di testo
        dizionario_ausiliario = {}

        with open(nome_file, 'r') as file_testo:
            #analizzo riga per riga il file di testo per costruire il dizionario ausiliario
            for riga in file_testo:

                #elimino lo spazio finale per evitare di fare confusione nella costruizione del dizionario
                riga = riga.strip()

                #aggiungo le chiavi al dizionario solamente se la riga è vuota
                if riga != '':

                    #divido la riga separando le parole secondo le virgole che sono presenti tra due di esse,
                    #assumendo (come nel file di testo generato nel punto 4 a partire dalla rubrica assegnata)
                    #che vi sia una divisione concettuale degli argomenti data dalle virgole
                    riga_divisa = riga.split(',')

                    #split restituisce una lista di stringhe, quindi accedo agli elementi tramite l'operatore di indicizzazione
                    nome = riga_divisa[0]

                    info = {
                        'giorno' : riga_divisa[1]
                        'mese' : riga_divisa[2]
                        'anno' : riga_divisa[3]
                        'età' : riga_divisa[4]
                        'sesso' : riga_divisa[5]
                        'mail' : riga_divisa[6]
                    }

                    #aggiorno ad ogni iterazione il dizionario ausiliario con nome e rispettivo dizionario
                    #contenente tutte le informazioni riguardanti il 'nome'
                    dizionario_ausiliario[nome] = info
        
        #come oggetto del return ho proprio la classe che contienedizionario ausiliario con tutto il contenuto del 
        #file che ho l'interprete ha "letto" e "tradotto" --> solo ora può essere inizializzato 
        return cls(dizionario_ausiliario)

            
    #sezione dedicata alla definizione dei metodi per le istanze della classe Rubrica

    def aggiungi(self, nome, informazioni):
        '''Aggiunge un elemento a scelta alla rubrica'''
        
        #condizione di controllo sull'apertura della rubrica
        if self.contatti == None:
            print('Errore! Per favore, prima apri una rubrica')

        else:
            self.contatti[nome] = informazioni 
            print(f'Contatto "{nome}" aggiunto con successo!')

    
    def rimuovi(self, nome):
        '''Rimuove un elemento a scelta dalla rubrica'''

        #condizione di controllo sulla presenza del contatto richiesto da rimuovere
        if self.contatti == None:

            print('Spiacente! La rubrica è vuota.')

            #in questo caso, se la condizione è verificata, subito prima di uscire dal blocco di istruzioni
            #dell' if devo per forza dire al metodo(alla funzione) di uscire, altrimenti passerebbe al punto successivo
            #una volta stampato il messaggio
            return
        
        #controllo se il nome richiesto è già presente nella rubrica
        if nome in self.contatti:

            #qui uso il metodo remove perchè controllo prima se tale chiave esiste o meno nella rubrica
            #se non esiste, viene saltato il comando e non rischio di ricevere un messaggio di errore
            self.contatti[nomi].remove()
            #mi basta rimuovere solo il nome, con esso vengono rimossi anche tutti i suoi dati
            print(f'Il contatto "{nome}" è stato rimosso correttamente dalla rubrica.')

        else:

            print(f'Spiacente! Il contatto "{nome}" non è presente in rubrica.')


    def stampa_informazioni(self, nome):
        '''Stampa tutte le informazioni riguardanti il 'nome' in rubrica'''

        if self.contatti == None:

            print('Spiacente! La rubrica è vuota.')

            #in questo caso, se la condizione è verificata, subito prima di uscire dal blocco di istruzioni
            #dell' if devo per forza dire al metodo(alla funzione) di uscire, altrimenti passerebbe al punto successivo
            #una volta stampato il messaggio
            return

        #stampo qualcosa solamente se il nome è tra i contatti
        elif nome in self.contatti: 
            #definisco una variabile ausiliaria per rappresentare il sottodizionario delle informazioni
            sotto_diz = self.contatti[nome]

            print(f'Le informazioni relative al contatto {nome} sono le seguenti:')
            print(f'Sesso: {sesso} , Data di nascita: {giorno} {mese} {anno} , Età: {età} , Mail: {mail} ')

            #se il nome richiesto non è tra i contatti, stampo un messaggio di errore
            else: 
                print(f'Spiacenti! Il contatto "{nome}" non è presente in rubrica.')

    
    def salva_su(self, nome_file):

        #se la rubrica è vuota, stampo il messaggio di errore richiesto
        if self.contatti == None:
            print('Spiacente! La rubrica è vuota.')

        #arrivati a questo punto, la rubrica non è vuota e dunque dobbiamo introdurre
        #un controllo sul nome del file per arrivare a scegliere su quale tipo di file salvare
        else:
            nome_estensione = nome_file.split('.')
            if nome_estensione[-1] == 'json':
                with open ('nome_file', 'w') as salvataggio_json:
                json.dump(self.contatti, salvataggio_json)

            elif nome_estensione[-1] == 'txt':
                with open ('nome_file', w) as salvataggio_txt:
                    






            


    















    









