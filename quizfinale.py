#Descrizione del progetto finale. 
#
#La mia idea è stata quella di realizzare un quiz interattivo, implementato come una classe con vari metodi per generare la 
#partita, gestire la scelta delle risposte e stilare una classifica di tutti i giocatori "all-time". 
#
#La struttura del gioco è quella di un quiz a vite in stile "Chi vuol essere milionario?", senza tuttavia la possibilità
#di richiedere un aiuto da casa. Le 15 domande saranno selezionate da un file .json (che dovrà quindi essere esistente, altrimenti
#riceveremo un errore) precedentemente creato da un soggetto diverso dal giocatore.
#
#Il giocatore avrà 3 vite a disposizione e per ogni risposta corretta guadagnerà un punteggio tanto più alto,
#quanto più alta sarà la difficoltà della domanda selezionata.
#Ho scelto di assegnare un punto per le domande della categoria 'facile'(5 su 15), 3 punti per le domande della categoria
#'intermedia' (5 su 15), 5 punti per le domande della categoria 'difficile' (3 su 15) e 10 punti per le 2 domande 'molto difficili'
#
#La partita terminerà una volta esaurite le vite o, qualora il file non contenga troppe domande, all'esaurimento delle
#domande possibili. 

import random 

import json

class Quiz: 
    '''Rappresenta il quiz che giocheremo'''

    def __init__(self, domande, nome_giocatore = 'utente',):
        '''Inizializza la classe con con l'attributo "domande" e il nome di default "Utente"'''

        self.nome = nome_giocatore
        #le domande saranno passate tramite un file .json (aggiungerò poi un controllo per fare in modo
        #che sia l'unica estensione supportata dal programma), quindi saranno contenute in un dizionario con chiavi 
        #le domande e valori dei sotto-dizionari con le 4 risposte disponibili. 
        #creo quindi una lista di dizionari cosi da poterle poi mescolare con il metodo shuffle() del modulo random importato
        self.domande = list(domande)
        self.punteggio = 0
        self.vite = 3

    
    def avvia_gioco(self):
        '''Metodo della classe Quiz che si occupa dell'avvio della partita e della gestione di domande e vite'''

        #prima di avviare il ciclo for, mescolo le domande, così da non rischiare (qualora lo facessi all'interno)
        #che le domande vengano riproposte una volta rimescolate
        random.shuffle(self.domande)
        
        #ciclo sulle domande presenti nella lista
        for domanda in self.domande:

            #eseguo un controllo sul numero di vite rimanenti al giocatore self.giocatore
            if self.vite > 0:

                #comandi di semplice sviluppo interattivo del gioco
                #ad ogni iterazione ricordo al giocatore il numero di vite rimanenti
                print(f'\nLe vite a disposizione sono: {self.vite}. ')
                print(f'Il tuo punteggio è al turno corrente è: {self.punteggio}')
                print(f'\nEstraggo la prossima domanda...')
                print(f"Procedimento completato. La domanda alla quale si deve rispondere fa parte della categoria {domanda['categoria']} ")
                print(f"In caso di vittoria si riceveranno quindi {domanda['punti']} punti. Ecco il quesito: ")
                #stampo la domanda accedendo alla chiave 'testo_domanda' e stampando il rispettivo valore, ossia il testo effettivo
                print(f"\n{domanda['testo_domanda']}")

                #stampo dentro questo ciclo for tutte le opzioni presenti nel dizionario alla chiave 'opzioni'
                for opzione in domanda['opzioni']:
                    print(opzione)

                #blocco in cui facciamo scegliere al giocatore la risposta che secondo lui è corretta
                #utilizziamo la sintassi try-except all'interno di un ciclo while per fare in modo che 
                #venga scelta l'opzione coerentemente con le lettere
                
                #utilizzo un flag manuale per fare in modo di non uscire dal ciclo while finchè
                #non viene scritta correttamente la risposta
                n_test = 0

                lista_lettere = ['A', 'B', 'C', 'D']    
                
                while n_test == 0:
                    
                    try: 
                        #le risposte del dizionario saranno scritte in lettera maiuscola generalmente, utilizzo il
                        #metodo upper per evitare che ci siano problemi di battitura tra maiuscole e minuscole
                        scelta_giocatore = input('\nQual è la risposta corretta? ').upper().strip()

                        scelta_giocatore[0]

                        if scelta_giocatore not in lista_lettere:
                            raise ValueError

                        else: 
                            #se non ho problemi nella scelta della risposta, esco dal while cambiando il flag in 
                            #un numero diverso da 0
                            n_test = 1

                    except IndexError:
                        print('\nAttenzione! Si prega di digitare qualcosa prima di continuare')
                    
                    except ValueError:
                        print('\nAttenzione! Si prega di scrivere una tra le 4 lettere che si vedono a schermo. ')

                
                #controlliamo se la scelta del giocatore corrisponde alla risposta corretta, accedendo come sempre al dizionario
                if scelta_giocatore == domanda['risp_corretta']:

                    print(f'\nComplimenti! La risposta "{scelta_giocatore}" era proprio quella corretta! ')

                    #assegno i punti corrispondenti alla difficoltà della domanda
                    self.punteggio = self.punteggio + domanda['punti']

                #cosa succede se la scelta del giocatore è errata
                else:

                    print(f"\nPeccato! La risposta '{scelta_giocatore}' non era quella corretta. Avresti dovuto scegliere {domanda['risp_corretta']}.")

                    #tolgo una vita avendo sbagliato la risposta
                    self.vite = self.vite - 1
            
            #se ho zero vite, allora
            else:

                print('GAME OVER! Ci dispiace dirti che hai esaurito le vite a disposizione!')

                #esco dal ciclo for con break, perchè non ha piu senso selezionare ulteriori domande visto che le vite sono finite
                break
            
        #fuori dal ciclo for, tengo traccia dei progressi fatti in termini di punteggio
        #il tutto verrà poi salvato in un file tramite un metodo opportuno che definirò successivamente

        print(f"\nLa partita è terminata! Caro {self.nome}, il tuo punteggio è stato il seguente: {self.punteggio} punti.  ")


    def aggiorna_classifica(self, nome_file = 'classifica.json'):
        '''Metodo che permette di aggiornare la classifica sulla base dei punteggi dei turni precedenti'''
        #di default impongo che il nome della classifica sia classifica.json
        #per questo gioco utilizziamo solamente file in formato .json così da avere già la struttura di 
        #dizionario, ottimale per la struttura di questo progetto
        #Altra nota per questo punto. Se un giocatore che ha già giocato decide di rigiocare con lo stesso nome,
        #il punteggio non viene sovrascritto, ma viene salvato un punteggio ulteriore

        try: 
            #apro in modalità lettura il file json con la classifica all'interno di un blocco try-except
            with open(nome_file, 'r') as file_json:
                #la classifica sarà una lista di dizionari, contenenti nome e rispettivo punteggio
                lista_punteggi = json.load(file_json)

        except FileNotFoundError:

            print(f"Errore! Il file '{nome_file}' non è stato trovato!")
            
            #con una logica simile ad un punto dell'esercizio 6, inizializziamo una lista vuota per fare in modo di non
            #far andare il programma in crush critico
            lista_punteggi = []

        #creo il dizionario da inserire nella lista per il punteggio appena registrato!
        nuova_aggiunta = {'giocatore' : self.nome, 'punteggio' : self.punteggio}
        lista_punteggi.append(nuova_aggiunta)

        #estraggo il numero di giocatori all time che hanno giocato al gioco del quiz
        n = len(lista_punteggi)

        #inizio l'algoritmo di ordinamento manuale della lista(già visto nell'esercizio 2)
        for i in range(n):
            for j in range(n - i - 1):
                #controllo sul punteggio, accedendovi nel metodo classico dei dizionari
                if lista_punteggi[j]['punteggio'] < lista_punteggi[j+1]['punteggio']:
                    #inizializzo la solita variabile temporanea per non sovrascrivere
                    temporanea = lista_punteggi[j]
                    lista_punteggi[j] = lista_punteggi[j+1]
                    lista_punteggi[j+1] = temporanea

        #ciò che devo salvare come attributo della classe è solamente la lista dei punteggi ordinata
        #se mettessi subito il tutto come parametro della classe, dovrei passare al metodo ogni volta la vecchia
        #classifica, ma questo non implicherebbe che ciò esista già e avrei problemi di controllo
        self.classifica_modificata = lista_punteggi


    def salva_classifica(self):
        '''Salva in memoria un file .json con la classifica dei punteggi, al momento in cui viene chiamata'''
        
        with open('classifica.json', 'w') as f:
            json.dump(self.classifica_modificata, f)

        print("La classifica è stata salvata correttamente con nome 'classifica.json'")


def scelta_domande_json():
    '''Si occupa della scelta interattiva delle domande che entreranno a fare parte del gioco, fatta dal creatore del gioco'''

    #inizializzo una lista vuota, che verrà poi popolata da dizionari contenenti tutte le informazinoni relative alle singole domande
    #notiamo che il numero di domande in questo caso non è più fissato, ma è possibile che lo scelga il creatore interattivamente
    #Non forzo quindi più il gioco ad avere 15 domande
    lista_domande = []

    print('\nINSERIMENTO DOMANDE E CONFIGURAZIONE DEL GIOCO ')
    print('(riservato al creatore o a un soggetto diverso dal giocatore)')

    #inizializzo il solito flag per il ciclo while successivo
    flag = 0
    
    while flag == 0:
        
        #faccio scegliere al creatore il numero delle domande che si vogliono inserire nel gioco
        num_dom = input('\nQuante domande si vogliono inserire per il gioco? ').strip()
        
        try:
            #provo a forzare un IndexError
            num_dom[0]

            #provo a forzare un ValueError, dando un nuovo nome a questa variabile per il controllo successivo
            num_dom_mod = int(num_dom)

            if num_dom_mod <= 0:

                print('Spiacente! Inserire un numero intero valido!')
                #faccio proseguire il ciclo per entrare nel blocco except con questo continue
                continue
            
            #se arrivo a questo punto, è tutto inserito correttamente
            flag = 1
            
        except IndexError:
            print('Spiacente! Scrivere qualcosa prima di confermare. ')

        except ValueError:
            print('Spiacente! Inserire un numero intero valido. ')



    #ciclo su tutte le domande possibili
    for i in range(num_dom_mod):

        #inizializzo il flag che mi servirà nel ciclo while sottostante
        flag = 0
        
        while flag == 0:


            #faccio scegliere al creatore il testo della domanda, utilizzando .strip() per evitare che il try venga bypassato 
            #premendo semplicemente spazio e poi invio
            scelta_domanda = input(f'\nInserisci il testo della domanda numero {i+1}, scrivendo caratteri appropriati e testo comprensibile: ').strip()
        
            try:

                #cerco di forzare un IndexError qualora non venga scritto nulla
                scelta_domanda[0]

                #se non trovo errori, esco dal ciclo while e poi termino il tutto
                flag = 1

            except IndexError:
                print('Spiacente! Scrivere qualcosa prima di confermare. ')

        #ciclo dedicato alla scelta delle 4 risposte possibili per la domanda i+1
        #inizializzo la lista vuota che verrà riempita con le opzioni di risposta per la corrispondente domanda i+1
        opzioni = []

        #inizializzo la lista delle lettere accettate per la scrittura delle opzioni per le risposte alle domanda
        lettere = ['A', 'B', 'C', 'D']
        
        #l'obiettivo di questo ciclo for è quello di popolare la lista delle opzioni per la domanda i+1
        for lettera in lettere: 
            
            #inizializzo un flag per uscire dal ciclo while una volta verificato il try
            flag = 0
            
            while flag == 0:

                #faccio scegliere al creatore l'intera collezione di risposte per la domanda corrente numero i+1
                opz = input(f"\nInserisci l'opzione di risposta {lettera}. ").strip()
            
                try: 

                    #provo a forzare un index error qualora non sia stato digitato nulla
                    opz[0]

                    #aggiorno il flag se il primo controllo ha successo
                    flag = 1

                except IndexError:
                    print('Spiacente! Scrivere qualcosa prima di confermare.')
                
            
            #popolo la lista delle opzioni per la domanda i+1
            opzioni.append(f'{lettera}) {opz}')

        #ciclo dedicato alla scelta dell'opzione corretta tra quelle precedentemente create
        flag = 0
        
        while flag == 0:
            
            #solita tecnica con upper() e strip() per evitare trucchi strani da parte del giocatore
            risp_cor = input(f'Qual è la risposta corretta per questa domanda? (scrivere una lettera) ').upper().strip()

            #faccio qui un semplice controllo if-else per verificare l'inserimento corretto della lettera
            if risp_cor in lettere:

                #esco in questo caso dal ciclo while ponendo il flag = 1
                flag = 1

            #se ciò che scrivo non è tra le lettere accettate, printo un messaggio di errore
            else: 
                print('Attenzione! Si prega di inserire una tra le lettere A, B, C o D. ')

        #gestione della parte relativa alla scelta della categoria e del punteggio per la domanda i
        
        #in questo punto creo un dizionario per automatizzare l'inserimento del punteggio
        mappa_punti = {
            'facile': 1,
            'intermedia': 3,
            'difficile': 5,
            'molto difficile': 10
        }
        
        
        flag = 0

        while flag == 0:

            #applico come al solito in serie i metodi lower e strip per evitare problemi
            cat = input('Inserisci la categoria della domanda inserita (facile, intermedia, difficile, molto difficile): ').lower().strip()

            try:

                cat[0]

                #controllo sull' inserimento di nomi accettabili già presenti nel dizionario mappa_punti come chiavi
                if cat in mappa_punti:

                    categoria = cat
                    #accedo al valore relativo alla chiave cat nel dizionario
                    punti = mappa_punti[cat]

                    flag = 1

                else:

                    print('Categoria non valida! Scegliere tra quelle indicate. ')

            except IndexError:
                print('Spiacente! Scrivere qualcosa prima di confermare.')

        #creazione del dizionario relativo alla domanda i+1 con le info richieste, che dovrà essere poi inserita nella 
        #lista opportuna delle domande di cui sopra e sotto
        dizionario_domanda = {
            'categoria': categoria,
            'punti': punti,
            'testo_domanda': scelta_domanda,
            'opzioni': opzioni,
            'risp_corretta': risp_cor

        }

        # aggiungiamo il dizionaio relativo alla domanda alla lista finale delle domande
        lista_domande.append(dizionario_domanda)
    
    #salvataggio della lista completa delle domande come un file.json

    with open ('domande.json', 'w') as scrittura_file:
        json.dump(lista_domande, scrittura_file)

    print(f"\nFile 'domande.json' creato correttamente, con al suo interno {num_dom_mod} domande!  ")


def funzione_domande_test():
    '''Genera automaticamente un file domande.json con domande preimpostate per iniziare subito il gioco'''
    
    #inserisco manualmente le domande e i rispettivi dati come una lista di dizionari
    #le domande inserite saranno 15

    domande_semplicita = [
        {
            'categoria' : 'facile', 'punti' : 1 , 
            'testo_domanda' : 'Qual è la capitale della Colombia? ', 
            'opzioni' : ['A) Buenos Aires', 'B) Buenaventura', 'C) Bogotà', 'D) Caracas'] , 
            'risp_corretta' : 'C'

        },
        {
            'categoria' : 'facile', 'punti' : 1 , 
            'testo_domanda' : 'Dove si trova il Taj Mahal? ', 
            'opzioni' : ['A) India', 'B) Cina', 'C) Kazakistan', 'D) Thailandia'] , 
            'risp_corretta' : 'A'

        },
        {
            'categoria' : 'facile', 'punti' : 1 , 
            'testo_domanda' : "Chi ha diretto il film di animazione 'E.T.' ? ", 
            'opzioni' : ['A) Paolo Sorrentino', 'B) Christopher Nolan', 'C) Steven Spielberg', 'D) Quentin Tarantino'] , 
            'risp_corretta' : 'C'

        },
        {
            'categoria' : 'facile', 'punti' : 1 , 
            'testo_domanda' : "Qual è l' ingrediente caratteristico della pasta alla norma, ricetta tipica siciliana? ",
            'opzioni' : ['A) Guanciale','B) Peperoni', 'C) Olive', 'D) Melanzane'] , 
            'risp_corretta' : 'D'

        },
        {
            'categoria' : 'facile', 'punti' : 1 , 
            'testo_domanda' : "Qual è il nome dell'attuale presidente della Francia? " , 
            'opzioni' : ['A) Emmanuel Macron', 'B) Marine LePen', 'C) Nicolas Sarkozy', 'D) Paul Degas'] , 
            'risp_corretta' : 'A'

        },
        {
            'categoria' : 'intermedia', 'punti' : 3 , 
            'testo_domanda' : "Qual è l'album musicale più venduto della storia? ", 
            'opzioni' : ['A) Starboy di TheWeekend', 'B) Thriller di Michael Jackson', 'C) Back in Black degli ACDC', 'D) Scorpion di Drake'] , 
            'risp_corretta' : 'B'

        },
        {
            'categoria' : 'intermedia', 'punti' : 3 , 
            'testo_domanda' : 'In quale unità di misura è espressa in genere la corrente elettrica? ', 
            'opzioni' : ['A) Ohm', 'B) Ampere', 'C) Volt', 'D) Chilogrammi' ] , 
            'risp_corretta' : 'B'

        },
        {
            'categoria' : 'intermedia', 'punti' : 3 , 
            'testo_domanda' : "Chi ha vinto la medaglia d'oro nei 100m piani alle Olimpiadi di Tokyo 2020? ", 
            'opzioni' : ['A) Usain Bolt', 'B) Justin Gatlin', 'C) Marcell Jacobs', 'D) Matteo Berrettini'] , 
            'risp_corretta' : 'C'

        },
        {
            'categoria' : 'intermedia', 'punti' : 3 , 
            'testo_domanda' : 'In che anno è morto JFK? ', 
            'opzioni' : ['A) 1972', 'B) 1958', 'C) 1960', 'D) 1963'] , 
            'risp_corretta' : 'D'

        },
        {
            'categoria' : 'intermedia', 'punti' : 3 , 
            'testo_domanda' : 'Qual è la birra irlandese più famosa? ', 
            'opzioni' : ['A) Guinnes', 'B) Murphys' , 'C) Beamish', 'D) Moretti' ] ,
            'risp_corretta' : 'A'

        },
        {
            'categoria' : 'difficile', 'punti' : 5 , 
            'testo_domanda' : 'Che cosa è il desametasone? ', 
            'opzioni' : ['A) Un ormone', 'B) Una proteina', 'C) Un neurotrasmettitore ', 'D) Un corticosteroide'] , 
            'risp_corretta' : 'D'

        },
        {
            'categoria' : 'difficile', 'punti' : 5 , 
            'testo_domanda' : "Come viene chiamato l'anno più prolifico del fisico Albert Einstein? " , 
            'opzioni' : ['A) Annus Aureus', 'B) Annus Magnus', 'C) Annus Domini' , 'D) Annus Mirabilis'] ,
            'risp_corretta' : 'D'

        },
        {
            'categoria' : 'difficile', 'punti' : 5 , 
            'testo_domanda' : 'Quale razza di pecora è famosa per la sua lana di alta qualità? ', 
            'opzioni' : ['A) Merino', 'B) Massese', 'C) Alcarrena', 'D) Appenninica'] , 
            'risp_corretta' : 'A'

        },
        {
            'categoria' : 'molto difficile', 'punti' : 10 , 
            'testo_domanda' : 'Chi detiene il record mondiale non ufficiale nella distanza della Maratona? ', 
            'opzioni' : ['A) Jacob Kiplimo', 'B) Yeman Crippa', 'C) Eliud Kipchoge', 'D) Mo Farah'] , 
            'risp_corretta' : 'C'

        },
        {
            'categoria' : 'molto difficile', 'punti' : 10 , 
            'testo_domanda' : 'Per quali numeri naturali il gruppo delle permutazioni Sn è risolubile? ', 
            'opzioni' : ['A) Solo per n = 2', 'B) Per n compreso tra 2 e 4', 'C) Per ogni n', 'D) Non lo è mai'] , 
            'risp_corretta' : 'B'

        }


    ]

    #creo il file json con queste domande

    with open('domande.json', 'w') as file_testo:
        json.dump(domande_semplicita, file_testo )

    print(f"\nFile 'domande.json' creato correttamente con 15 domande di default.")
    print('Si prega di riavviare il programma selezionando la modalità 2.')


def messaggio_regolamento():
    messaggio = '''Benvenuti nel "QuizPythonico" creato da Filippo Bisognin!
    
    REGOLAMENTO

    Il giocatore potrà scegliere tra 4 possibili opzioni, a seconda di ciò che vuole fare.
    Per ogni modalità di gioco, si avranno a disposizione 3 vite e ne verrà sottratta una ad 
    ogni errore. 
    Il gioco terminerà una volta terminate le vite oppure una volta data una risposta a tutte
    le domande possibili. 

    Si prega di giocare lealmente e...che vinca il migliore!
    '''
    print(messaggio)





def main():
    '''Funzione che gestisce l'interfaccia del giocatore e lo svolgimento del gioco "Quiz"'''

    print('\nMENU PRINCIPALE DEL GIOCO')
    messaggio_regolamento()
    print('\nLe opzioni sono le seguenti:')
    print('\n1. Crea manualmente un nuovo gruppo di domande, in numero a tua scelta (riservato ad un utente diverso dal giocatore). ')
    print('2. Gioca al Quiz nella modalità classica')
    print('3. Gioca al Quiz nella modalità rapida, usando un insieme di domande preimpostate e scelte dagli sviluppatori.')
    print('4. Visualizza la classifica All-Time in un file .json')


    #solito controllo sfruttando il flag opportuno
    flag = 0
    
    #ciclo while per far inserire queste quantità "all' infinito" finchè non sono accettate
    while flag == 0:

        #faccio scegliere al giocatore (o ad un altro utente) l'azione che vuole compiere, sulla base di quelle presenti nel menù
        scelta = input('\nCosa si desidera fare? ').strip()
    
        #controllo sulla scelta che fa l'utente
        try:
            scelta[0]

            #faccio in modo di trovare un controllo per avere numeri interi solamente compresi tra 1 e 4
            scelta_mod = int(scelta)

            if scelta_mod <= 0 or scelta_mod > 4:

                print('Spiacente! Inserire un numero intero valido!')

                #continue per fare in modo di tornare all'inizio del ciclo while e quindi far reinserire l'input
                continue
            
            #se arrivo qui, gli input sono corretti
            flag = 1

        except  IndexError:
            print('Spiacente! Scrivere qualcosa prima di confermare.')

    #vediamo ora quale è stata la scelta del giocatore

    if scelta == '1':

        #chiamo la funzione grazie alla quale posso scrivere le domande personalizzate in file .json
        scelta_domande_json()

        print('\nOra puoi avviare il gioco, digitando 2 una volta fatto ripartire il programma. ')
    
    elif scelta == '2':

        nome_file = 'domande.json'

        #faccio scegliere il nome al giocatore con il solito trucco di strip(). notare che se non scrivo nulla mi verrà assegnato un 
        #nome utente di default, come scritto direttamente sopra quando ho definito l'inizializzazione della classe
        nome_utente = input('Inserisci il tuo nome giocatore: ').strip()
        
        #try-except per controllare se il file esista effettivamente o meno e le solite condizioni sull'inserimento del nome
        #qui non necessito di un ciclo while perchè tanto impongo al programma di uscire direttamente dal ciclo
        try:
            
            with open(nome_file, 'r') as fi:
                domande_caricate = json.load(fi)

            #controllo se il file con le domande è vuoto
            if domande_caricate is None:
                print('Spiacente! Il file caricato con le domande è vuoto')

            #se arrivo qui è tutto okay e posso chiamare i metodi del Quiz e iniziare la partita

            partita = Quiz(domande_caricate, nome_utente)

            #qui prima aggiorno e poi salvo perchè l'attributo self.classifica_modificata viene 
            #creato solamente in aggiorna classifica, quindi ecco giustificato la scelta dell' ordine
            partita.avvia_gioco()
            partita.aggiorna_classifica()
            partita.salva_classifica()

        except FileNotFoundError:
            print("\nErrore! Il file 'domande.json' non è stato trovato.")
            print("Riavvia e scegli l'opzione 1 per creare le domande o crea prima un file. ")


    elif scelta == '3':

        funzione_domande_test()
    
    elif scelta == '4':
        
        print("\nEcco la classifica ALL TIME del Quiz: " )

        try:

            #controllo se il file salvato dal metodo salva_classifica() sia vuoto o non esistente
            with open('classifica.json', 'r') as f:
                classifica = json.load(f)

                #controllo se la classifica sia vuota o meno
                if classifica is None:
                    print('Spiacente! La classifica è ancora vuota')
            
                else:
                    #utilizzo una variabile ausiliaria per contare la posione e stampare coerentemente
                    posizione = 1

                    #estraggo dal dizionario i dati che ci servono per stamparli in modo ordinato
                    for record in classifica:

                        nome = record['giocatore']
                        punti = record['punteggio']

                        print(f'Posizione: {posizione} ; Nome: {nome} ; Punteggio: {punti} ')

                        posizione = posizione + 1

        except FileNotFoundError:
            print('Spiacente! Nessun dato trovato.')

        #avevo fatto un test provando a considerare un file json vuoto per indicare la classifica
        #da ricerche sulla pagina json e su qualche forum, ho trovato questa soluzione
        except json.JSONDecodeError:
            print('Spiacente! Il file sembrerebbe essere vuoto')
    

    else:
        print("Spiacente! Scelta non valida. Riavviare il programma e selezionare un comando tra quelli dell' elenco")


main()

        








    







        











                    










