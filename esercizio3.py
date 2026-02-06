import sys
import argparse

rubrica = {
  'Paolino Paperino': {'giorno': 9,
                      'mese': 'giugno',
                      'anno': 1934,
                      'età': 89,
                      'sesso': 'M',
                      'mail': 'paolino.paperin0@disney.org'},
'Ron Weasley': {'giorno': 1, 
                'mese': 'marzo', 
                'anno': 1980, 
                'età': 43, 
                'sesso': 'M', 
                'mail': 'ron_weasley80@hogwards.uk'},
'Ramona Flowers': {'giorno': 19, 'mese': 'ottobre', 'anno': 2004, 'età': 19, 'sesso': 'F', 'mail': 'ramona.fls@gmail.com'},
'Madoka Ayukawa': {'giorno': 25, 'mese': 'maggio', 'anno': 1969, 'età': 54, 'sesso': 'F', 'mail': 'madoka_sax@asahi_net.jp'}
}



def f_punto_1():
    '''Risolve il punto 1, visualizzando a schermo delle stringhe formattate con chiavi 
       e valori relativi ad ogni contatto
    '''
    
    print('Ecco il contenuto del dizionario, richiesto nel punto 1: \n')
    
    for nome in rubrica:
        #accedo ai sotto dizionari vedendoli come valori delle chiavi di rubrica, ossia i nomi in rubrica
        
        info = rubrica [nome]
        
        print(f'{nome}')
        
        for chiave in info: 
            
            #come prima, ma considero ora i sottodizionari
            valore = info[chiave]
            
            print(f'{chiave} : {valore}')


def f_punto_2_1():
    '''Funzione ausiliaria per la risoluzione del punto 2. Mi permette di stampare a schermo
        la lista delle età in ordine crescente, tramite un ordinamento scritto "manualmente"
    '''
    
    lista_nomi_eta = []

    #ciclo su tutti i nomi presenti in rubrica, cioè su tutte le chiavi del dizionario
    for nome in rubrica:
        
        #accedo all' età vista come valore della chiave 'età' nei sotto dizionari
        eta = rubrica[nome]['età']
        
        #riempio la lista composta dalle coppie "nome-età" che mi servirà successivamente
        lista_nomi_eta.append([nome, eta])
    
    #ciclo per l'ordinamento manuale della lista
    lungh_lista = len(lista_nomi_eta)
    
    for i in range(lungh_lista):
        
        #uso il doppio indice per accedere alle età, che sono sempre in posizione 1 nella liste di coppie
        #il range è ridotto per fare in modo di non avere un uscita dallo stesso, visto che so che 
        #l'elemento più a "sinistra" nella lista sarà sempre sistemato, quindi posso ridurre il range
        for j in range(lungh_lista - i - 1):
            
            #condione di inversione degli elementi presenti nella lista
            if lista_nomi_eta[j][1] > lista_nomi_eta[j+1][1]:
                
                #come già fatto, devo per forza considerare una variabile temporanea cosi da non sovrascrivere il numero maggiore(in questo caso)
                numero_temp = lista_nomi_eta[j]
                
                #scambio i due elementi, ricordandomi di usare la variabile temporanea
                lista_nomi_eta[j] = lista_nomi_eta[j+1]
                lista_nomi_eta[j+1] = numero_temp

    #stampo ora i nomi corrispndenti alle età ordinate e la lista ordinata
    lista_eta_ord = []
    
    print('La lista dei nomi nella rubrica, ordinati in ordine crescente di età è:')
    
    #visto che le età sono sempre in posizione(indice) 1 nella coppia, accedo a questi elementi nella lista e poi
    #costruisco la lista delle età ordinate in ordine crescente con il ciclo for
    for coppia in lista_nomi_eta:
        lista_eta_ord.append(coppia[1])
        print(coppia[0])
    
    print(f'La lista delle rispettive età è la seguente: {lista_eta_ord}')




def f_punto_2_2():
    '''Seconda funzione ausiliaria per la risoluzione del punto 2. Ritorna la lista delle età costruita 
        grazie alla funzione f_punto_2_1. E' sostanzialmente una f_punto_2_1 modificata.
    '''
    
    lista_nomi_eta = []

    for nome in rubrica:
        
        #accedo all' età vista come valore della chiave 'età' nei sotto dizionari
        eta = rubrica[nome]['età']
        
        #riempio la lista composta dalle coppie "nome-età" che mi servirà successivamente
        lista_nomi_eta.append([nome, eta])
    
    #ciclo per l'ordinamento manuale della lista
    lungh_lista = len(lista_nomi_eta)
    
    for i in range(lungh_lista):
        
        #uso il doppio indice per accedere alle età, che sono sempre in posizione 1 nelle liste di coppie
        for j in range(lungh_lista - i - 1):
            
            #condizione di controllo su quale elemento della coppia nella lista sia maggiore
            if lista_nomi_eta[j][1] > lista_nomi_eta[j+1][1]:
                
                #come già fatto, devo per forza considerare una variabile temporanea cosi da non sovrascrivere il numero maggiore
                numero_temp = lista_nomi_eta[j]
                
                #scambio i due elementi
                lista_nomi_eta[j] = lista_nomi_eta[j+1]
                lista_nomi_eta[j+1] = numero_temp

    #stampo ora i nomi corrispindenti alle età ordinate e la lista ordinata
    lista_eta_ord = []
    for coppia in lista_nomi_eta:
        lista_eta_ord.append(coppia[1])
    
    #aggiunta rispetto alla funzione f_punto_2_1
    return lista_eta_ord

#punto 3 per invertire l'ordine della lista precedentemente costruita

def f_punto_3():
    '''Risolve il punto 3 dell'esercizio, invertendo l'ordine della lista di cui al punto precedente
        e stampandola su schermo
    '''
    lista_eta_ord_decrescente = []
    
    #ricavo di nuovo la lunghezza della lista delle età
    lista_eta = []
    
    for nome in rubrica:
        
        eta = rubrica[nome]['età']
        lista_eta.append(eta)
    
    lungh_lista = len(lista_eta)

    #ricacolol a mano la lista delle età ordinate visto che non posso prenderla dalla funzione sopra
    lista_punto_sopra = f_punto_2_2()

    #algoritmo di riordinamento della lista_eta_ord
    for i in range(lungh_lista):   
        
        #man mano che cambia l'indice, inserisco il valore corrispondente in posizione 0
        lista_eta_ord_decrescente.insert(0, lista_punto_sopra[i])

    print(f'La lista delle età, questa volta in ordine decrescente di età è: {lista_eta_ord_decrescente}')

#punto 4 per la scrittura del messaggio personalizzato

def f_punto_4():
    '''A partire dalla rubrica, stampa un messaggio personalizzato in base al sesso per ogni contatto'''
    
    suffisso = ''
    nascita = ''

    for nome in rubrica:
        
        #assegno a dati il dizionario con tutti i dati del "nome"
        dati = rubrica[nome]
        
        #distinguo sulla base del sesso
        if dati['sesso'] == 'M':
            
            suffisso = 'Caro'
            nascita = 'nato'
        
        else:
            
            suffisso = 'Cara'
            nascita = 'nata'
        
        #stampo il messaggio per ogni persona presente nella rubrica
        messaggio = f'''
        {suffisso} {nome}, sei {nascita} il {dati['giorno']} di {dati['mese']} del {dati['anno']}
        e quindi a breve compirai {dati['età'] + 1} anni. Ti manderemo gli auguri a {dati['mail']}'''
        
        print(f'Ecco il messaggio da inviare a {nome}: {messaggio} \n')


#punto 5 sugli argomenti passati dalla linea di comando

def f_punto_5(chiave_ricevuta):
    '''Riceve come input la chiave ricevuta dall'utente e visualizza il contenuto relativo
    alla rubrica valori per questa chiave
    ''' 
    #mi sono accorto che non ha senso ma me ne sono accorto tardi
    chiave_scelta = chiave_ricevuta 

    for nome in rubrica:
        
        if chiave_scelta in rubrica[nome]:
            
            dato_richiesto = rubrica[nome][chiave_scelta]
            print(f'Il contenuto della rubrica corrispondente alla chiave "{chiave_scelta}" per {nome} è : {dato_richiesto}')
        
        else:
            print(f'Spiacente! La chiave richiesta "{chiave_scelta}" non è stata trovata per {nome}. Riprovare')


#punto 6 sulla visualizzazione della stringa per uno specifico nome
def f_punto_6(nome_ricevuto):
    '''Prende in input il nome ricevuto dall'utente e visualizza il messaggio del punto 4 
    solamente per l'utente selezionato
    '''

    if nome_ricevuto in rubrica:
        dati = rubrica[nome_ricevuto]
        #distinguo sulla base del sesso
        if dati['sesso'] == 'M':
            suffisso = 'Caro'
            nascita = 'nato'
        else:
            suffisso = 'Cara'
            nascita = 'nata'
        #stampo il messaggio per ogni persona presente nella rubrica
        messaggio = f'''
        {suffisso} {nome_ricevuto}, sei {nascita} il {dati['giorno']} di {dati['mese']} del {dati['anno']}
        e quindi a breve compirai {dati['età'] + 1} anni. Ti manderemo gli auguri a {dati['mail']}'''
        print(messaggio)

    else: 
        print('Spiacente! Il nome richiesto non è in rubrica. Riprovare, controllando le maiuscole. ')

    
def main():
    '''Funzione che gestisce la scelta degli input da linea di comando e quale punto svolgere'''

    #calcolo il numero degli argomenti passati dall' utente dal terminale
    numero_argomenti = len(sys.argv)

    if numero_argomenti < 2:

        print("Errore! Si prega di specificare il numero dell' esercizio che si vuole svolgere (6 o 7), dopo il nome dell' esercizio ")

        return

    #estraggo il numero selezionato per decidere quale esercizio svolgere
    scelta = sys.argv[1]
    
    #creo un oggetto ArgumentParser e lo assegno alla variable "parser". #lo faccio fuori da tutti i blocchi 
    #if perchè varrà per entrambi
    parser =  argparse.ArgumentParser()

    if scelta == '6':
        
        #aggiungo il comando sul nome
        parser.add_argument('-n','--nome',help='stampa il messaggio per il nome passato come argomento')
    
        #seleziono solamente i valori corrispondenti agli indici successivi all' 1, cosi da escludere
        #il numero dell' esercizio scelto
        argomenti_rimanenti = sys.argv[2:numero_argomenti]
        
        #faccio il parsing degli argomenti, leggo cioè gli argomenti del terminale
        args = parser.parse_args(argomenti_rimanenti)
        
        nome = args.nome

        #controllo se scriviamo un nome oppure no. Avevo provato a scrivere if nome != '', ma non
        #mi entrava dentro il ciclo e non printava alcun errore, crushando direttamente
        if nome is not None:
            
            f_punto_6(nome)

        else:
            print('Errore! Devi specificare un nome, scrivendo -n. ')


    #punto 7 per eseguire tutti i punti precedenti (dall' 1 al 5)


    elif scelta == '7':

        #aggiungo tutti i possibili comandi che l'utente può passare in input da linea di comando
        parser.add_argument('-p1','--lista_completa', action = 'store_true', help = 'Esegue il punto 1')
        parser.add_argument('-p2','--lista_ordinata_2', action = 'store_true', help = 'Esegue il punto 2')
        parser.add_argument('-p3','--lista_ordinata_3', action = 'store_true', help = 'Esegue il punto 3' )
        parser.add_argument('-p4','--nomi', action = 'store_true', help = 'Esegue il punto 4')
        parser.add_argument('-c','--chiave', help = 'Esegue il punto 5')

        if numero_argomenti == 2:

            print("Errore! Si prega di digitare uno dei comandi dopo il nome dell'esercizio. ")

            #faccio uscire subito la funzione se entro dentro questo blocco if
            return
        
        
        argomenti_rimanenti = sys.argv[2:numero_argomenti]
        
        args = parser.parse_args(argomenti_rimanenti)

        #aggiungo questo controllo per evitare che non venga scritto nulla
        #metto 2 e non 1 perchè il primo argomento è sempre il nome del programma,
        #come esplicitato nella parte teorica e poi c'è il numero dell' esercizio

        #asssegno a delle variabili
        esecuzione_p1 = args.lista_completa
        esecuzione_p2 = args.lista_ordinata_2
        esecuzione_p3 = args.lista_ordinata_3
        esecuzione_p4 = args.nomi
        chiave_p5 = args.chiave

        #serie di if per controllare cosa viene passato dall' utente come input da linea di comando
        if esecuzione_p1:
            f_punto_1()
        if esecuzione_p2:
                f_punto_2_1()
        if esecuzione_p3:
            f_punto_3()
        if esecuzione_p4:
            f_punto_4()
        if chiave_p5:
            f_punto_5(chiave_p5)


    else: 
        
        print('Errore! Digitare, in numeri, 6 oppure 7. ')
        

main()







