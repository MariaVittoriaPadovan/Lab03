class Automobile:
    def __init__(self, codice, marca, modello, anno, posti, disponibile=True):
        self.codice=codice
        self.marca=marca
        self.modello=modello
        self.anno=anno
        self.posti=posti

        self.disponibile=disponibile #per gestire il noleggio dell'automobile

    @property
    def anno(self):
        return self._anno
    @anno.setter
    def anno(self, anno):
        if anno<1886: #anno della prima macchina
            print("Tentativo di impostare un anno non valido")
        else:
            self._anno = anno

    @property
    def numPosti(self):
        return self._numPosti
    @numPosti.setter
    def numPosti(self, numPosti):
        if numPosti<1:
            print("Tentativo di impostare posti non valido")
        else:
            self._numPosti = numPosti

    def __str__(self): #definisco la stampa
        stato= "Disponibile" if self.disponibile else "Noleggiata"
        '''
        è la stessa cosa che scrivere
        if self.disponibile:
            stato="Libera"
        else:
            stato="Noleggiata"
        '''
        return f"{self.codice}| {self.marca} {self.modello} {self.anno}| {self.numPosti} posti - {stato} -"

