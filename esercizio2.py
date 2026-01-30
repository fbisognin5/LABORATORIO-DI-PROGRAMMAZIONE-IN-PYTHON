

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

print(numero_righe)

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

print(len(lista_parole))

#punto 3 per il conteggio dei caratteri effettivi
lista_testo = list(testo)
caratteri_totali = len(lista_testo)


lista_senza_spazi = []
#conto i caratteri eliminando gli spazi vuoti e gli "a capo"
for carattere in lista_testo:
    if carattere != '' and carattere != '\n':
        lista_senza_spazi.append(carattere)

caratteri_senza_spazi = len(lista_senza_spazi)


#faccio scegliere all' utente in quale modo vuole contare i caratteri nella poesia
scelta = input("Vuoi includere gli spazi nel conteggio dei caratteri? ")

if scelta == 'si':
    print(f'Il numero totale di caratteri, includendo gli spazi, è : {caratteri_totali}')
elif scelta == 'no':
    print(f'Il numero totale di caratteri, non includendo gli spazi è {caratteri_senza_spazi}')
else: 
    print('Spiacenti, riprovare rispondendo correttamente si o no')


#punto 4 per la sostituzione delle parole
#Uso il metodo .replace() per le stringhe  --> per non usare il metodo replace, si potrebbe scomporre parola per parola, modificando opportunamente il testo originale aggiungendo uno spazio tra punteggiatura e parola, e inserirlo in una lista, utilizzando poi però il metodo .join()
parole_da_sostituire = ['Day', 'day', 'Water', 'water', 'About', 'about']

for parola in parole_da_sostituire:
    testo = testo.replace(parola, 'PYTHON')

print(testo)

#punto 5 per riscrivere tutte le parole in posizione dispari in maiuscolo 
#Qui devo per forza scomporre il tutto in una lista perchè mi serve l'indice per capire se sono in posizione pari o dispari








































