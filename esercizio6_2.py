from esercizio6_1 import Rubrica

def scelta_operazione():
    '''Permette all'utente di scegliere interattivamente quale operazione eseguire sulla sua rubrica'''

    #inizializzo la mia rubrica 
    la_mia_rubrica = Rubrica()

    #successivamente imposterò un ciclo while, quindi per fare il primo confronto inizio con una stringa vuota
    scelta = ''

    while scelta != 'EXIT':

        print('Menù interattivo delle possibili azioni?')
        print('1. Per aprire la rubrica leggendola da un file, digitare APRI')
        print('2. Per aggiungere un contatto alla rubrica, digitare AGGIUNGI')
        print('3. Per rimuovere un contatto a scelta dalla rubrica, digitare RIMUOVI')
        print('4. Per salvare la rubrica su un file .json o .txt, digitare SALVA')
        print('5. Per visualizzare tutte le informazioni su un contatto a scelta, digitare STAMPA')





 print('Menù interattivo delle possibili azioni?')
        print('1. Per aprire la rubrica leggendola da un file, digitare APRI')
        print('2. Per aggiungere un contatto alla rubrica, digitare AGGIUNGI')
        print('3. Per rimuovere un contatto a scelta dalla rubrica, digitare RIMUOVI')
        print('4. Per salvare la rubrica su un file .json o .txt, digitare SALVA')
        print('5. Per visualizzare tutte le informazioni su un contatto a scelta, digitare STAMPA')