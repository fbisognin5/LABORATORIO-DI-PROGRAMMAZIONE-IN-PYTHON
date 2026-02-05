

#main

testo = '''
Day after day, day after day,
We stuck, nor breath nor motion;
As idle as a painted ship
Upon a painted ocean.

Water, water, every where,
And all the boards did shrink;
Water, water, every where,
Nor any drop to drink.

The very deep did rot: O Christ!
That ever this should be!
Yea, slimy things did crawl with legs
Upon the slimy sea.

About, about, in reel and rout
The death-fires danced at night;
The water, like a witch's oils,
Burnt green, and blue and white.
'''

#punto 1 per il conteggio delle righe

lista_righe = testo.splitlines()

numero_righe = 0

righe_vuote = 0

for riga in lista_righe:
    
    #controllo se ho una riga che non presenta caratteri per poi scartarla
    if riga == '':            
        righe_vuote = righe_vuote + 1

numero_righe =  len(lista_righe) - righe_vuote

print(f'RISULTATO PUNTO 1: il numero di righe effettive nel testo è {numero_righe}')


#punto 2 per il conteggio delle parole

conteggio_parole = 0

# creo una lista vuota da riempire con le parole ottenute dopo i cicli for
lista_parole = []

for riga in lista_righe: 
    
    #costruisco con il metodo split() una lista composta da tutte le parole di ciascuna riga della poesia 
    #e itero sulle righe per considerarle tutte
    parole_della_riga = riga.split()  
    
    # faccio un ciclo for sulle parole di ogni singola riga, aggiungendo al conteggio delle parole effettive solamente quelle non "vuote"
    #notiamo che qui non ha senso separare le parole dalla punteggiatura, visto che il conto rimane a tutti gli effetti lo stesso
    for parola in parole_della_riga:
        
        #controllo su eventuali parole vuote
        if parola != "":
            
            #aggiorno il counter delle parole solamente quando trovo una parola effettiva e non uno spazio vuoto
            conteggio_parole = conteggio_parole +1
            
            # con il metodo append(applicabile alle sole liste) costruisco una lista composta da tutte le parole "buone" e poi ne calcolo la lunghezza
            lista_parole.append(parola)       

#la lunghezza della lista aggiornata delle parole "buone" corrisponde all'effettiva quantità di parole nel testo
numero = len(lista_parole)
print(f"\nRISULTATO PUNTO 2: il numero di parole che compongono l'estratto è {numero}")

#punto 3 per il conteggio dei caratteri effettivi

#creo una lista vuota contenente tutti i caratteri del testo(applicando la funzione list() alla stringa 'testo')
lista_testo = list(testo)

#qui ho fatto una scelta per l'esercizio visto che non sapevo come contare effettivamente i caratteri, dividendo in 
#2 conteggi separati, da fare scegliere in modo interattivo all'utente.

#mi occupo qui del conteggio dei caratteri del testo, contanto anche i caratteri di spazio '' ed escludendo
#solamente i caratteri del tipo '\n'
lista_con_spazi = []

#controllo tutti i caratteri della mia lista_testo
for carattere in lista_testo:
    
    #aggiungo alla nuova lista solamente se è diverso da '\n'
    if carattere != '\n':
        lista_con_spazi.append(carattere)

caratteri_con_spazi = len(lista_con_spazi)
        

lista_senza_spazi = []

#conto i caratteri eliminando gli spazi vuoti e gli "a capo"
for carattere in lista_testo:
    
    #stesso controllo, ma considerando come 'da escludere' anche i caratteri di spazio
    if carattere != '\n' and carattere != ' ':
        lista_senza_spazi.append(carattere)

caratteri_senza_spazi = len(lista_senza_spazi)


#faccio scegliere all' utente in quale modo vuole contare i caratteri nella poesia
scelta = input("\nVuoi includere gli spazi nel conteggio dei caratteri? ")

#serie di controlli sulla tipologia di risposta data tramite input a schermo
if scelta == 'si':
   print(f'\nRISULTATO PUNTO 3: Il numero totale di caratteri, includendo gli spazi, è : {caratteri_con_spazi}')
elif scelta == 'no':
    print(f'\nRISULTATO PUNTO 3: Il numero totale di caratteri, non includendo gli spazi e "a capo" è {caratteri_senza_spazi}')
else: 
    print('\nSpiacenti, riprovare rispondendo correttamente si o no')


#punto 4 per la sostituzione delle parole
#Scompongo parola per parola il testo originale, modificandolo opportunamente aggiungendo uno spazio 
#tra punteggiatura e parola. Inizializzo poi la lista con le parole che devo sostituire

#faccio questa assegnazione perchè dovrò modificare effettivamente questa variabile ad ogni iterazione del successivo ciclo for
testo_nuovo = testo

#considero la lista effettiva con tutte le parole coinvolte da modificare con 'PYTHON'
#Nota dell'ultimo minuto: per applicare la logica ad un qualunque testo e per non differenziare effettivamente
#tra maiuscole e minuscole (scrivendo manualmente le parole sia con iniziale minuscola, che con iniziale maiuscola),
#potevo applicare al testo iniziale il metodo lower e poi scrivere all'interno di questa lista solamente le 3 parole in minuscolo
parole_da_cambiare = ['Day', 'day', 'Water', 'water', 'About', 'about']

#per ogni parola in parole_da_cambiare, se la trovo nel testo, la sostituisco
for parola in parole_da_cambiare:
    
    #utilizzo il metodo replace (delle stringhe) per sostiutire la parola in questione del testo con 'PYTHON'
    testo_nuovo = testo_nuovo.replace(parola, "PYTHON")


print(f'RISULTATO PUNTO 4: \n {testo_nuovo}')



#punto 5 per riscrivere tutte le parole in posizione dispari in maiuscolo 

#Scompongo il testo originale in una lista composta dalle righe del testo originale, 
#così da mantenere la struttura "a capo" del testo originale. Poi opero direttamente sulle righe
righe = testo.splitlines()

#creo una lista vuota in cui inserirò (riga per riga) tutte le righe con le parole opportunamente modificate
nuove_righe = []

#questo non è altro un flag che mi permette di contare a che parola sono arrivato nella riga
conta_parola = 0

#effettuo un controllo riga per riga
for riga in righe:
    
    #utilizzando il metodo split(), ricavo le parole che compongono la singola riga considerata dal ciclo for
    parole_della_riga = riga.split()
    
    #creo una lista vuota per la singola riga modificata, che dovrò poi popolare con le parole modificate
    riga_mod = []
   
    #eseguo un controllo sulle parole che compongono la riga originale
    for parola in parole_della_riga:
        
        #le parole a cui corrisponde un conta parola pari, saranno quelle in posizione dispari (python è 0-based)
        if conta_parola % 2 == 0:
            
            #aggiungo la parola che rispetta la condizione alla fine della lista riga_mod con il metodo append
            riga_mod.append(parola.upper())
        
        else: 
            #se l'indice è dispari, aggiungo alla fine della lista (cosi da preservare l'ordine) la rispettiva parola nel testo modificato
            riga_mod.append(parola)

        #aggiorno il contatore delle parole della riga in concomitanza con l'aggiornamento della parola. 
        #non ho il rischio di procedere all' infinito perchè le parole nella riga sono in numero finito
        conta_parola = conta_parola + 1
    
    #unisco le parole dell' ultima riga con il metodo join(), separate però da uno spazio
    nuove_righe.append(' '.join(riga_mod))

#creo la stringa vuota che corrisponderà al testo finale modificato opportunamente
# qui la sintassi è "separatore.join()", dove per "separatore" si intende il modo in cui voglio che siano separati gli elementi che voglio unire in un'unica stringa
testo_finale = "\n".join(nuove_righe)

print(f'\nRISULTATO PUNTO 5: il testo riscritto con tutte le parole in posizione dispari in maiuscolo è \n {testo_finale}')


#Punto 6 per l'inversione delle parole corrispondenti ai versi in seconda posizione delle strofe

#sfrutto qui le variabili "righe" e "nuove_righe" definite sopra alle righe 150 e 153
 
#lunghezza della lista contenente tutte le righe del testo
lenght = len(righe)

nuovi_versi = []

#introduco questa lista vuota (da popolare) per fare si che le righe vuote non "rubino" posizioni buone
#e quindi modifichino la struttura del testo 
versi_effettivi = []

#inserisco questo contatore perchè altrimenti nel secondo loop for le righe vuote non verebbero saltate
contatore_versi = 0

#imposto un ciclo for sulla lista delle righe per popolare la lista dei versi effettivi, quindi non vuoti
for verso in righe:
    
    #introduco la condizione sui versi non vuoti,che sono gli unici che vado a modificare
    if verso != '':
        
        #se trovo un verso non vuoto, lo aggiungo
        versi_effettivi.append(verso)
    
        #il secondo verso di ogni strofa sarà pari agli indici 1,5,9 eccetera e quindi faccio questo controllo
        if contatore_versi % 4 == 1:
            
            verso_specchiato = ''
            
            #con questo ciclo for inverto le parole. Posso iterare perchè gli elementi della lista sono stringhe
            for carattere in verso:
                
                #compongo manualmente il verso specchiato in quest'ordine
                verso_specchiato = carattere + verso_specchiato
            
            #aggiungo poi il verso specchiato in ultima posizione della lista dei versi modificati, cosi 
            #da preservare l'ordine del testo originale
            nuovi_versi.append(verso_specchiato)
        
        #se il contatore della riga non rispetta la condizione di cui all'if, allora lo aggiungo così com'è
        else: 
            nuovi_versi.append(verso)
            
        #finito il controllo sul contatore del verso corrente, aggiorno questa quantità prima che finisca il ciclo for
        contatore_versi = contatore_versi + 1
    
    else:
        
        #se la riga è vuota, la aggiungo così com' è nella posizione di sua competenza 
        #per ricostruire il testo originale
        nuovi_versi.append(verso)

#ricompongo il testo formato dai nuovi versi con il metodo join, assicurandomi che questi ultimi siano separati
#da un 'a capo'
testo_nuovo = '\n'.join(nuovi_versi)

print(f'\nRISULTATO PUNTO 6: il testo riscritto a specchio dove richiesto è \n {testo_nuovo}')



#punto 7 per trovare eventuali parole che compaiono in tutte e 4 le strofe 

lista_strofe = []

#la strofa è inizialmente una stringa vuota da assembleare
strofa = ''

#costrttore_strofa non è altro che la lista in cui ci saranno tutte le righe relative ad una strofa, 
#che poi verrà trasformata in una stringa chiamata strofa
costruttore_strofa = []

#inizializzo questa lista per fare in modo di "pulire" le parole dai caratteri di punteggiatura a loro appaiate
lista_punteggiatura = [',',';','.',';','?','!']

#lista vuota da popolare con i 4 insiemi (sets) composti da tutte le parole non ripetute
#di ciascuna strofa del testo
lista_sets_strofe = []

#aggiungo questa riga vuota alla fine della lista righe per fare in modo che effettivamente scatti l' ultimo "elif". 
#Altrimenti quando arrivo al termine dell' ultima strofa, cioè all' ultima riga, non trovo nessuna riga 
#vuota e quindi non posso costruire l'ultima strofa nel modo proposto dai comandi sottostanti
#Notare che anche qui utilizzo 'lista righe' definita sopra
lista_righe.append('')

#costruisco una lista che contiene tutte le strofe
for riga in lista_righe:
    
    #introduco questa condizione perchè altrimenti mi printerebbe una stringa vuota all' inizio, essendo il costruttore_strofa 
    #vuoto all'inizio
    #la logica di questa condizione è la seguente: se trovi una riga diversa da quella vuota, allora aggiungila al costruttore strofa.
    #se invece la riga che trovi non è vuota (cioè se entriamo nell' else), se il costruttore della strofa è non vuoto (cioè se non siamo
    #all' inizio), costruisco una stringa unendo i versi della strofa separati da uno spazio
    if riga != '':
        costruttore_strofa.append(riga)
    
    elif costruttore_strofa != []:
        
        #la strofa non è suddivisa con gli a capo, perchè tanto dovrò solamente confrontare le singole parole
        strofa = ' '.join(costruttore_strofa)
        
        #aggiorno la strofa uniformando le parole, così da evitare le maiuscole
        
        strofa = strofa.lower() 
       
        # "pulizia" delle strofe dalla punteggiatura, mi serve per ottenere delle strofe in cui le parole sono separate dalla punteggiatura per non dover distinguere parole come "ocean" e "ocean."
        for simbolo in lista_punteggiatura:
            
            #sostituisco il simbolo con simbolo è spazio vuoto cosi da separarlo dalla parola alla sua sx
            strofa = strofa.replace(simbolo, simbolo + '')
            
            #tolgo proprio la punteggiatura
            
            strofa = strofa.replace(simbolo, ' ')
        
        #una volta ripulite le parole dalla punteggiatura per tutte le parole della strofa corrente, aggiungiamo il tutto 
        #alla (inizialmente vuota) lista_strofe
        lista_strofe.append(strofa)
        
        #"svuoto" il costruttore_strofa altrimenti alla fine di ogni iterazione del ciclo for considererò anche 
        #le righe relative alla strofa precedente in quella nuova
        costruttore_strofa = []


#costruisco una lista contenente i 4 set di parole per ogni strofa
for strofa in lista_strofe:
    
    #creo una lista contenente tutte le parole della strofa
    parole = strofa.split()
    
    #trasformo la lista di parole in un set di parole, così vengono eliminati in automatico
    #i doppioni. Notiamo che l'ordine in questo caso non ci interessa
    lista_sets_strofe.append(set(parole))

#confronto infine i 4 sets 

#questa variabile ausiliaria mi dice quanti sono i sets della lista
length = len(lista_sets_strofe)

#tutte le parole comuni dovranno comparire intanto nella prima, prima del ciclo for
parole_comuni = lista_sets_strofe[0]

#itero sugli altri sets della lista, prendendoli dal secondo al quarto con lo slicing
for insieme in lista_sets_strofe[1:length]:
    
    #interseco gli altri 3 sets(separatamente in ogni iterazione del ciclo) con il primo
    parole_comuni = parole_comuni & insieme

#dimensione sarebbe la "grandezza" o "cardinalità" del set intersezione
dimensione = len(parole_comuni)

print(f'\nRISULTATO PUNTO 7: Le parole comuni alle quattro strofe del testo sono: {dimensione}')


#punto 8 per ordinare le parole

#parto direttamente dalla lista_sets_strofe che ho ricavato prima e creo l'unione tra i set, che poi riconvertirò in lista
#creo l'insieme unione partendo da quello vuoto, che verrà riempito dal ciclo for
unione = set()

for insieme in lista_sets_strofe:
    #utilizzo il metodo update per inserire in un set tutte le parole che compaiono nel testo, ma una volta sola
    #visto che si tratta di un set!
    unione.update(insieme)

#creo una lista contenente tutte le parole del testo, ripetute una sola volta. Questa lista dovrà poi essere ordinata 
#per lunghezza crescente delle parole
lista_un = list(unione)
print(f'\nRISULTATO PUNTO 8.1: la lista univoca di tutte le parole del testo è \n {lista_un}') 

#ordino le parole facendo un confronto sulla lunghezza delle stesse

#calcolo quanti elementi ha questa lista
lunghezza = len(lista_un)

# primo ciclo for per "pescare" tutti gli elementi della lista
for i in range(lunghezza):
    # questo secondo ciclo for mi serve per evitare di andare "out of range"
    # gli estremi sono questi perchè possiamo notare che ad ogni iterazione l'ultima parola è già nella 
    #posizione(corretta dall'it. precedente) in cui dovrebbe essere, quindi accorcio il range su cui fare i controlli
       
    for j in range(lunghezza - i - 1):
        
        #confronto sul numero di caratteri della parola j-esima con la (j+1)-esima
        if len(lista_un[j]) > len(lista_un[j+1]):
            
            #salvo la parola più lunga per evitare di sovrascriverla. se non faccio questo, perdo 
            #l'effettiva parola assegnata a lista_un[j], in quanto viene sovrascritta dall'assegnazione a lista_un[j+1]
            parola_temporanea = lista_un[j]
            lista_un[j] = lista_un[j+1]
            lista_un[j+1] = parola_temporanea

print(f'\nRISULTATO PUNTO 8.2: la lista di parole opportunamente ordinata è \n {lista_un}')



#punto 9 sulla creazione del dizionario per la visualizzazione di carattere--occorenza nel testo 
#creo un dizionario vuoto al quale dovrò aggiungere tutti i caratteri
conteggio_carattere = {}

#imposto il ciclo for sulla variabile "lista_senza_spazi" in cui ho scorporato il testo carattere per carattere
#escludendo gli spazi tra parole
for carattere in lista_senza_spazi:
    
    #condiizone qualora il carattere sia già nel dizionario
    if carattere in conteggio_carattere:
        
        #accedo alla chiave relativa al carattere del ciclo e aggiungo 1 al conteggio
        conteggio_carattere[carattere] = conteggio_carattere[carattere] + 1
   
    #se il carattere non c'è, imposto il suo conteggio a 1, non serve prima aggiungerlo e poi porre = 1
    #le cose avvengono in contemporanea
    else:
        conteggio_carattere[carattere] = 1

print(f'\nRISULTATO PUNTO 9: il dizionario richiesto è \n {conteggio_carattere}')

#punto 10 sulla creazione del dizionario per la visualizzazione delle sole lettere

caratteri_speciali = ['.',':',',',';','!','?','-',"'"]

# creo una nuova stringa in cui cambio lettere maiuscole in minuscole con il metodo lower()
testo_minuscole = testo.lower()

#splitto carattere per carattere in questo testo modificato
lista_car_min = list(testo_minuscole)

#creo una lista da popolare tramite un ciclo for, escludendo spazi, " a capo" e caratteri speciali
lista_car_min_mod = []

for carattere in lista_car_min:
    
    if carattere != '\n' and carattere != ' ' and carattere not in caratteri_speciali:
        
        lista_car_min_mod.append(carattere)


#inizializzo un dizionario vuoto, variante del precedente conteggio_caratteri
conteggio_no_speciali = {}

#imposto il ciclo for come prima, con lista_car_min "lista_caratteri_minuscoli_modificati"
for carattere in lista_car_min_mod:
    
    #istruzione qualora il carattere sia già nel dizionario, sempre escludendo gli spazi
    if carattere in conteggio_no_speciali:
        
        #accedo alla chiave relativa al carattere del ciclo e aggiungo 1, se è gia presente
        conteggio_no_speciali[carattere] = conteggio_no_speciali[carattere] + 1
    
    #se il carattere non c'è, imposto il suo conteggio a 1
    else:
        conteggio_no_speciali[carattere] = 1

print(f'\nRISULTATO PUNTO 10: il dizionario richiesto è \n {conteggio_no_speciali}')












      

    




    
        






































