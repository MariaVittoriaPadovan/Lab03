import csv

from unicodedata import numeric

from automobile import Automobile


class Autonoleggio:
    def __init__(self, nome, responsabile):
        """Inizializza gli attributi e le strutture dati"""
        # TODO
        self.automobili=[]

        self.nome=nome
        self.,responsabile=responsabile


    def carica_file_automobili(self, file_path):
        """Carica le auto dal file"""
        #controlla ma in teoria va bene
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
        # TODO
        for automobile in automobili:


        nuovaAuto=Automobile(marca, modello, anno, numPosti)
        self.automobili.append(nuovaAuto)

    def automobili_ordinate_per_marca(self):
        """Ordina le automobili per marca in ordine alfabetico"""
        # TODO
        for automobile in automobili:
            marche=automobile.marca
            marche.sort()


    def nuovo_noleggio(self, data, id_automobile, cognome_cliente):
        """Crea un nuovo noleggio"""
        # TODO


    def termina_noleggio(self, id_noleggio):
        """Termina un noleggio in atto"""
        # TODO
