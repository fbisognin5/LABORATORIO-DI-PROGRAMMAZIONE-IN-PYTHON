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


# punto 1 per la stampa di stringhe formattate
def f_punto_1():
    '''Risolve il punto 1, visualizzando a schermo delle stringhe formattate con chiavi 
       e valori relativi ad ogni contatto
    '''
    
    print('Il risultato del punto 1 è:')
    for nome in rubrica:
        
        #accedo ai sotto dizionari vedendoli come valori delle chiavi di rubrica, ossia i nomi in rubrica
        info = rubrica [nome]
        print(f'{nome}')
        
        for chiave in info: 
            
            #come prima, ma considero ora i sottodizionari
            valore = info[chiave]
            print(f'{chiave} : {valore}')


#punto 2 per la costruzione della lista delle età ordinata in ordine crescente

#creo la lista delle coppie "nomi-età"
def f_punto_2_1():
    '''Funzione ausiliaria per la risoluzione del punto 2. Mi permette di stampare a schermo
        la lista delle età in ordine crescente, tramite un ordinamento scritto "manualmente"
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
            
            if lista_nomi_eta[j][1] > lista_nomi_eta[j+1][1]:
                #come già fatto, devo per forza considerare una variabile temporanea cosi da non sovrascrivere il numero maggiore
                numero_temp = lista_nomi_eta[j]
                lista_nomi_eta[j] = lista_nomi_eta[j+1]
                lista_nomi_eta[j+1] = numero_temp

    #stampo ora i nomi corrispindenti alle età ordinate e la lista ordinata
    lista_eta_ord = []
    
    for coppia in lista_nomi_eta:
        
        lista_eta_ord.append(coppia[1])
        print(coppia[0])
    
    print(lista_eta_ord)



#funzione modificata per fare si che ritorni la lista da usare poi nel punto 3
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
            
    
            if lista_nomi_eta[j][1] > lista_nomi_eta[j+1][1]:
                
                #come già fatto, devo per forza considerare una variabile temporanea cosi da non sovrascrivere il numero maggiore
                numero_temp = lista_nomi_eta[j]
                lista_nomi_eta[j] = lista_nomi_eta[j+1]
                lista_nomi_eta[j+1] = numero_temp

    #stampo ora i nomi corrispindenti alle età ordinate e la lista ordinata
    lista_eta_ord = []
    
    for coppia in lista_nomi_eta:
        
        lista_eta_ord.append(coppia[1])
    return lista_eta_ord

#punto 3 per invertire l'ordine della lista precedentemente costruita

def f_punto_3():
    '''Risolve il punto 3 dell'esercizio, invertendo l'ordine della lista di cui al punto precedente
        e stampandola su schermo
    '''
    #creo questa lista vuota perchè non posso riutilizzare list_eta_ord
    lista_eta_ord_mod = []
    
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
        lista_eta_ord_mod.insert(0, lista_punto_sopra[i])

    print(lista_eta_ord_mod)

#punto 4 per la scrittura del messaggio personalizzato

def f_punto_4():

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
        
        print(messaggio)


#punto 5 sugli argomenti passati dalla linea di comando

def f_punto_5(chiave_ricevuta): 
    '''Riceve come input la chiave ricevuta dall'utente e visualizza il contenuto relativo
    alla rubrica valori per questa chiave
    ''' 
    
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



#funzione per il punto 1
def genera_file():
    '''Gestisce la creazione e il salvataggio un file in formato .txt'''
    
    #scrivo un file "rubrica.txt" e lo salvo come "file_testo" 
    with open('rubrica.txt', 'w') as file_testo:
        
        #ciclo for sui nomi salvati in rubrica
        for persona in rubrica:
            
            #creo qui la lista valori vuota che verrà riempita una volta trasformati i valori stessi in stringa. 
            #se la creassi fuori dal ciclo for, dovrei ricordarmi di svuotarla al termine di questo primo ciclo for
            lista_valori = []
            
            #accedo ai valori associati alla persona in rubrica, cioè ai valori associati alle chiavi nei "sotto-dizionari"
            valori = rubrica[persona].values()
            #ciclo su tali valori e riempio la lista creata precedentemente
            
            for val in valori:
                
                #valori è una dict_values, quindi per sicurezza trasformo tutti i suoi elementi in stringhe 
                #cosi da non avere problemi nel codice
                lista_valori.append(str(val))
            
            # creo manualmente le stringhe che vedrò nel file di testo, ricordandomi di andare a capo
            stringa_valori = persona + ', ' + ', '.join(lista_valori) + '\n'
            
            #scrivo il contenuto del file appena definito
            contenuto = file_testo.write(stringa_valori)



import json

def file_json():
    '''Gestisce la creazione e la scrittura di un file json'''
    
    with open('rubrica.json','w') as json_file:
        
        # creo il file json, con una struttura analoga a quella del dizionario presente nel programma
        json.dump(rubrica, json_file)
        
        #da ricerche su internet, avevo visto che si poteva utilizzare eventualmente la keyword argument "indent" come terzo argomento per dump()
        #le righe di codice sono eventualmente riportate sotto
        #json.dump(rubrica, json_file, indent=4)
    


def lettura_json():
    '''Gestisce la lettura di un file json'''
    
    with open ('rubrica_file.json','r') as read_file:
        rubrica = json.load(read_file)

    print(f'Il contenuto della rubrica è il seguente: {rubrica}')      
        

#funzione main_4 con i 3 punti da svolgere per l'esercizio 4
def main_4():
    '''Gestisce la scelta dell'azione che l'utente vuole effettuare sulla rubrica (o sui file caricati)'''

    print('  GESTIONE DEL FILE RUBRICA  ')
    print("\nE' possibile effettuare le seguenti operazioni sulla rubrica: ")
    print("\n1. Genera un file chiamato 'rubrica.txt' a partire da essa")
    print("2. Crea un file 'rubrica.json' a partire da essa")
    print('3. Salva in formato JSON visualizzandone il contenuto')

    scelta = input("\nInserire il numero relativo all' operazione desiderata: ")

    if scelta == '1':

        genera_file()

        print("\nFile 'rubrica.txt' creato correttamente!")

    elif scelta == '2':

        file_json()

        print('\nRubrica esportata correttamente in un file .json!')

    elif scelta == '3':

        lettura_json()

    else:

        print('\nScelta non valida! Riprova.')


    
main_4()
