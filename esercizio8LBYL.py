import os
#importo il modulo os per far interagire l'interprete con il sistema operativo del ocmputer
#ho dovuto importarlo dopo ricerche su internet perchè non riuscivo ad eseguire il controllo 
#sull' esistenza del file .json mediante l'approccio LBYL
import json
import random

def scelta_parole_json():
    '''Si occupa della scelta interattiva delle parole che entreranno a fare parte del gioco
    tramite un approccio LBYL per il controllo degli errori
    '''

    numeri = ['0','1','2','3','4','5','6','7','8','9']
   
    #faccio scegliere all'utente il numero di parole con le quali vuole giocare 
    #e che verranno estratte "a caso" tramite il modulo random
    scelta = input('\nQuante parole si vogliono inserire nel futuro file .json? ')


    if scelta == '':

        print('\nSpiacente! Si prega di ricominciare il procedimento, digitando qualcosa prima di proseguire. ')

        #scrivo return False per dire all' interprete che una condizione ha fallito nel controllo che farò nel main
        #e per far uscire immediatamente l'interprete. cosi sarà fatto anche negli altri punti che svilupperò
        return False

    for carattere in scelta:

        if carattere not in numeri:

            print('\nSpiacente! Si prega di ricominciare il procedimento, inserendo solamente dei numeri. ')

            return False

    
    #sono sicuro al 100% che ci sia un numero, visto il controllo precedente, quindi
    #non mi verrà restituito un errore una volta che lo trasformo in intero
    scelta_finale = int(scelta)

    
    #inizializzo la variabile "lista parole" ad una lista vuota che riempirò sotto
    #e la stringa alfabeto per semplicità nel controllo
    lista_parole = []
    #le lettere sono in minuscolo e questo giustifica la scelta del metodo lower()
    #successivamente
    alfabeto = 'abcdefghijklmnopqrstuvwxyzàèéòù'

    lunghezza = len(lista_parole)

    while lunghezza < scelta_finale:
        
        #faccio scegliere la parola all' utente in modo interattivo e poi trasformo tutto in minuscolo
        #cosi da evitare errori successivamente
        parola = input(f'\nDigitare la parola numero {lunghezza+1} da inserire nella lista: ').lower()
        
        if parola == '':

            print('\nPer favore, scrivere qualche parola sulla tastiera')
        
            return False

        
        #creo un flag per il controllo della parola. Se è = 1, allora la parola è
        #accettata. altrimenti, la parola non sarà accettata
        #parto da 1, assumendo che la parola sia "buona" e poi eseguo il controllo
        parola_ok = 1

        for carattere in parola:

            if carattere not in alfabeto:

                print('\nSpiacente, la parola inserita non è valida in quanto conteneva un carattere non accettato. Riprovare. ')

                parola_ok = 0

        if parola in lista_parole:

            print(f'\nSpiacente! La parola {parola} è già stata inserita. Riprovare. ')

            parola_ok = 0

        if len(parola) < 2:

            if parola in numeri:

                return False

            else:

                print(f'\nSicuro che volessi scrivere {parola}? Sembrerebbe essere troppo corta o non accettabile.')

            parola_ok = 0

        if parola_ok == 1:

            lista_parole.append(parola)
            print(f"\nLa parola '{parola}' è stata inserita con successo! ")

            lunghezza = lunghezza + 1

        else:

            print("\nSi provi ad inserire la parola correttamente. ")

    
    #trasformo la lista in una stringa cosi da visualizzare meglio le parole scelte dall'utente(diverso dal giocatore)
    stringa_parole =','.join(lista_parole)
    
    print(f'\nLa lista finale delle parole scelte è {stringa_parole}.')

    #scrivo un file json contente le parole scelte interattivamente dall'utente, chiamato 'parole.json'

    
    with open ('parole.json', 'w') as scrittura_file:
        json.dump(lista_parole, scrittura_file)

    print(f"\nFile 'parole.json' creato correttamente, con al suo interno {lunghezza} parole!  ")


    return True



def preparazione_gioco():
    '''Controlla l'esistenza del file .json e imposta la generazione casuale di parole'''

    #richiamando quanto scritto al momento degli import dei moduli, ho cercato su internet come poter eseguire questa funzione
    #utilizzo il metodo 'os.path.isfile(). Altrimenti pensavo di non fare direttamente questo controllo visto che comunque il 
    #file è effettivamente esistente, in quanto creato dalla funzione precedente, una volta considerati tutti i controlli 
    #da fare e richiesti

    #assegno la variabile 'documento' al nome in questione
    documento = 'parole.json'

    #qui controllo se effettivamente il file esiste tramite il metodo preannunciato sopra
    if os.path.isfile(documento):

        #apro il documento in modalità di lettura, visto che devo solamente estrarne il contenuto 
        #e generare la parola da indovinare in modo casuale. non ritengo necessario usare as per scrivere il nome
        #dell' alias
        with open(documento, 'r') as json_file:
            #leggo il file json con il metodo load(), estraendo la lista di parole
            lista = json.load(json_file)


        #se la lista ha almeno una parola, ne estraggo una nel modo casuale indicato sotto
        if len(lista) >= 1:

            #creo una istanta Random e mescolo la lista
            random_generator = random.Random()
            random_generator.shuffle(lista)
            
            #per convenzione, estraggo la parola della lista mescolata corrispondente all' indice 0
            #della lista, cioè quella che si trova in prima posizione!
            parola_scelta = lista[0]

            return parola_scelta

        #messaggio che stampo qualora la lista non presenti alcun elemento 
        else:

            print('\nErrore! La lista è vuota. Per favore aggiungere delle parole per poterne selezionare una casualmente')

            return
    
    else:

        print(f'\nSpiacente! Il file {documento} non esiste. Si prega di crearlo prima di procedere con le azioni desiderate. ')

        return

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

    soluzione = preparazione_gioco()

    #ho aggiunto questo controllo perchè se non digitavo nulla, l'interprete restituiva un errore a riga 271 quando chiamavo la 
    #lunghezza. Ecco quindi che dovrei uscire dalla funzione subito
    if soluzione is None:
        return
    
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

        #come già fatto all' inizio, trasformo in minuscolo in automatico per evitare di fare il controllo sul 
        #carattere maiuscolo/minuscolo
        mossa = input('\nInserire una lettera: ').lower()

        #da qui in poi inizia la serie di controlli if/else su ciò che digita il giocatore

        if mossa == '':
            
            print('\nErrore! Non è stata digitata alcuna lettera!')
            #in questo caso utilizzo continue cosi da non proseguire con i successivi controlli,
            #ma far ripartire il codice da zero, quindi ad esempio senza togliere vite ingiustamente
            continue

        #controllo sul numero di lettere inserite dall'utente
        if len(mossa) > 1:

            #ammetto che la lunghezza accettata sia maggiore di uno solamente qualora si volesse indovinare la soluzione
            if mossa == soluzione:

                lista_progressi = list(soluzione)
                print(f'\nFantastico! Hai indovinato la parola intera! La soluzione è proprio {mossa}')
                break
            
            else:
                print(f'\nSpiacente! La parola "{mossa}" non è la scelta corretta.')
                tentativi = tentativi - 1
                continue

        #mossa è una lettera in questo caso, quindi basta vedere se è tra i caratteri accettati (cioè in 'alfabeto')
        if mossa not in alfabeto:

            print(f'Spiacente! "{mossa}" non è tra i caratteri accettati. Riprovare')

            continue
        
        #controlliamo se la lettera inserita è gia stata inserita
        if mossa in lettere_errate or mossa in lettere_indovinate:

            print(f'\nSpiacente! "{mossa}" è già stata inserita in un turno precedente')

            continue

        #condizioni di aggiornamento della parola/vittoria della partita/sconfitta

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


    #rappresento alla fine la situazione vite, distinguendo tra le due situazioni
    if '_' not in lista_progressi:
        print(f'\nVittoria! La parola era proprio "{soluzione}"!')

    else:
        parte_tentativi_grafica(0)
        print(f'\nSconfitta! La parola da indovinare era "{soluzione}"!')



def main():
    #chiamo la prima funzione e salvo il risultato in una variabile
    successo_creazione = scelta_parole_json()

    #se la creazione è andata a buon fine, faccio partire il gioco
    if successo_creazione is True:
        organizzazione_gioco()
    else:
        print("\nIl gioco non può partire perché la configurazione è fallita.")

main()









            

        


