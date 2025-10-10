import csv

from automobile import Automobile

from noleggio import Noleggio


class Autonoleggio:
    def __init__(self, nome, responsabile):
        """Inizializza gli attributi e le strutture dati"""

        self.automobili=[] #è una lista di oggetti

        self.nome=nome
        self.responsabile=responsabile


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
            for auto in self.automobili:
                ultimoCodice=max(int(auto.codice[1:])) #considera la parte numerica togliendo la A
                nuovoCodice=f"A{ultimoCodice+1}" #aggiunge uno al codice più grande del file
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
        # TODO

        self.noleggio=[] #è una lista di oggetti come automobile

        if self.noleggio: #se non è una lista vuota
            for noleggio in self.noleggio:
                ultimoNumero=max(int(noleggio.id_noleggio[1:]))
                id_noleggio=f"N+{ultimoNumero+1}"
        else:
            id_noleggio="N1"

        noleggio=Noleggio(id_noleggio,data, id_automobile, cognome_cliente)

        return self.noleggio

        for id_automobile in self.noleggio:
            if id_automobile and

    def termina_noleggio(self, id_noleggi,):
        """Termina un noleggio in atto"""
        # TODO
