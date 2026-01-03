class Noleggio:

    contatore=1

    def __init__(self, data, id_automobile, cognome_cliente):
        self.data=data
        self.id_automobile=id_automobile
        self.cognome_cliente=cognome_cliente

        self.codice = f"N{Noleggio.contatore}"
        Noleggio.contatore += 1 #accresco il contatore per aggiornarne il codice delle automobili noleggiate

    def __str__(self):
        return f"{self.id_noleggio}: Auto {self.id_automobile}, Cliente {self.cognome_cliente}, Data {self.data}"

