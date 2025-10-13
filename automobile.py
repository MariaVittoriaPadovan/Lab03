class Automobile:
    def __init__(self, codice, marca, modello, anno, numPosti):
        self.codice=codice
        self.marca=marca
        self.modello=modello
        self.anno=anno
        self.numPosti=numPosti

        self.noleggiata= False #serve per capire se l'auto è gia stata noleggiata o no, all'inizio è libera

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

    def __str__(self):
        if self.noleggiata:
            stato="Noleggiata"
        else:
            stato="Libera"

        return f"{self.codice}: {self.marca}, {self.modello}, {self.anno}, {self.numPosti} posti - {stato} -"

