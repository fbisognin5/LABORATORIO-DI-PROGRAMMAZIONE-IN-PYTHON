import json
import random

def scelta_parole_json():
    '''Si occupa della scelta interattiva delle parole che entreranno a fare parte del gioco
    tramite un approccio EAFP per il controllo degli errori
    '''
    
    
    alfabeto = 'abcdefghijklmnopqrstuvwxyzàèéòù'
    #faccio scegliere all'utente il numero di parole con le quali vuole giocare 
    #e che verranno estratte "a caso" tramite il modulo random
    scelta = input('\nQuante parole si vogliono inserire nel futuro file .json? ')

    #al posto del blocco "if" usiamo un try con vari except
    try: 
        
        #per controllare se abbiamo effettivamente un errore di tipo "IndexError", forziamo un'azione
        #grazie alla quale si possa effettivamente trovare un errore del genere
        prima_lettera = scelta[0]

        scelta_finale = int(scelta)


        if scelta_finale <= 0:

            raise ValueError
    
    #una mancata scrittura di un carattere dove richiesta genera un IndexError
    except IndexError:

        print('\nSpiacente! Si è verificato un errore. Si prega di ricominciare il procedimento, digitando qualcosa prima di proseguire.')


    #avremmo qui un ValueError
    except ValueError:

        print(f'\nSpiacente! Si è verificato un errore. Scrivere un numero intero valido')

    
    #inizializzo la variabile "lista parole" ad una lista vuota che riempirò sotto
    #e la stringa alfabeto per semplicità nel controllo
    lista_parole = []
    #le lettere sono in minuscolo e questo giustifica la scelta del metodo lower()
    #successivamente
    alfabeto = 'abcdefghijklmnopqrstuvwxyzàèéòù'

    lunghezza = len(lista_parole)



    while lunghezza < scelta_finale:
        
        try:

            #faccio scegliere la parola all' utente in modo interattivo e poi trasformo tutto in minuscolo
            #cosi da evitare errori successivamente
            parola = input(f'\nDigitare la parola numero {lunghezza+1} da inserire nella lista: ').lower()

            #mi serve per scatenare l'index error qualora non venga inserito nulla e venga prmeuto semplicemente invio
            #analogo a quanto fatto sopra
            test_vuoto = parola[0]
            
            
            for carattere in parola:

                if carattere not in alfabeto:

                    #qui serve un raise per generare un ValueError, perchè altrimenti python non darebbe come errore
                    #la scrittura di un carattere diverso da una lettera
                    raise ValueError(f'Il carattere {carattere} non è ammesso')

            if parola in lista_parole:

                #anche qui utilizzo raise per generare un errore, visto che per python non è un problema
                #se inserisco un elemento gia presente in una determinata lista
                raise ValueError(f'La parola "{parola}" è gia stata inserita precedentemente')

            if len(parola) < 2:

                    #utilizzo raise per controllare se la parola è 
                    raise ValueError(f'La parola "{parola}" è troppo corta!')

            #devo per forza spostare l'aggiunta della parola prima dell'except cosi da non 
            #far eseguire comunque il comando anche dopo il blocco di eccezioni
            lista_parole.append(parola)
            print(f"\nLa parola '{parola}' è stata inserita con successo! ")

            lunghezza = lunghezza + 1

 
        except IndexError:

            print('\nSpiacente! Si è verificato un errore. Scrivere qualche lettera sulla tastiera')
        

        except ValueError as v_e:

            print(f'\nSpiacente! {v_e}')


    #trasformo la lista in una stringa cosi da visualizzare meglio le parole scelte dall'utente(diverso dal giocatore)
    stringa_parole =','.join(lista_parole)
    print(f'\nLa lista finale delle parole è scelte è {stringa_parole}.')

    #scrivo un file json contente le parole scelte interattivamente dall'utente, chiamato 'parole.json'

    
    with open ('parole.json', 'w') as scrittura_file:
        json.dump(lista_parole, scrittura_file)

    print(f"\nFile 'parole.json' creato correttamente, con al suo interno {lunghezza} parole!  ")



def preparazione_gioco():
    '''Controlla l'esistenza del file .json e imposta la generazione casuale di parole'''

    #assegno la variabile 'documento' al nome in questione
    documento = 'parole.json'

    #qui controllo se effettivamente il file esiste tramite con un blocco try-except
    try:
        #apro il documento in modalità di lettura, visto che devo solamente estrarne il contenuto 
        #e generare la parola da indovinare in modo casuale. non ritengo necessario usare as per scrivere il nome
        #dell' alias
        with open(documento, 'r') as json_file:
            #leggo il file json con il metodo load(), estraendo la lista di parole
            lista = json.load(json_file)


        #creo una istanta Random e mescolo la lista
        random_generator = random.Random()
        random_generator.shuffle(lista)
            
        #per convenzione, estraggo la parola della lista mescolata corrispondente all' indice 0
        #della lista, cioè quella che si trova in prima posizione!
        parola_scelta = lista[0]
        
        #non serve alcun index error generato da raise qui,visto che se la lista è vuota, si blocca subito
        #appurato che il file esiste e che la lista di parole non sia vuota, ritorniamo la parola scelta,
        #che sarà la parola che il nostro utente dovrà indovinare
        return parola_scelta

    #gestisco con questo except un'eventuale (precedente) mancata creazione del file.json
    except FileNotFoundError:
        print(f'Spiacente! Il file {documento} non esiste. Si prega di crearlo prima di giocare')

    except IndexError as i_e:
        print(f'Il file {documento} è vuoto,ma {i_e}')


def parte_tentativi_grafica (tentativi):
    '''Si occupa della stampa a schermo dei disegni dell'impiccato per tenere conto delle vite rimaste,
        ricevendo i tentativi rimanenti all'utente per indovinare la parola
    '''
    #io ho sempre giocato al gioco dell'impiccato con 6 vite, senza contare la costruzione del patibolo come vite
    #in caso contrario base aggiungere 3 vite con opportuna implementazione grafica e variazioni nel codice
    #che riguardano esclusivamente il numero delle vite

    #la rappresentazione grafica avviene tramite l'utilizzo di stringhe che creo "a mano" qui sotto
    #da ricerche su internet, visto che non mi printava correttamente il backslash (probabilmente perchè
    #l'interprete lo vedeva come un "a capo", ho trovato che bastava scrivere la lettera "r" per dire all' interprete
    #di "stampare tutto cosi com'è")
    vite = [ 
        r'''
                _ _ _ _ _
                |      |
                |      0 
                |     /|\
                |     / \
                |       
        _ _ _ _ _ _ _ _ _ _ _
    
        ''', #0 tentativi rimanenti(sconfitta e fine della partite)
        r'''
                 _ _ _ _ _
                |      |
                |      0 
                |     /|\
                |     / 
                |       
        _ _ _ _ _ _ _ _ _ _ _
        
        ''', #1 tentativo rimanente 
        r'''
                _ _ _ _ _
                |      |
                |      0 
                |     /|\
                |      
                |       
        _ _ _ _ _ _ _ _ _ _ _
        
        ''', #2 tentativi rimanenti
        r'''
                 _ _ _ _ _
                |      |
                |      0 
                |     /|
                |      
                |       
        _ _ _ _ _ _ _ _ _ _ _
        
        ''', #3 tentativi rimanenti
        r'''
                _ _ _ _ _
                |      |
                |      0 
                |      |
                |      
                |       
        _ _ _ _ _ _ _ _ _ _ _
        
        ''', #4 tentativi rimanenti
        r'''
                _ _ _ _ _
                |      |
                |      0 
                |      
                |      
                |       
        _ _ _ _ _ _ _ _ _ _ _

        ''', #5 tentativi rimanenti
        r'''
                _ _ _ _ _
                |      |
                |       
                |      
                |      
                |       
        _ _ _ _ _ _ _ _ _ _ _ 

        ''' #6 tentativi rimanenti (siamo all'inizio del gioco)
    ]

    if tentativi >= 0 and tentativi <= 6:

        print(vite[tentativi])


def organizzazione_gioco():
    '''Si occupa della gestione di errori ed eccezione nella parte di inserimento lettere e coordina le altre funzioni definite'''

    #controllo con approccio EAFP sull' eventualità in cui preparazione_gioco restituisca una soluzione vuota (se premiamo solo invio ad esempio)
    try: 
    
        soluzione = preparazione_gioco()

        length = len(soluzione)
    
    except TypeError:

        print('\nImpossibile avviare il gioco. Controllare i messaggi precedenti')

    
    
    #qualora si considerasse un gioco dell'impiccato diverso, basta semplicemente modificare
    #il numero di tentativi disponibili e quindi la lunghezza della lista di cui sotto
    tentativi = 6

    #creo due liste vuote in cui inserirò tutte le lettere corrette e non
    #cosi da poter tenere conto di errori e di successi
    lettere_indovinate = []
    lettere_errate = []

    lista_progressi = []
    #inizializzo la variabile 'lunghezza soluzione' per poter inizializzare la lista di cui sotto
    
    lunghezza_sol = len(soluzione)
    
    #popolo questa lista con una serie di trattini così da poterci inserire le lettere
    for i in range(lunghezza_sol):
        lista_progressi.append('_')

    #introduzione grafica al gioco dell' impiccato
    print("   IL GIOCO DELL' IMPICCATO   ")
    print('\n   REGOLE   ')
    print('\nUn utente diverso dal giocatore ha scritto un file .json con delle parole a sua scelta, in numero come in significato. ')
    print('\nIl giocatore avrà 6 vite, cioè 6 occasioni per indovinare la parola segreta, scelta casualmente dalla lista di cui sopra. ')
    print('\nIl giocatore potrà tentare di indovinare una lettera alla volta. ')
    print('\nLe lettere "a" e "à" sono considerate diverse, così così come tutti i caratteri accentati con quelli non accentati. ')
    print('\nLa gestione di eventuali errori sarà gestita automaticamente e interamente dal programma. ')
    print('\nIl giocatore potrà visualizzare a schermo i progressi relativi al gioco e alle vite rimanenti. ')
    print('\nBuona fortuna!' )

    #inizializzo la variabile alfabeto che mi servirà all' interno del ciclo while
    alfabeto = 'abcdefghijklmnopqrstuvwxyzàèéòù'
    
    #ciclo while di controllo sui progressi del giocatore
    while tentativi > 0 and '_' in lista_progressi:

        #åggiorno il giocatore sulle sue vite stampando a schermo le loro rappresentazioni
        parte_tentativi_grafica(tentativi)
        
        #aggiorno il giocatore sui suoi successi ed insuccessi
        print(f'\nI tentativi rimanenti sono {tentativi} ')
        #compongo una stringa a partire dalla lista_progressi, con i caratteri rimanenti distanziati
        #di uno spazio, grazie al metodo .join()
        print(f'\nLa parola da indovinare è: {' '.join(lista_progressi)}')
        #stessa logica di cui immediatamente sopra
        
        if tentativi != 6:
            print(f'\nLe lettere sbagliate fino ad ora sono state: {' , '.join(lettere_errate)}')

        #raccolgo nel blocco try tutti i controlli fatti precedentemente con if-else
        try:
            #come già fatto all' inizio, trasformo in minuscolo in automatico per evitare di fare il controllo sul 
            #carattere maiuscolo/minuscolo
            mossa = input('\nInserire una lettera: ').lower()

            #forzo un index error qualora non si digiti alcun carattere e si prema invio
            testo_vuoto = mossa[0]

            #controllo sul numero di lettere inserite dall'utente
            if len(mossa) > 1:

                #ammetto che la lunghezza accettata sia maggiore di uno solamente qualora si volesse indovinare la soluzione
                if mossa != soluzione:

                    raise ValueError(f'La parola "{mossa}" è sbagliata!') 
                
                lista_progressi = list(soluzione)
                print(f'\nFantastico! Hai indovinato la parola intera! La soluzione è proprio {mossa}')
                #utilizzo qui il break per interrompere subito il ciclo ed uscire per stampare subito il messaggio di vittoria della partita
                break
            

            #mossa è una lettera in questo caso, quindi basta vedere se è tra i caratteri accettati (cioè in 'alfabeto')
            if mossa not in alfabeto:

                #genero un ValueError su questa condizione
                raise ValueError(f'Errore! "{mossa}" non è un carattere accettato')
        
            #controlliamo se la lettera inserita è gia stata inserita
            if mossa in lettere_errate or mossa in lettere_indovinate:

                #genero un ValueError su questa condizione
                raise ValueError(f'Errore! Hai già provato con la lettera "{mossa}"')

            #condizioni di aggiornamento della parola/vittoria della partita/sconfitta
            #se il codice arriva qui, abbiamo fatto un inserimento corretto della lettera e dunque non cambia nulla rispetto
            #a quanto fatto prima, con approccio LBYL

            if mossa in soluzione:

                print(f'\nBingo! La lettera {mossa} è presente nella parola da indovinare.')

                #aggiorno la lista di lettere che ho già indovinato
                lettere_indovinate.append(mossa)
        
                #aggiorno la rappresentazione parziale (progressi) della mia soluzione
                for i in range(lunghezza_sol):
                
                    #condizione di controllo sulla i-esima lettera della parola da indovinare
                    if soluzione[i] == mossa:
                    
                        #rimpiazzo l'underscore con la lettera indovinata
                        lista_progressi[i] = mossa

            else: 
                print(f'\nSpiacente! La lettera {mossa} non compare tra le lettere della soluzione.')

                #aggiorno la lista delle lettere sbagliate
                lettere_errate.append(mossa)
            
                #diminuisco il numero di tentativi
                tentativi = tentativi - 1 

                #rappresento la situazione "vite del giocatore"
                parte_tentativi_grafica(tentativi)


        #gestisco l'errore che eventualmente si presenta non scrivendo nulla prima di inviare
        except IndexError:
            
            print('\nNon hai scritto nulla! Riprovare per continuare il gioco. ')


        #gestisco gli errori che si presentano, una volta generati da raise per i motivi scritti sopra
        except ValueError as v_e:
            print(f'\nAttenzione! {v_e}')

            if "è sbagliata!" in str(v_e):
                tentativi -= 1


    #rappresento alla fine la situazione vite, distinguendo tra le due situazioni
    if '_' not in lista_progressi:
        print(f'\nVittoria! La parola era proprio "{soluzione}"!')

    else:
        parte_tentativi_grafica(0)
        print(f'\nSconfitta! La parola da indovinare era "{soluzione}"!')   

def main():
    
    try:
        scelta_parole_json()

        organizzazione_gioco()
    
    except Exception as ex:
        print(f'\nSi è verificato il seguente errore critico : "{ex}". Impossibile avviare la partita')


main()