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
    def inizializza_con_json(cls, nome_file):
        '''Metodo della classe che inizializza la rubrica con un file json'''
    
        #aggiunta successiva alla lezione su try-except, pensata in seguito ad un errore di tipo 
        #FileNotFoundError in seguito alla mancata esistenza del file
        try:
            with open(nome_file, 'r') as file_json:
            
                #uso il metodo load del modulo json per leggere un file json
                dati = json.load(file_json)
                return cls(dati)

        except FileNotFoundError:

            print(f"\nAttenzione! Il file {nome_file} non esiste! Si prega di crearne uno prima di passarcelo. ")
        
        #per non crushare restituisco un dizionario vuoto
        return cls({})

    
    @classmethod
    def inizializza_con_testo(cls, nome_file):
        '''Metodo della classe che inizializza la rubrica con un file di testo'''
        
        #a differenza dell'inizializzazione con json, nel caso del file di testo devo per forza passare per un diziaionario
        #ausiliario perchè l'istanta non è ancora definita e dunque non saprei dove salvare il contenuto del file di testo
        dizionario_ausiliario = {}

        try:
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
                            'giorno' : riga_divisa[1],
                            'mese' : riga_divisa[2],
                            'anno' : riga_divisa[3],
                            'età' : riga_divisa[4],
                            'sesso' : riga_divisa[5],
                            'mail' : riga_divisa[6],
                        }

                        #aggiorno ad ogni iterazione il dizionario ausiliario con nome e rispettivo dizionario
                        #contenente tutte le informazioni riguardanti il 'nome'
                        dizionario_ausiliario[nome] = info
        
            #come oggetto del return ho proprio la classe che contienedizionario ausiliario con tutto il contenuto del 
            #file che ho l'interprete ha "letto" e "tradotto" --> solo ora può essere inizializzato 
            return cls(dizionario_ausiliario)
        except FileNotFoundError:
            print(f'\nAttenzione! Il file {nome_file} non esiste. Si prega di crearne uno prima di passarlo. ')

            
    #sezione dedicata alla definizione dei metodi per le istanze della classe Rubrica

    def aggiungi(self, nome, informazioni):
        '''Aggiunge un elemento a scelta alla rubrica'''
        
        #condizione di controllo sull'apertura della rubrica
        if self.contatti == None:
            print('\nErrore! Per favore, prima apri una rubrica')

        else:
            #aggiungo nome e informazioni relative al nome scelto
            self.contatti[nome] = informazioni 
            print(f'\nContatto "{nome}" aggiunto con successo!')

    
    def rimuovi(self, nome):
        '''Rimuove un elemento a scelta dalla rubrica'''

        #condizione di controllo sulla presenza del contatto richiesto da rimuovere
        if self.contatti == None:

            print('\nSpiacente! La rubrica è vuota.')

            #in questo caso, se la condizione è verificata, subito prima di uscire dal blocco di istruzioni
            #dell' if devo per forza dire al metodo(alla funzione) di uscire, altrimenti passerebbe al punto successivo
            #una volta stampato il messaggio
            return
        
        #controllo se il nome richiesto è già presente nella rubrica
        if nome in self.contatti:

            #uso il metodo pop() per rimuovere il nome richiesto 
            self.contatti.pop(nome)
            #mi basta rimuovere solo il nome, con esso vengono rimossi anche tutti i suoi dati
            print(f'\nIl contatto "{nome}" è stato rimosso correttamente dalla rubrica.')

        else:

            print(f'\nSpiacente! Il contatto "{nome}" non è presente in rubrica.')


    def stampa_informazioni(self, nome):
        '''Stampa tutte le informazioni riguardanti il 'nome' in rubrica'''

        if self.contatti == None:

            print('\nSpiacente! La rubrica è vuota.')

            #in questo caso, se la condizione è verificata, subito prima di uscire dal blocco di istruzioni
            #dell' if devo per forza dire al metodo(alla funzione) di uscire, altrimenti passerebbe al punto successivo
            #una volta stampato il messaggio
            return

        #stampo qualcosa solamente se il nome è tra i contatti
        elif nome in self.contatti: 
            #definisco una variabile ausiliaria per rappresentare il sottodizionario delle informazioni
            sotto_diz = self.contatti[nome]

            print(f'\nLe informazioni relative al contatto {nome} sono le seguenti:')
            #qui devo per forza usare sotto_diz[] perchè le variabili non esistono al di fuori
            print(f"\nData di nascita: {sotto_diz['giorno']} {sotto_diz['mese']} {sotto_diz['anno']} , Età: {sotto_diz['eaà']} , Sesso: {sotto_diz['sesso']}, Mail: {sotto_diz['mail']} ")

        #se il nome richiesto non è tra i contatti, stampo un messaggio di errore
        else: 
            print(f'Spiacenti! Il contatto "{nome}" non è presente in rubrica.')

    
    def salva_su(self, nome_file):

        #se la rubrica è vuota, stampo il messaggio di errore richiesto
        if self.contatti == None:
            print('\nSpiacente! La rubrica è vuota.')

        #arrivati a questo punto, la rubrica non è vuota e dunque dobbiamo introdurre
        #un controllo sul nome del file per arrivare a scegliere su quale tipo di file salvare
        else:
            
            #estraggo il nome dell'estensione dividendo la stringa "nome_file" ogni volta che trovo il punto, in ordine
            #sono quindi sicuro di ottenere il nome dell'estensione selezionando il valore corrispondente all'ultimo
            #indice della lista
            nome_estensione = nome_file.split('.')
            
            #controllo su json. per selezionare l'ultimo elemento della lista creata dal metodo split()
            #considero l'ultimo elemento, indiciato da -1 (alternativamente potevo definire una variabile
            #ausiliaria con la lunghezza della lista e poi indiciare l - 1)
            if nome_estensione[-1] == 'json':
                
                #iniziamo il salvataggio su file json, nel modo già visto
                with open (nome_file, 'w') as salvataggio_json:
                    json.dump(self.contatti, salvataggio_json)

            #condizione sul file di testo 
            elif nome_estensione[-1] == 'txt':
                
                #apro il file in scrittura come "salvataggio_txt"
                with open (nome_file, 'w') as salvataggio_txt:
                    
                    #come gia fatto nell'esercizio 4, ricompongo il dizionario presente nel file in una serie di stringhe
                    #contenenti i dati per ogni contatto in rubrica, ma "costruite" a mano
                    #qui apro un primo ciclo sui nomi presenti in rubrica(nell'attributo dell'oggetto rubrica)
                    for nome in self.contatti:
                        
                        #creo una lista vuota per ogni riga
                        lista_riga = []
                        
                        #estraggo i dati "info" corrispondenti alla persona "nome" in rubrica
                        info = self.contatti[nome].values()
                        
                        #ciclo su tutti i dati contenuti nella dict_values, come visto nel punto 4
                        for dato in info:
                            
                            #assemblo la lista relativa a quella che sarà la riga nel mio file di testo. come già visto,
                            #per sicurezza trasformo tutti i "dato" in stringhe
                            lista_riga.append(str(dato))
                       
                        #assemblo manualmente la stringa (riga per riga) che comparirà nel file di testo
                        stringa_riga = nome + ', ' + ', '.join(lista_riga) + '\n'
                        
                        #scrivo il contenuto del file 
                        salvataggio_txt.write(stringa_riga)
            
            #condizione per il controllo di un' estensione diversa dalle 2 specificate
            elif nome_estensione != 'json' and nome_estensione != 'txt':
                print('\nSpiacente! Il nome non corrisponde a nessuna estensione compatibile.')
                        


                    






            


    















    









