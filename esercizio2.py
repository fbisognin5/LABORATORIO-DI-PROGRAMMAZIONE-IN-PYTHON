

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
    #costruisco con il metodo split() una lista composta da tutte le parole di ciascuna riga della poesia e itero sulle righe per considerarle tutte
    parole_della_riga = riga.split()  
    for parola in parole_della_riga:
        # faccio un ciclo for sulle parole di ogni singola riga, aggiungendo al conteggio delle parole effettive solamente quelle non "vuote"
        if parola != "":
            conteggio_parole = conteggio_parole +1
            # con il metodo append costruisco una lista composta da tutte le parole "buone" e poi ne calcolo la lunghezza
            lista_parole.append(parola)       

numero = len(lista_parole)
print(f"\nRISULTATO PUNTO 2: il numero di parole che compongono l'estratto è {numero}")

#punto 3 per il conteggio dei caratteri effettivi
lista_testo = list(testo)
lista_con_spazi = []
for carattere in lista_testo:
    if carattere != '\n':
        lista_con_spazi.append(carattere)

caratteri_con_spazi = len(lista_con_spazi)
        

lista_senza_spazi = []
#conto i caratteri eliminando gli spazi vuoti e gli "a capo"
for carattere in lista_testo:
    if carattere != '\n' and carattere != ' ':
        lista_senza_spazi.append(carattere)

caratteri_senza_spazi = len(lista_senza_spazi)


#faccio scegliere all' utente in quale modo vuole contare i caratteri nella poesia
scelta = input("\nVuoi includere gli spazi nel conteggio dei caratteri? ")

if scelta == 'si':
   print(f'\nRISULTATO PUNTO 3: Il numero totale di caratteri, includendo gli spazi, è : {caratteri_con_spazi}')
elif scelta == 'no':
    print(f'\nRISULTATO PUNTO 3: Il numero totale di caratteri, non includendo gli spazi e "a capo" è {caratteri_senza_spazi}')
else: 
    print('\nSpiacenti, riprovare rispondendo correttamente si o no')


#punto 4 per la sostituzione delle parole
#Uso il metodo .replace() per le stringhe  --> per non usare il metodo replace, si potrebbe scomporre parola per parola, modificando opportunamente il testo originale aggiungendo uno spazio tra punteggiatura e parola, e inserirlo in una lista, utilizzando poi però il metodo .join()
parole_da_sostituire = ['Day', 'day', 'Water', 'water', 'About', 'about']

testo_cambiato = testo
for parola in parole_da_sostituire:
    #rimpiazzo le parole volute
    testo_cambiato = testo.replace(parola, 'PYTHON')

print(f'\nRISULTATO PUNTO 4: il testo opportunamente modificato è \n {testo_cambiato}')



#punto 5 per riscrivere tutte le parole in posizione dispari in maiuscolo 
#Scompongo il testo originale in una lista composta dalle righe del testo originale, così da mantenere la struttura "a capo" del testo originale

righe = testo.splitlines()
#creo una lista vuota in cui inserirò tutte le righe con le parole opportunamente modificate
nuove_righe = []
conta_parola = 0


for riga in righe:
    #itero prima su tutte le righe possibile per poter scomporre le righe in liste composte dalle singole parole
    parole_della_riga = riga.split()
    #creo una lista vuota per la singola riga modificata, che dovrò poi popolare
    riga_mod = []
    for parola in parole_della_riga:
        if conta_parola % 2 == 0:
            riga_mod.append(parola.upper())
        else: 
            #se l'indice è dispari, aggiungo alla fine della lista (cosi da preservare l'ordine) la rispettiva parola nel testo modificato
            riga_mod.append(parola)
        #aggiorno il contatore delle parole della riga in concomitanza con l'aggiornamento della parola, non andrò all' infinito perchè le parole finiscono nella riga
        conta_parola = conta_parola + 1
    #unisco le parole dell' ultima riga con il metodo join(), separate però da uno spazio
    nuove_righe.append(' '.join(riga_mod))

#creo la stringa vuota che corrisponderà al testo finale modificato opportunamente
# qui la sintassi è "separatore.join()", dove per "separatore" si intende il modo in cui voglio che siano separati gli elementi che voglio unire in un'unica stringa
testo_finale = "\n".join(nuove_righe)

print(f'\nRISULTATO PUNTO 5: il testo riscritto con tutte le parole in posizione dispari in maiuscolo è \n {testo_finale}')

#Punto 6 per l'inversione delle parole corrispondenti ai versi in seconda posizione delle strofe

#sfrutto qui le variabili "righe" e "nuove_righe" definite sopra 
 
lenght = len(righe)
nuovi_versi = []
#ontroduco questa condizione per fare si che le righe vuote non "rubino" posizioni buone 
versi_effettivi = []
#inserisco questo contatore perchè altrimenti nel secondo loop for le righe vuote non verebbero saltate
contatore_versi = 0

for verso in righe:
    #introduco la condizione sui versi vuoti
    if verso != '':
        versi_effettivi.append(verso)
    #il secondo verso di ogni strofa sarà pari agli indici 1,5,9 eccetera
        if contatore_versi % 4 == 1:
            verso_specchiato = ''
            #con questo ciclo for inverto le parole. Posso iterare perchè gli elementi della lista sono stringhe e quindi è possibile
            for carattere in verso:
                verso_specchiato = carattere + verso_specchiato
            nuovi_versi.append(verso_specchiato)
        else: 
            nuovi_versi.append(verso)
            
        contatore_versi = contatore_versi + 1
    else:
        #se la riga è vuota, la aggiungo per ricostruire il testo originale ma non la conto tra quelle da sostituire
        nuovi_versi.append(verso)
testo_nuovo = '\n'.join(nuovi_versi)

print(f'\nRISULTATO PUNTO 6: il testo riscritto a specchio dove richiesto è \n {testo_nuovo}')



#punto 7 per trovare eventuali parole che compaiono in tutte e 4 le strofe 

lista_strofe = []
strofa = ''
#costrttore_strofa non è altro che la lista in cui ci saranno tutte le righe relative ad una strofa, che poi verrà trasformata in una stringa chiamata strofa
costruttore_strofa = []
lista_punteggiatura = [',',';','.',':','!','?'] 
lista_sets_strofe = []

#aggiungo questa riga vuota alla fine della lista righe per fare in modo che effettivamente scatti l' ultimo "elif". 
#Altrimenti quando arrivo al termine dell' ultima strofa, cioè all' ultima riga, non trovo nessuna riga vuota riga e quindi non costruisco l'ultima strofa
lista_righe.append('')
#costruisco una lista che contiene tutte le strofe
for riga in lista_righe:
    if riga != '':
        costruttore_strofa.append(riga)
    # introduco questa condizione perchè altrimenti mi printerebbe una stringa vuota all' inizio, essendo il costruttore_strofa vuoto all'inizio
    elif costruttore_strofa != []:
        #la strofa non è suddivisa con gli spazi perchè tanto dovrò solamente confrontare le singole parole
        strofa = ' '.join(costruttore_strofa)
        #aggiorno la strofa uniformando le parole, così da evitare le maiuscole
        strofa = strofa.lower() 
        # "pulizia" delle strofe dalla punteggiatura, mi serve per ottenere delle strofe in cui le parole sono separate dalla punteggiatura per non dover distinguere parole come "ocean" e "ocean."
        for simbolo in lista_punteggiatura:
            strofa = strofa.replace(simbolo, simbolo + '')
            #tolgo proprio la punteggiatura
            strofa = strofa.replace(simbolo, ' ')
        lista_strofe.append(strofa)
        #"svuoto" il costruttore_strofa altrimenti alla fine di ogni ciclo considererò anche le righe relative alla strofa precedente in quella nuova
        costruttore_strofa = []


#costruisco una lista contenente i 4 set di parole per ogni strofa
for strofa in lista_strofe:
    #creo una lista contenente tutte le parole della strofa
    parole = strofa.split()
    lista_sets_strofe.append(set(parole))
#confronto infine i 4 sets 

length = len(lista_sets_strofe)
#tutte le parole comuni dovranno comparire intanto nella prima
parole_comuni = lista_sets_strofe[0]
#itero sugli altri sets della lista
for insieme in lista_sets_strofe[1:length]:
    #interseco gli altri 3 sets con il primo
    parole_comuni = parole_comuni & insieme
dimensione = len(parole_comuni)

print(f'\nRISULTATO PUNTO 7: Le parole comuni alle quattro strofe del testo sono: {dimensione}')


#punto 8 per ordinare le parole
#parto direttamente dalla lista_sets_strofe che ho ricavato prima e creo l'unione tra i set, che poi riconvertirò in lista
#creo l'insieme unione partendo da quello vuoto, che verrà riempito dal ciclo for
unione = set()
for insieme in lista_sets_strofe:
    unione.update(insieme)

lista_un = list(unione)
print(f'\nRISULTATO PUNTO 8.1: la lista univoca di tutte le parole del testo è \n {lista_un}') 

#ordino le parole facendo un confronto sulla lunghezza delle stesse
#calcolo quanti elementi ha questa lista
lunghezza = len(lista_un)
# primo ciclo for per "percorrere" tutti gli elementi della lista
for i in range(lunghezza):
    # questo secondo ciclo for mi serve per evitare di andare "out of range"
    # gli estremi sono questi perchè possiamo notare che ad ogni iterazione l'ultima parola è già nella posizione in cui dovrebbe essere, quindi accorcio il range su cui fare i controlli   
    for j in range(lunghezza - i - 1):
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
#imposto il ciclo for sulla variabile "lista_testo_mod" in cui ho scorporato il testo carattere per carattere
for carattere in lista_senza_spazi:
    #istruzione qualora il carattere sia già nel dizionario, qui includo anche gli spazi!
    if carattere in conteggio_carattere:
        #accedo alla chiave relativa al carattere del ciclo
        conteggio_carattere[carattere] = conteggio_carattere[carattere] + 1
    #se il carattere non c'è, imposto il suo conteggio a 1, non serve prima aggiungerlo e poi porre = 1
    #le cose avvengono in contemporanea
    else:
        conteggio_carattere[carattere] = 1

print(f'\nRISULTATO PUNTO 9: il dizionario richiesto è \n {conteggio_carattere}')

#punto 10 sulla creazione del dizionario per la visualizzazione delle sole lettere

caratteri_speciali = ['.',':',',',';','!','?','-',"'"]
# creo una nuova stringa in cui non cambio lettere maiuscole in minuscole
testo_minuscole = testo.lower()
#splitto carattere per carattere in questo testo modificato
lista_car_min = list(testo_minuscole)
#creo una lista escludendo spazi, " a capo" e caratteri speciali
lista_car_min_mod = []
for carattere in lista_car_min:
    if carattere != '\n' and carattere != ' ' and carattere not in caratteri_speciali:
        lista_car_min_mod.append(carattere)

conteggio_no_speciali = {}
#imposto il ciclo for come prima
for carattere in lista_car_min_mod:
    #istruzione qualora il carattere sia già nel dizionario, qui includo anche gli spazi!
    if carattere in conteggio_no_speciali:
        #accedo alla chiave relativa al carattere del ciclo
        conteggio_no_speciali[carattere] = conteggio_no_speciali[carattere] + 1
    #se il carattere non c'è, imposto il suo conteggio a 1
    else:
        conteggio_no_speciali[carattere] = 1

print(f'\nRISULTATO PUNTO 10: il dizionario richiesto è \n {conteggio_no_speciali}')












      

    




    
        






































