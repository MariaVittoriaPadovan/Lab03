import csv
from automobile import Automobile
from noleggio import Noleggio


class Autonoleggio:
    def __init__(self, nome, responsabile):
        """Inizializza gli attributi e le strutture dati"""

        self._nome=nome
        self._responsabile=responsabile

        self._ultimo_codice=0 #serve come contatore delle automobili nella struttura per la funzione aggiungi automobile

        self.automobili = []
        self.noleggi = []

    @property #metodo getter
    def responsabile(self):
        return self._responsabile

    @responsabile.setter #metodo setter
    def responsabile(self, responsabile):
        self._responsabile=responsabile

    def carica_file_automobili(self, file_path):
        """Carica le auto dal file"""

        self.automobili.clear() #ripulisce la lista automobili

        try:
            with open(file_path, newline="", encoding='utf-8') as f:
                reader=csv.reader(f)
                for riga in reader:
                    codice, marca, modello, anno, posti= riga
                    auto=Automobile(codice, marca, modello, int(anno), int(posti))
                    self.automobili.append(auto)

                    self._ultimo_codice = max(self._ultimo_codice, int(auto.codice[1:])) #per gestire il nuovo codice da dare all'automobile aggiunta
                    # tra tutti i codici trova il maggiore
                return self.automobili

        except FileNotFoundError:
            raise FileNotFoundError("File non trovato")


    def aggiungi_automobile(self, marca, modello, anno, numPosti):
        """Aggiunge un'automobile nell'autonoleggio: aggiunge solo nel sistema e non aggiorna il file"""

        if self.automobili: #se self.automobili non è una lista vuota
            self._ultimo_codice += 1 #aggiunge uno al codice più grande

        else: #se self.automobili è una lista vuota
            self._ultimo_codice = 1

        codice = f"A{self._ultimo_codice}"
        nuovaAuto=Automobile(codice,marca, modello, anno, numPosti)
        self.automobili.append(nuovaAuto)

        return nuovaAuto


    def automobili_ordinate_per_marca(self):
        """Ordina le automobili per marca in ordine alfabetico"""

        return sorted(self.automobili, key=lambda automobile: automobile.marca)


    def nuovo_noleggio(self, data, id_automobile, cognome_cliente):
        """Crea un nuovo noleggio"""

        auto=None #variabile temporanea da riempire dopo
        for a in self.automobili:
            if a.codice == id_automobile: #vedo se in self.automobili è presente una macchina con quell'id
                auto=a
                break

        if auto == None: #se l'automobile non è presente
            raise Exception("L'automobile non esiste")

        if not auto.disponibile: #se l'automobile non è disponibile
            raise Exception("L'automobile è già stata noleggiata")

        noleggio = Noleggio(data, id_automobile, cognome_cliente)

        auto.disponibile = False #l'auto è stata noleggiata, modifico il valore per non farla noleggiare nuovamente
        self.noleggi.append(noleggio)

        return noleggio


    def termina_noleggio(self, id_noleggio):
        """Termina un noleggio in atto"""

        noleggio= None

        for n in self.noleggi:
            if n.codice == id_noleggio:
                noleggio = n
                break

        if noleggio is None:
            raise Exception("Il noleggio non esiste")

        for a in self.automobili:
            if a.codice == noleggio.id_automobile:
                a.disponibile= True
                break

        self.noleggi.remove(noleggio)

        return noleggio
