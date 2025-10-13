import csv

from automobile import Automobile

from noleggio import Noleggio


class Autonoleggio:
    def __init__(self, nome, responsabile):
        """Inizializza gli attributi e le strutture dati"""

        self.nome=nome
        self.responsabile=responsabile
        self.automobili = []  # è una lista di oggetti
        self.noleggi=[]


    def carica_file_automobili(self, file_path):
        """Carica le auto dal file"""

        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                reader=csv.reader(f)

                righe=[riga for riga in reader]

                for riga in righe:
                    codice=riga[0]
                    marca=riga[1]
                    modello=riga[2]
                    anno=int(riga[3])
                    numPosti=int(riga[4])

                    auto=Automobile(codice, marca, modello, anno, numPosti)
                    self.automobili.append(auto)

                return self.automobili

        except FileNotFoundError:
            print(f'File {file_path} non trovato.')
            return None


    def aggiungi_automobile(self, marca, modello, anno, numPosti):
        """Aggiunge un'automobile nell'autonoleggio: aggiunge solo nel sistema e non aggiorna il file"""

        if self.automobili: #se self.automobili non è una lista vuota
            ultimoCodice = max(int(a.codice[1:]) for a in self.automobili) #tra tutti i codici trova il maggiore
            nuovoCodice = f"A{ultimoCodice + 1}" #aggiunge uno al codice più grande

        else: #se self.automobili è una lista vuota
            nuovoCodice=f"A1"

        nuovaAuto=Automobile(nuovoCodice,marca, modello, anno, numPosti)
        self.automobili.append(nuovaAuto)

        return nuovaAuto


    def automobili_ordinate_per_marca(self):
        """Ordina le automobili per marca in ordine alfabetico"""

        automobili_ordinate=self.automobili[:]
        for i in range(len(automobili_ordinate)-1):
            for j in range(i+1,len(automobili_ordinate)):
                if automobili_ordinate[i].marca > automobili_ordinate[j].marca:
                    automobili_ordinate[i],automobili_ordinate[j] = automobili_ordinate[j],automobili_ordinate[i]
                    #ho scambiato le due automobili
        return automobili_ordinate


    def nuovo_noleggio(self, data, id_automobile, cognome_cliente):
        """Crea un nuovo noleggio"""

        a=None
        for auto in self.automobili:
            if auto.codice == id_automobile:
                a=auto
                break

        if a == None:
            raise Exception("L'automobile non esiste")

        if a.noleggiata:
            raise Exception("L'automobile è già stata noleggiata")

        if self.noleggi: #se non è una lista vuota, quindi se ci sono già noleggi
            ultimoNumero=max(int(noleggio.id_noleggio[1:]) for noleggio in self.noleggi) #considero solo la parte numerica
            id_noleggio=f"N{ultimoNumero+1}"
        else: #se non ci sono ancora noleggi
            id_noleggio="N1"

        a.noleggiata=True

        noleggio=Noleggio(id_noleggio,data, id_automobile, cognome_cliente)

        self.noleggi.append(noleggio)

        return self.noleggi


    def termina_noleggio(self, id_noleggio):
        """Termina un noleggio in atto"""

        noleggio_terminato= None

        for noleggio in self.noleggi:
            if noleggio.id_noleggio == id_noleggio:
                noleggio_terminato = noleggio
                break

        if noleggio_terminato is None:
            raise Exception("Il noleggio non esiste")

        for a in self.automobili:
            if a.codice == noleggio_terminato.id_automobile:
                a.noleggiata= False
                break

        self.noleggi.remove(noleggio_terminato)

        return noleggio_terminato
