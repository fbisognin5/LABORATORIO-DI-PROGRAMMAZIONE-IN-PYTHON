#fase di import delle 3 librerie necessarie per gestire i punti richiesti
import numpy as np
import matplotlib.pyplot as plt
import sympy as sp


class Integratore: 
    '''Si occupa della gestione dell'operazione di integrazione di una funzione a nostra scelta'''
    
    #inizializzo la classe "integratore", assegnando i valori di: estremi dell'intervallo scelti,
    #tolleranza massima di errore e i punti (di default) su cui campioniamo la funzione in questione
    def __init__(self, intervallo_a, intervallo_b, tolleranza, punti_iniziali = 10):
        '''Inizializza la nuova istanza con questi 4 parametri'''

        #questi saranno gli estremi dell'intervallo
        self.a = intervallo_a
        self.b = intervallo_b
        
        #inizializzazione dei punti inziali, sapendo tuttavia
        #che senza ulteriori specifiche, la funzione verrà campionata su 10 punti (default)
        self.punti_iniziali = punti_iniziali

        #inizializziamo i contenitori vuoti che conterranno i dati da "riempire" più tardi
        self.risultato_finale = 0.0
        #salvo il valore che verrà passato dall'utente
        self.tolleranza = tolleranza

        #inizio salvando delle tuple vuote che alla fine dovranno essere riempite dalle coppie di punti (x,y)
        #(tuple) e poi passate al plot di un grafico
        self.momento_iniziale = ()
        self.momento_intermedio = ()
        self.momento_finale = ()

    
    def integra_trapezi(self, x, y):
        '''Calcola manualmente l'integrale di una data funzione, seguendo il metodo dei trapezi'''
        #Nota: qui x e y saranno considerati come degli array di punti, che considererò separatamente.

        #partiamo da una misura dell'area pari a 0
        area_totale = float(0)

        #è noto che, qualora avessi n punti da considerare, il numero degli intervalli ad essi interni sarebbe n-1
        numero_intervalli = len(x) - 1

        for i in range(numero_intervalli):

            #estraggo dalla lista i due punti (sull'asse x) da considerare
            x_i = x[i]
            x_i1 = x[i+1]

            #calcolo l'altezza del trapezio costruito sui punti x_i e x_(i+1)
            #notare che qui non serve il valore assoluto visto il loro ordinamento crescente
            dx_i = x_i1 - x_i 

            #calcolo le due basi del trapezio costruito sui punti x_i e x_(i+1)
            h_i = y[i]
            h_i1 = y[i+1]

            area_i = float(((h_i + h_i1) * dx_i) / 2)

            area_totale = area_totale + area_i

        return area_totale


    
    def calcola_integrale(self, funzione_scelta, incremento_punti, n_punti_max = 1000):
        '''Calcola l'integrale in maniera iterativa, basandosi sulla funzione voluta, i punti 
        di campionamento e gli estremi dell'intervallo che vengono scelti. Inoltre, di default il
        numero massimo di punti su cui campioniamo la funzione è pari a 1000
        '''

        #inizializzo lo scarto iniziale tra i 2 integrali come maggiore della tolleranza per dare una
        #condizione di sicurezza e per fare in modo di entrare effettivamente nel ciclo while
        scarto = self.tolleranza + 1
        #determino il numero di punti iniziale su cui calcolare la funzione
        n_punti = self.punti_iniziali
        #il procedimento di calcolo sarà iterativo, quindi devo per forza considerare un'
        #approssimazione "precedente", la quale dovrà per forza partire da 0
        integrale_precedente = 0
        
        #tengo conto del numero di iterazioni totali per lo svolgimento dei punti successivi
        iterazioni_totali = 0

        #creo una lista vuota in cui inserirò tutte le coppie (x,y) di array per plottare i vari grafici
        dati_per_grafici = []

        #questo while mi dice "finchè lo scarto non è sufficientemente piccolo, svolgi le operazioni
        #indicate" e "finche il numero di punti di campionamento non raggiunge il numero massimo, esegui..""
        while scarto > self.tolleranza and n_punti <= n_punti_max:

            #creo un vettore contenente le coordinate x degli "n_punti" (equidistanziati) di campionamento della funzione
            x = np.linspace(self.a, self.b, n_punti)
            #calcolo quanto vale la funzione in questi punti, creando un array in automatico
            y = funzione_scelta(x)

            #calcolo l'integrale tramite la formula dei trapezi, con il metodo calcola_integrale_
            integrale_attuale = self.integra_trapezi(x, y)

            #salvo i risultati puntiche poi dovrò estrarre per plottare la funzione nei 3 momenti richiesti,
            #cioè aggiungo la coppia di punti, ossia una tupla, (x,y) corrispondente all' iterazione
            dati_per_grafici.append((x,y))

            #calcolo lo scarto tra i due integrali solamente dopo la prima iterazione, cosi da avere effettivamente un confronto
            if iterazioni_totali > 0:

                #aggiorno lo scarto calcolando la differenza (per sicurezza in valore assoluto) tra i due integrali
                scarto = abs(integrale_attuale - integrale_precedente)

            #aggiorno tutte le variabili per rientrare nel ciclo while e rieseguire le operazioni
            integrale_precedente = integrale_attuale

            #incremento ciclicamente il numero di punti su cui calcolare (questo dato, come gli altri, verranno passati dall' utente)
            n_punti = n_punti + incremento_punti
                
            iterazioni_totali = iterazioni_totali + 1

        #salvo i risultati ai quali sono interessato nell'oggetto
        self.iterazioni = iterazioni_totali
        self.risultato = integrale_attuale 

        self.momento_iniziale = dati_per_grafici[0]
        #utilizzo il doppio back slash per una divisione tra interi (con relativa approssimazione)
        self.momento_intermedio = dati_per_grafici[(len(dati_per_grafici))//2] 
        self.momento_finale = dati_per_grafici[-1]

    
    def genera_grafici(self, soglia_y):
        '''Gestisce il plot dei grafici e il punto riguardante la soglia passata dall'utente'''

        #ricordo che metto il trattino per non considerare il secondo output della funzione subplots
        fig, _ = plt.subplots(nrows=1, ncols=1)

        graph = fig.gca()

        #divido il disegno in 3 momenti, presi dai risultati di cui sopra

        #estraggo la tupla contenente i dati iniziali salvati con il metodo precedente
        dati_iniziali = self.momento_iniziale
        #distinguo x iniziale e y iniziale
        x_ini = dati_iniziali[0]
        y_ini = dati_iniziali[1]

        graph.plot(x_ini, y_ini, color = 'r',linewidth = 1.0, alpha = 0.4, marker = 's', label = 'Plot della stima iniziale')


        #estraggo la tupla contente i dati intermedi salvati con il metodo precedente
        dati_intermedi = self.momento_intermedio
        #distinguo x intermedia e y intermedia
        x_int = dati_intermedi[0]
        y_int = dati_intermedi[1]

        graph.plot(x_int, y_int, color = 'orange',linewidth = 2.0, label = 'Plot della stima intermedia')

        #estraggo la tupla contennte i dati finali salvati con il metodo precedente
        dati_finali = self.momento_finale
        #distinguo x intermedia e y intermedia
        x_fin = dati_finali[0]
        y_fin = dati_finali[1]

        graph.plot(x_fin, y_fin, color = 'green',linewidth = 1.0,label = 'Plot della stima finale')
 
        #da ricerche sui forum e sui siti di plt, utilizzo loc = posizione per spostare la legenda (si sovrapponeva al grafico)
        #discorso analogo per le dimensioni del testo
        graph.legend(loc = 'upper right', fontsize = 'small')

        graph.set_xlabel('asse x')   

        graph.set_ylabel('asse y')   
        
        graph.set_title("Evoluzione del plot del grafico della funzione da integrare")

        fig.savefig('function.png')

        #chiudo la figura per liberare spazio in memoria
        plt.close(fig)

        #da qui in poi gestiamo la parte relativa al filtraggio dei punti al di sopra di una certa soglia y
        #considero i dati dell'ultimo campionamento, che è il più preciso e quello composto da piu punti

        #inizializzo due liste vuote da "popolare" con valori di x e y tali per cui i corrispondenti valori di
        #y stanno sopra la soglia che deciderà l'utente

        x_sopra_soglia = []
        y_sopra_soglia = []

        #indica quante entrate presenta il vettore y
        dimensione = len(y_fin)

       
        for i in range(dimensione):

            #controllo soglia
            if y_fin[i] > soglia_y:

                #aggiungo alle lista con i valori "sopra soglia" i "punti buoni" trovati grazie al controllo
                x_sopra_soglia.append(x_fin[i])
                y_sopra_soglia.append(y_fin[i])


        #plot del rispettivo grafico con i valori sopra soglia
        
        fig_soglia, _ = plt.subplots()

        grafico = fig_soglia.gca()

        grafico.plot(x_sopra_soglia, y_sopra_soglia, color = 'orange', linewidth = 1.0, label = f'Punti sopra la soglia y = {soglia_y}')

        #plotto "manualmente" una retta orizzontale considerando i due estremi dell' intervallo per la coordinata x e y_soglia per la coordinata y
        grafico.plot([self.a, self.b],[soglia_y, soglia_y], color = 'blue', linestyle = '--', label = f'Retta y = {soglia_y}')

        grafico.set_xlabel('asse x')   

        grafico.set_ylabel('asse y') 
        
        grafico.set_title(f"Grafico dei punti sopra la selezionata y = {soglia_y}")

        #da ricerche sui forum e sui siti di plt, utilizzo loc = posizione per spostare la legenda (si sovrapponeva al grafico)
        #discorso analogo per le dimensioni del testo
        grafico.legend(loc = 'upper right', fontsize = 'small')

        fig_soglia.savefig('grafico_soglia.png')

        #chiudo la figura per liberare spazio in memoria ed evitare che i grafici si sovrappongano in memoria
        plt.close(fig_soglia)



#fuori dalla classe definisco le funzioni da integrare e la funzione main

def profilo_gaussiano(x, sigma):
    # valore profilo gaussiano in posizione x, data apertura
    return np.exp(-0.5*((x/sigma)**2))

#visto che nel metodo "calcola_integrale" ammettiamo solamente funzioni con argomento una
#sola variabile, allora modifico la gaussiana in questo modo
def gaussiana_per_int(x):
    return profilo_gaussiano(x, 10)

#le seguenti sono le 3 funzioni scelte da integrare
def polinomio(x):
    return x**4 + 3*x**3 + x**2 + 5*x + 1

def esponenziale(x):
    return np.exp(-3*x)

def seno(x):
    return np.sin(x)


def main():
    '''Gestisce le operazioni di scelta dei parametri da passare ai metodi della classe "Integratore"'''

    print('\n   INTEGRATORE NUMERICO TRAMITE IL METODO DEI TRAPEZI   ')

    #parte dedicata alla scelta della funzione da integrare

    print('\n    Scelta della funzione da integrare    ')
    print('\nLe scelte disponibili sono le seguenti: ')
    print('\n1. Gaussiana con varianza sigma pari a 10 ')
    print('\n2. Funzione polinomiale di quarto grado ')
    print('\n3. Funzione esponenziale ')
    print('\n4. Funzione seno')

    scelta_funzione = input('\nQuale funzione si vuole integrare in un intervallo fissato? ')

    try:

        numero = scelta_funzione[0]
        
        #utilizzo la sintassi try except per forzare un errore di tipo ValueError 
        scelta_definitiva = int(scelta_funzione)

        #forzo e genero un errore di tipo "ValueError" se il numero selezionato è maggiore di 4
        if scelta_definitiva > 4 or scelta_definitiva <= 0:
            raise ValueError

    #serie di 2 blocchi except in seguito a due blocchi try 
    except IndexError:

        print('\nSpiacente! Si prega di ricominciare il procedimento, digitando qualcosa prima di proseguire. ')

        return

    except ValueError:

        print('\nErrore! Si prega di digitare un numero intero valido')

        return


    #controlli sulla validità degli input
    #qui sfrutto un approccio misto tra LBYL e EAFP

    print('\nSi prega di inserire i dati richiesti correttamente, altrimenti verrà richiesto un loro reinserimento totale una volta appurati errori di battitura. ')
    
    parametro_test = 0
    #utilizzo un ciclo while per fare in modo che non si debba ricominciare il procedimento ad ogni errore
    
    while parametro_test == 0:
        
        #scelta interattiva dei parametri da passare ai metodi della classe integratore
        a = input("\nScrivere l'estremo sinistro dell' intervallo di integrazione: ")
        b = input("\nScrivere l'estremo destro dell' intervallo di integrazione: ")
        tolleranza = input("\nScrivere la tolleranza massima accettata per l'approssimazione dell'integrale: ")
        soglia = input("\nInserire una soglia sull' asse delle y per il plot del grafico al di sopra di essa: ")
        incremento_punti = input("\nInserire un valore per l'incremento regolare dei punti di campionamento: ")
        
        try: 
            #a questi 3 comandi seguirà un except index error
            a[0]
            b[0]
            tolleranza[0]
            soglia[0]
            incremento_punti[0]

            #a questi comandi seguirà un except value error
            a_mod = float(a)
            b_mod = float(b)
            #metto il valore assoluto cosi non ho problemi qualora l'utente scegliesse una quantità negativa
            toll_mod = abs(float(tolleranza))
            soglia_mod = float(soglia)
            incremento_punti_mod = int(incremento_punti)


            #controllo sull'ordine degli estremi di integrazione, già convertiti a float
            if a_mod >= b_mod:
                print("\nAttenzione! E' stato rilevato che l'estremo sinistro dell' intervallo è maggiore di quello destro. Riprendere il processo di inserimento ")
                #con questo continue torno all'inizio del blocco dei parametri 
                continue

            parametro_test = 1
        
        except IndexError:
            print('\nSpiacente! Si prega di digitare qualcosa prima di confermare. ')

        except ValueError:
            print('\nSpiacente! Si prega di digitare solamente dei numeri accettati prima di continuare. ')

    #in base alla scelta, ricavo la funzione che devo integrare e passare all'istanza della classe

    if scelta_definitiva == 1:
        f_scelta = gaussiana_per_int

    elif scelta_definitiva == 2:
        f_scelta = polinomio

    elif scelta_definitiva == 3:
        f_scelta = esponenziale
    
    elif scelta_definitiva == 4:
        f_scelta = seno


    integratore = Integratore(a_mod, b_mod, toll_mod)
    
    #calcolo dell'integrale con i parametri passati all'istanza della classe
    integratore.calcola_integrale(f_scelta, incremento_punti_mod)

    #genero i grafici passando il parametro soglia
    integratore.genera_grafici(soglia_mod)

    print(f"\nIl risultato del processo di integrazione tra {a_mod} e {b_mod} della funzione scelta è: {integratore.risultato}")
    print(f"\nIl numero di iterazioni che sono state necessarie per raggiungere la tolleranza desiderata è: {integratore.iterazioni}")

    print("\nI grafici 'function.png e grafico_soglia.png sono stati generati")













    







main()


        



        

                





            












