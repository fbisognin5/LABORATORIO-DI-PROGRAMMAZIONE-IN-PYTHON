def stessa_diagonale(x0, y0, x1, y1):
    '''Ritorna Vero se posizioni (x0, y0) e (x1, y1) sono sulla stessa "diagonale" '''
    # distanza lungo y
    dy = abs(y1 - y0) 

    # distanza lungo x
    dx = abs(x1 - x0)   
    
    # se dx == dy , dx/dy == 1 e sono sulla stessa diagonale, boolean expression
    return dx == dy


def incrocia_colonne(posizioni, col):
    '''Ritorna Vero se la colonna 'col', che indica la posizione della regina
      (col, posizioni[col]) incrocia la diagonale di qualcuna 
      delle posizioni delle regine precedenti 
    '''
    # controllo tutte le precedenti fino a questa 'col'
    for c in range(col):     
        # la coordinata X (la riga) è indice (c) 
        # la coordinata Y,(la colonna) è valore lista nell'indice (c)
        if stessa_diagonale(c, posizioni[c], col, posizioni[col]):
            # stop se trovo problemi
            return True  
    # nessun incrocio, la posizione va bene e NON incrocia altre colonne        
    return False   




def soluzione_ok(soluzione_posizioni):
    '''Controlla tutte le posizioni della possibile soluzione
       'soluzione_posizioni' per verificare se ognuna delle posizioni 
       (colonne dela permatazione) ogni colonna incrocia la diagonale
       di qualche altra posizione
    '''

    for col in range(1, len(soluzione_posizioni)):
        # verifica se incrocia
        #if incrocia_colonne(soluzione_posizioni, col) == True:
        if incrocia_colonne(soluzione_posizioni, col):
            # stop se trova incroci, la soluzione non è valida
            return False 

    # Se non è ritornato prima, 
    # allora nessun incrocio torvato: posizioni della soluzione valide 
    return True


import random
import time

#funzione per il punto 1
def sol_punto_1():
    '''Trova la soluzione del punto 1, ossia 10 soluzioni del problema 
        delle 8 regine e il tempo medio per ottenerne una
    '''
    #inizializzo il generatore delle permutazioni
    random_generator = random.Random()
    
    #preparo la scacchiera, cioè una possibile soluzione (configurazione delle regine) da testare
    scacchiera = list(range(8))
    
    #conto le soluzioni e il tempo totale impiegato
    soluzioni = 0
    tempo_totale = 0
    
    #inizializzo una lista vuota che dovrà contenere le 10 soluzioni 
    lista_soluzioni = []
    
    #faccio partire il timer per il tempo
    start_time = time.time()
    
    print('\nSoluzione del punto 1: ')
    
    #inizio con un loop finchè non trovo 10 soluzioni
    while soluzioni < 10:
        
        #"mescoliamo" la scacchiera finchè non arrivo a contare 10 soluzioni
        random_generator.shuffle(scacchiera)
        
        #controllo se la scacchiera che ho generato casualmente è una possibile soluzione 
        if soluzione_ok(scacchiera):
            
            #calcolo il tempo che ho impiegato a trovare una soluzione 
            tempo_impiegato = time.time() - start_time
            
            #se trovo una soluzione buona, allora scrivo:
            print(f'Ho trovato la soluzione {scacchiera} in un tempo pari a {tempo_impiegato} s.')
            
            #aggiorno la lista con tutte le soluzioni che ho trovato
            #utilizzo list(scacchiera) perchè se uso append sulla scacchiera modifico direttamente la lista originale 
            lista_soluzioni.append(list(scacchiera))
            
            #aggiungo la soluzione appena trovata al conteggio totale
            soluzioni = soluzioni + 1
            
            #aggiorno il conteggio del tempo
            tempo_totale = tempo_totale + tempo_impiegato
            
            #resetto il timer per ricominciare
            start_time = time.time()
    
    #calcolo il tempo medio per trovare una soluzione al problema delle 8 regine
    tempo_medio = tempo_totale / 10
    
    print(f'\nIl tempo medio per trovare una soluzione con il metodo delle permutazioni è {tempo_medio} s.')
    
    return lista_soluzioni


def sol_punto_2_3():
    ''' Risolve i quesiti del punto 2 e 3. Trova cioè tutte le 92 soluzioni(distinte, quindi "uniche") del problema
        delle 8 regine e restituisce i tentativi per arrivare a questo risultato
    '''
    #inizializzo il generatore delle permutazioni
    random_generator = random.Random()
    
    #preparo la scacchiera, cioè una possibile soluzione (configurazione delle regine) da testare
    scacchiera = list(range(8))
    
    #conto le soluzioni e i tentativi effettuati per trovarle tutte
    soluzioni = 0
    tentativi_effettuati = 0

    #inizializzo una lista vuota contenente le soluzioni "uniche". Voglio infatti trovarle TUTTE. 
    #potrebbe essere che pescandole casualmente esca la stessa soluzione e arrivi comunque a 92
    soluzioni_uniche = []

    #sapendo che le soluzioni distinte dalle altre sono 92, non mi fermo solo se le ho trovate tutte
    while len(soluzioni_uniche) < 92:
        
        #"mescoliamo" la scacchiera finchè non arrivo a contare 10 soluzioni
        random_generator.shuffle(scacchiera)
        
        #controllo se la scacchiera che ho generato casualmente è una possibile soluzione 
        if soluzione_ok(scacchiera):
            
            #creo una lista di questa configurazione, come fatto precedentemente
            disposizione = list(scacchiera)
            
            #condizione di controllo: vedo se la soluzione trovata si trova già nella lista
            #delle soluzioni già trovate (e distinte)
            if disposizione not in soluzioni_uniche:
                #se la condizione è verificata da 'dispoisizone', la aggiungo alla lista
                soluzioni_uniche.append(disposizione)
        
        #aggiorno il counter dei tentativi effettuati prima di terminare il ciclo e non dentro al blocco
        #di istruzioni dell' if, altrimenti dovrei aggiungere un else, ma questo non conterebbe i tentativi corrispondenti 
        #alle soluzioni!   
        tentativi_effettuati = tentativi_effettuati + 1
        
    print(f'\nI tentativi effettuati per trovare tutte le 92 soluzioni del problema delle 8 regine sono stati {tentativi_effettuati}')

    #inserisco questo return qualora mi possa servire per punti futuri
    return soluzioni_uniche


def sol_punto_4():
    '''Risolve il quesito del punto 4. Se ci sono soluzioni doppie, le conta'''
    #non ero sicuro su che numero di soluzioni(uniche) applicarla, quindi ho preferito generalizzare ad un n generico, minore di 92
    
    #gestisco qui la scelta dell'intero n
    n = int(input('\nScrivere il numero di soluzioni distinte che si desidera trovare per il problema delle 8 regine: '))
    if n > 92:
        print('\nAttenzione: inserire un numero minore di 92!')
    #inizializzo il generatore delle permutazioni
    random_generator = random.Random()
    
    #preparo la scacchiera, cioè una possibile soluzione (configurazione delle regine) da testare
    scacchiera = list(range(8))
    
    #conto le soluzioni 
    soluzioni = 0
    
    #lista vuota per contare le soluzioni distinte, diversa da quella sopra perchè li veniva fissato n = 92
    lista_soluzioni_uniche = []
    
    #per il conteggio delle ripetizioni, visto che voglio trovare (se ci sono) quante ripetizioni della 
    #stessa soluzione ho, conviene definire un dizionario, dove la chiave è la soluzione ripetuta e il valore è 
    #il numero di volte in cui è ripetuta questa soluzione
    dict_soluzioni_ripetute = {}

    #sapendo che le soluzioni distinte dalle altre sono 92, non mi fermo solo se le ho trovate tutte
    while len(lista_soluzioni_uniche) < n:
        
        #"mescoliamo" la scacchiera finchè non arrivo a contare 10 soluzioni
        random_generator.shuffle(scacchiera)
        
        #controllo se la scacchiera che ho generato casualmente è una possibile soluzione 
        if soluzione_ok(scacchiera):

            #mi serve creare una tupla per poterla accettare come chiave di un dizionario (non mutabile)
            disp_tuple = tuple(scacchiera)
            
            #condizione di controllo: vedo se la soluzione trovata si trova già nella lista
            #delle soluzioni già trovate (e distinte)
            if disp_tuple not in lista_soluzioni_uniche:
                
                #se la condizione è verificata da 'disposizione', la aggiungo alla lista
                lista_soluzioni_uniche.append(disp_tuple)
            
            #se la soluzione trovata è gia presente nel dizionario, aggiungo di 1 la sua chiave
            if disp_tuple in dict_soluzioni_ripetute:
                dict_soluzioni_ripetute[disp_tuple] = dict_soluzioni_ripetute[disp_tuple] + 1
            
            #altrimenti la inserisco nel dizionario imponendo che la sia chiave sia pari a 1
            else: 
                dict_soluzioni_ripetute[disp_tuple] = 1
    
    for soluzione in dict_soluzioni_ripetute.keys():
        # numero di volte in cui è stata trovata
        volte = dict_soluzioni_ripetute[soluzione]
        #introducp questa condizione per stampare solamente le soluzioni contenute piu di una volta e 
        #le volte in cui sono comparse
        if volte > 1:
            print(f'\nLa soluzione {soluzione} è stata trovata un totale di {volte} volte.')
        else:
            print(f'\nLa soluzione {soluzione} è stata trovata una sola volta')


def sol_punto_5(N):
    '''Risolve il punto 5, generalizzando la soluzione del problema delle 8
        regine ad una scacchiera di grandezza N e fermandosi una volta trovata la
        prima soluzione buona.
    '''

    #inizializzo il generatore delle permutazioni
    random_generator = random.Random()
    
    #preparo la scacchiera (questa volta NxN), cioè una possibile soluzione (configurazione delle regine) da testare
    scacchiera = list(range(N))

    soluzioni = 0

    #controllo sull' N. Se N è compreso tra 0 e 3 è noto che il problema non ha soluzione
    if N in range(4):
        print(f'\nSpiacente! Per N = {N}, il problema non ha soluzione. Riprovare!')
    
    else:
        #itero finchè non trovo la prima soluzione del problema
        while soluzioni < 1:
        
            #"mescoliamo" la scacchiera finchè non arrivo a contare una soluzione
            random_generator.shuffle(scacchiera)
        
            #controllo se la scacchiera che ho generato casualmente è una possibile soluzione 
            if soluzione_ok(scacchiera):

                #condizione di uscita dal ciclo while
                soluzioni = soluzioni + 1
    
        print(f'\nUna soluzione del problema delle 8 regine generalizzato è: {scacchiera}')

        return scacchiera


def sol_punto_6():
    '''Trova il lato (N) più grande per cui si ottiene una soluzione in meno di 30 secondi'''
    #avevo provato a sfruttare la funzione del punto 5, ma avrei comunque dovuto modificarla 
    #introducendo il controllo sul tempo per trovare la singola soluzione --> ho direttamente riscritto
    
    #inizializzo il generatore delle permutazioni
    random_generator = random.Random()
    
    #inizializzo la variabile "tempo_totale" per contare il tempo impiegato per trovare una soluzione
    #e la variabile "soluzioni" per il conteggio della soluzione
    tempo_impiegato = 0
    soluzioni = 0

    tempo_totale = 0

    #parto con la misurazione del lato a partire da 4 in quanto so che non ho soluzioni per N < 4
    N = 4
    
    #faccio il primo ciclo while sul tempo_impiegato per trovare una soluzione
    while tempo_impiegato < 30:
        
        #creo la scacchiera in modo casuale
        scacchiera = list(range(N))
        
        #inizio a misurare il tempo impiegato a trovare una soluzione
        start_time = time.time()
        
        #alla fine del ciclo while che mi permette di calcolare la soluzione, misurandone il tempo, 
        #resetto il counter delle soluzioni, perchè. ne voglio trovare altre, ma con N sempre maggiore 
        soluzioni = 0
        while soluzioni < 1:
            
            random_generator.shuffle(scacchiera)
           
            #controllo se la scacchiera generata in modo random corrisponda ad una soluzione per il problema
            if soluzione_ok(scacchiera):
                
                #misuro il tempo impiegato per trovare questa soluzione
                tempo_attuale = time.time() - start_time
                
                #aggiorno il conteggio delle soluzooni per uscire dal secondo ciclo while, quello sulle soluzioni
                soluzioni = soluzioni + 1
            
            #senza calcolare direttamente la soluzione per l' N incriminato per uscire dal ciclo, se quel tempo supera 
            #i 30 secondi, esco grazie a questa condizione, restituiendo N - 1
            if time.time() - start_time > 30:
                
                print(f'\nIl numero massimo per cui sono riuscito a trovare una soluzione in meno di 30 secondi è {N - 1}')
                
                #esco dalla funzione se ciò accade
                return
        #misuro il tempo impiegato come il tempo "uscito" dal primo ciclo while, che viene sovrascritto ad ogni iterazione
        tempo_impiegato = tempo_attuale 
        
        #aggiorno la dimensione della scacchiera
        N = N + 1
    
    #il numero massimo corrisponde ad N-2 perchè se esco dal ciclo while per N, viene comunque eseguito l'update a N+1, che diventa
    #nuovo N e dunque devo "tornare indietro" di 2 unità per ottenere l'ultimo numero per cui si è impiegato un tempo inferiore a 30s.
    print(f'Il numero massimo per cui sono riuscito a trovare una soluzione in meno di 30 secondi è {N - 1}')



#le prossime funzioni sono le funzioni di "rotazione" della scacchiera

def ruota_anti_90(soluzione):
    '''A partire da una soluzione data 'soluzione', costruisce la sua ruotata di 90 gradi'''
    #ragionando a partire da una scacchiera "piccola" come la 5x5 ho potuto ricavare le seguenti modifiche dopo 
    #una rotazione in senso antiorario di 90 gradi: la nuova colonna è la vecchia riga e la nuova riga è 8 - 1 - "vecchia colonna" 
    #Ci sono arrivato generando una soluzione grazie a sol_punto5, trovando [4, 1, 3, 0, 2] e, una volta ruotata: [0, 2, 4, 1, 3]
    
    #assegno alla variabile l la lunghezza della soluzione, cosi da poter iterare
    l = len(soluzione)
    
    #creo una lista vuota da riempire nel ciclo for sottostante
    n_soluzione = []
    
    #la creazione di questa lista mi permette di dover semplicemente "aggiornare" il valore corrispondente a un indice di lista
    # pari a quello di riga nuovo, senza dover riordinare, coerentemente con la lista originale, se utilizzassi append direttamente
    for i in range(l):
        n_soluzione.append(0)
    
    #itero sull'indice di riga (essendoci un range che va da 0 alla lunghezza della soluzione originale)
    for riga in range(l):
        
        #recupero il valore corrispondente al vecchio indice di colonna
        v_colonna = soluzione[riga] 
        
        #come osservato sopra, calcolo la nuova riga
        n_riga = l - 1 - v_colonna

        #come osservato sopra, calcolo la nuova colonna
        n_colonna = riga
        
        #aggiorno i valori presenti nella lista della nuova soluzione con i nuovi indici di colonna
        n_soluzione[n_riga] = n_colonna
    
    return n_soluzione


#non posso riutilizzare quelle del punto 2 e 3 visto che il problema era leggermente diverso, creo quindi direttamente
#la funzione che restituisce la soluzione del punto 7

def sol_punto_7():
    '''Risolve il punto 7, calcolando 10 soluzioni uniche per il problema delle 4 regine 
        e le rispettive 3 soluzioni simmetriche e ruotate.
    '''
    #creo la lista che conterrà tutte le soluzioni "originali" uniche
    sol_uniche = [] 

    #creo un insieme (non mi interessa l'ordine) in cui inserire tutte le varianti simmetriche 
    #delle soluzioni trovate, per poi confrontare con le nuove soluzioni "originali" che troverò
    soluzioni_visionate = set()

    l = len(sol_uniche)

    #inizializzo il generatore delle permutazioni
    random_generator = random.Random()
    
    #preparo la scacchiera, cioè una possibile soluzione (configurazione delle regine) da testare
    scacchiera = list(range(8))

    #imposto un ciclo while che non esce finchè non trova 10 soluzioni "uniche"
    while l < 10:
        
        #"mescoliamo" la scacchiera finchè non arrivo a contare 10 soluzioni
        random_generator.shuffle(scacchiera)
        
        #controllo se la scacchiera che ho generato casualmente è una possibile soluzione 
        if soluzione_ok(scacchiera):
            
            #devo creare una tupla per fare in modo di poterla accettare in un set (non è mutabile)
            tupla_scacchiera = tuple(scacchiera)

            #controllo se la soluzione appena generata e controllata sia (o meno) una soluzione gia vista
            #oppure una ruotata di qualche altra soluzione
            if tupla_scacchiera not in soluzioni_visionate:

                #calcoliamo le simmetriche della soluzione con la funzione definita sopra
                sol_90 = ruota_anti_90(scacchiera)
                sol_180 = ruota_anti_90(sol_90)
                sol_270 = ruota_anti_90(sol_180)
                
                #creo una lista con queste varianti e l'originale che mi servirà immediatamente sotto
                lista_completa_simm = [scacchiera, sol_90, sol_180, sol_270]
                #aggiungo tutto ciò che ho trovato al set così da poterle confrontare con le future
                #soluzioni (e simmetrie) che troverò
                for configurazione in lista_completa_simm:
                    #aggiungo tramite il metodo add() per i sets, trasformando prima in tupla
                    #essendo 'configurazione' di default una lista e quindi modificaible
                    soluzioni_visionate.add(tuple(configurazione))

                #salvo la soluzione originale. qui uso append per fare in modo che ci sia un certo ordinamento per quando le printerò, 
                #base potrei sicuramente aggiungerle manualmente
                #uso invece list(scacchiera) per creare una copia della lista, altrimenti rischio che si aggiorni ad ogni iterazione
                sol_uniche.append(list(scacchiera))

                #aggiorno la dimensione della lusta soluzioni uniche cosi da aggiornare la l sul ciclo while
                l = len(sol_uniche)
                
                print(f'\nLe soluzioni per il gruppo relativo alle soluzione numero {l} trovata sono: ')
                print(f'\nOriginale: {scacchiera}')
                print(f'Ruotata di 90 gradi: {sol_90}')
                print(f'Ruotata di 180 gradi: {sol_180}')
                print(f'Ruotata di 270 gradi: {sol_270}')

    return sol_uniche


def main():

    print("\n    MENU INTERATTIVO PER IL PROBLEMA DELLE 8/N REGINE   ")

    print('\nPosso risolvere i seguenti quesiti: ')
    print("\n1. Trova 10 soluzioni del problema in dimensione 8, indicando il tempo medio impiegato per trovarne una. ")
    print("2. Conta quanti tentativi vengono effettuati prima di trovare tutte le (uniche) soluzioni del problema. ")
    print("3. Conta quante volte viene ripetuta ogni soluzione trovata più di una volta. ")
    print("4. Trova una soluzione per il problema in dimensione N, scelta arbitrariamente. ")
    print("5. Trova il lato maggiore possibile per cui si riesca a trovare una soluzione in meno di 30 secondi. ")
    print("6. Trova 10 soluzioni uniche per il problema delle 8 regine e le rispettive soluzioni simmetriche. ")
    
    scelta = input('\nQuale problema vuoi risolvere? ')

    if scelta == '1':

        sol_punto_1()


    elif scelta == '2':
    
        sol_punto_2_3()


    elif scelta == '3':
        
        sol_punto_4()

    
    elif scelta == '4':
    
        #faccio scegliere all'utente la dimensione della scacchiera
        N = int(input('Di che grandezza si desidera la scacchiera? '))
        sol_punto_5(N)

    elif scelta == '5':

        sol_punto_6()

    
    elif scelta == '6':

        sol_punto_7()

    else: 

        print('Spiacente! Questo quesito non è nel mio database. Riprovare con uno dei numeri indicati. ')

main()



