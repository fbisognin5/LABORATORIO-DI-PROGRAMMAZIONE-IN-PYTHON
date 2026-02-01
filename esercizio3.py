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
    print('Ecco il contenuto del dizionario, richiesto nel punto 1: \n')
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
    
    lista_nomi_eta = []

    for nome in rubrica:
        #accedo all' età vista come valore della chiave 'età' nei sotto dizionari
        eta = rubrica[nome]['età']
        #riempio la lista composta dalle coppie "nome-età" che mi servirà successivamente
        lista_nomi_eta.append([nome, eta])
    #ciclo per l'ordinamento manuale della lista
    lungh_lista = len(lista_nomi_eta)
    for i in range(lungh_lista):
        for j in range(lungh_lista - i - 1):
            #uso il doppio indice per accedere alle età, che sono sempre in posizione 1 nelle liste di coppie
            if lista_nomi_eta[j][1] > lista_nomi_eta[j+1][1]:
                #come già fatto, devo per forza considerare una variabile temporanea cosi da non sovrascrivere il numero maggiore
                numero_temp = lista_nomi_eta[j]
                lista_nomi_eta[j] = lista_nomi_eta[j+1]
                lista_nomi_eta[j+1] = numero_temp

    #stampo ora i nomi corrispindenti alle età ordinate e la lista ordinata
    lista_eta_ord = []
    print('La lista dei nomi nella rubrica, ordinati in ordine crescente di età è:')
    for coppia in lista_nomi_eta:
        lista_eta_ord.append(coppia[1])
        print(coppia[0])
    
    print(f'La lista delle rispettive età è la seguente: {lista_eta_ord}')



#funzione modificata per fare si che ritorni la lista da usare poi nel punto 3
def f_punto_2_2():
    
    lista_nomi_eta = []

    for nome in rubrica:
        #accedo all' età vista come valore della chiave 'età' nei sotto dizionari
        eta = rubrica[nome]['età']
        #riempio la lista composta dalle coppie "nome-età" che mi servirà successivamente
        lista_nomi_eta.append([nome, eta])
    #ciclo per l'ordinamento manuale della lista
    lungh_lista = len(lista_nomi_eta)
    for i in range(lungh_lista):
        for j in range(lungh_lista - i - 1):
            #uso il doppio indice per accedere alle età, che sono sempre in posizione 1 nelle liste di coppie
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

    print(f'La lista delle età, questa volta in ordine decrescente di età è: {lista_eta_ord_mod}')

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
        print(f'Ecco il messaggio da inviare a {nome}: {messaggio} \n')


#punto 5 sugli argomenti passati dalla linea di comando

def f_punto_5(chiave_ricevuta): 
    chiave_scelta = chiave_ricevuta 

    for nome in rubrica:
        if chiave_scelta in rubrica[nome]:
            dato_richiesto = rubrica[nome][chiave_scelta]
            print(f'Il contenuto della rubrica corrispondente alla chiave "{chiave_scelta}" per {nome} è : {dato_richiesto}')
        else:
            print(f'Spiacente! La chiave richiesta "{chiave_scelta}" non è stata trovata per {nome}. Riprovare')


#punto 6 sulla visualizzazione della stringa per uno specifico nome
def f_punto_6(nome_ricevuto):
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

    

#main

#punto 6 nel main
#creo un oggetto ArgumentParser e lo assegno alla variable "parser"
#parser =  argparse.ArgumentParser()
#parser.add_argument('-n','--nome',help='stampa il messaggio per il nome passato come argomento')
#faccio il parsing degli argomenti, leggo cioè gli argomenti del terminale
#args = parser.parse_args()
#nome = args.nome

#controllo su come scriviamo il nome
#if nome in rubrica:
#    f_punto_6(nome)
#else:
#    print('Attenzione! Il nome richiesto non è in rubrica. Riprovare, controllando eventualmente le maiuscole')


#punto 7 per eseguire tutti i punti precedenti (dall' 1 al 5)

#creo un oggetto ArgumentParser e lo assegno alla variable "parser"
parser =  argparse.ArgumentParser()
#aggiungo tutti i possibili comandi che l'utente può passare in input da linea di comando
parser.add_argument('-p1','--lista_completa', action = 'store_true', help = 'Esegue il punto 1')
parser.add_argument('-p2','--lista_ordinata_2', action = 'store_true', help = 'Esegue il punto 2')
parser.add_argument('-p3','--lista_ordinata_3', action = 'store_true', help = 'Esegue il punto 3' )
parser.add_argument('-p4','--nomi', action = 'store_true', help = 'Esegue il punto 4')
parser.add_argument('-c','--chiave', help = 'Esegue il punto 5')

args = parser.parse_args()

#aggiungo questo controllo per evitare che non venga scritto nulla
if len(sys.argv) == 1:
    print("Digitare qualcosa dopo il nome del programma, altrimenti non succederà nulla!")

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









