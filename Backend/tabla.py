from enum import IntEnum
class Jucator(IntEnum):
    ALB = 1
    NEGRU = -1

    def adversar(self) -> "Jucator":
        return Jucator.NEGRU if self == Jucator.ALB else Jucator.ALB

class Tabla:
    NUMAR_COLOANE = 24
    PIESE_PER_JUCATOR = 15
    POZITIE_BARA = -1
    POZITIE_SCOASA = 24

    def __init__(self) ->None:
        self.coloane: list[int] = [0] * self.NUMAR_COLOANE
        self.bara: dict[Jucator, int] = {
            Jucator.ALB: 0,
            Jucator.NEGRU: 0
        }
        self.scoase: dict[Jucator, int] = {
            Jucator.ALB: 0,
            Jucator.NEGRU: 0
        }
        self.aseaza_pozitia_initiala()
    def aseaza_pozitia_initiala(self) -> None:
        self.coloane = [0] * self.NUMAR_COLOANE
        self.bara = {Jucator.ALB: 0, Jucator.NEGRU: 0}
        self.scoase = {Jucator.ALB: 0, Jucator.NEGRU: 0}

        #piese albe, casa = 18 - 23
        self.coloane[0] = 2
        self.coloane[11] = 5
        self.coloane[16] = 3
        self.coloane[18] = 5

        #piese negre, casa = 0 - 5
        self.coloane[23] = -2
        self.coloane[12] = -5
        self.coloane[7] = -3
        self.coloane[5] = -5

    def are_piese_pe_bara(self, jucator: Jucator) -> bool:
        return self.bara[jucator] > 0

    def piese_pe_coloana(self, index: int, jucator: Jucator) -> int:
        valoare = self.coloane[index] * jucator
        return valoare if valoare > 0 else 0

    def este_coloana_blocata(self, index: int, jucator: Jucator) -> bool:
        return (self.coloane[index] * jucator) <= -2

    def toate_piesele_in_casa(self, jucator: Jucator) -> bool:
        if self.are_piese_pe_bara(jucator):
            return False
        interval_exterior = range(0, 18) if jucator == Jucator.ALB else range(6, 24)
        for i in interval_exterior:
            if self.piese_pe_coloana(i, jucator) > 0:
                return False
        return True

    def este_castigator(self, jucator: Jucator) -> bool:
        return self.scoase[jucator] == self.PIESE_PER_JUCATOR

    def muta_piesa(self, jucator: Jucator, sursa: int, destinatie: int) -> bool:
        if sursa == self.POZITIE_BARA:
            self.bara[jucator] -= 1
        else:
            self.coloane[sursa] -= jucator

        if destinatie == self.POZITIE_SCOASA:
            self.scoase[jucator] += 1
            return False

        a_mancat = False
        if self.coloane[destinatie] * jucator == -1:
            self.coloane[destinatie] = 0
            self.bara[jucator.adversar()] += 1
            a_mancat = True

        self.coloane[destinatie] += jucator
        return a_mancat

    def cloneaza(self) -> "Tabla":
        copie = Tabla.__new__(Tabla)
        copie.coloane = self.coloane.copy()
        copie.bara = self.bara.copy()
        copie.scoase = self.scoase.copy()
        return copie
