from esercizio6_1 import Rubrica

def main():
    '''Permette all'utente di scegliere interattivamente quale operazione eseguire sulla sua rubrica'''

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
    
    #inizializzo la mia istanza
    la_mia_rubrica = Rubrica()

    #successivamente imposterò un ciclo while, quindi per fare il primo confronto inizio con una stringa vuota
    scelta = ''

    while scelta != 'EXIT':

        #stampo a schermo tutte le possibilità a disposizione dell'utente
        print('\nMenù interattivo delle possibili azioni')
        print('1. Per aprire la rubrica leggendola da un file contenente i dati, digitare APRI')
        print('2. Per aggiungere un contatto alla rubrica, digitare AGGIUNGI')
        print('3. Per rimuovere un contatto a scelta dalla rubrica, digitare RIMUOVI')
        print('4. Per salvare la rubrica su un file .json o .txt, digitare SALVA')
        print('5. Per visualizzare tutte le informazioni su un contatto a scelta, digitare STAMPA \n')

        #faccio scegliere all' utente l'azione che desidera compiere sulla rubrica
        #l' "a capo" all' inizio è una semplice questione estetica
        #utilizzo il metodo upper successivamente per fare in modo che il comando scritto in minuscolo, se privo
        #di caratteri speciali, venga comunque riconosciuto ed eseguito.
        scelta = input('\nCosa vuoi che faccia? ').upper()
        
        

        #inizio una serie di if-elif per confrontare manualmente l' operazione da fare con quella
        #scelta dall'utente a schermo

        #condizione sulla scelta "apertura della rubrica"
        if scelta == 'APRI':
            
            #faccio inserire il nome del file da caricare come rubrica
            file_da_inserire = input('Inserisci il nome del file da caricare: ')

            #come già fatto, splitto la stringa inserita tramite il punto e seleziono l'ultima
            #stringa contenuta nella lista ottenuta grazie al metodo split. Distinguo i due casi
            #possibili (json e txt)
            if file_da_inserire.split('.')[-1] == 'json':

                #utilizzo il class method 'inizializza_con_json()' 
                la_mia_rubrica = Rubrica.inizializza_con_json(file_da_inserire)
            
            elif file_da_inserire.split('.')[-1] == 'txt':
                
                #utilizzo il class method 'inizializza_con_testo()
                la_mia_rubrica = Rubrica.inizializza_con_testo(file_da_inserire)

                print('\nOperazione di apertura terminata!')


        elif scelta == 'AGGIUNGI':

            #raccolgo i dati per l'inserimento del contatto in rubrica

            nome = input('Nome e (opzionale) Cognome: ')
            giorno = input('Giorno: ')
            mese = input('Mese: ')
            anno = input('Anno: ')
            eta = input('Età: ')
            sesso = input('Sesso: ')
            mail = input('Mail: ')

            nuovi_dati = {
                'giorno' : giorno, 'mese' : mese, 'anno' : anno, 
                'eta' : eta, 'sesso' : sesso, 'mail' : mail
            }

            la_mia_rubrica.aggiungi(nome, nuovi_dati)
        
        
        elif scelta == 'RIMUOVI':

            #faccio scegliere il nome da rimuovere dalla rubrica
            nome_rim = input('Contatto da rimuovere: ')

            la_mia_rubrica.rimuovi(nome_rim)

        
        elif scelta == 'SALVA':

            #faccio scegliere all'utente il nome con cui salvare il file
            nome_file = input('Nome del salvataggio del file: ')

            la_mia_rubrica.salva_su(nome_file)

            print('\nIl salvataggio è stato effettuato con successo!')

        
        elif scelta == 'STAMPA':

            #faccio scegliere all'utente il nome del contatto voluto
            nome_stampa = input('Nome del contatto di cui si vuole stampare i dati: ')

            la_mia_rubrica.stampa_informazioni(nome_stampa)



        else: 
            
            #condizione per la gestione di errori di battitura o comandi non corretti
            #diversi da quelli accettati
            if scelta != 'EXIT':
                print('Comando non riconosciuto. Riprovare o scrivere EXIT')

    print('Operazione terminata con successo!')


main()