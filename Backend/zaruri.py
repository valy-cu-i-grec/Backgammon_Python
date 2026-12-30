import random

class Zaruri:
    def __init__(self) -> None:
        self.valori: tuple[int,int] = (0, 0)
        self.mutari_ramase: list[int] = []

    def arunca(self) -> tuple[int, int]:
        z1 = random.randint(1,6)
        z2 = random.randint(1,6)
        self.seteaza(z1,z2)
        return self.valori

    def seteaza(self, z1: int, z2: int) -> None:
        self.valori = (z1, z2)
        if z1 == z2:
            self.mutari_ramase = [z1] * 4
        else:
            self.mutari_ramase = [z1, z2]

    def este_dubla(self) -> bool:
        return self.valori[0] != 0 and self.valori[0] == self.valori[1]

    def mai_are_mutari(self) -> bool:
        return len(self.mutari_ramase) > 0

    def foloseste(self, zar: int) -> None:
        if zar not in self.mutari_ramase:
            raise ValueError(f"Zarul {zar} nu este disponibil în {self.mutari_ramase}")
        self.mutari_ramase.remove(zar)

    def __str__(self) -> str:
        return f"Zaruri: {self.valori}, Mutari ramase: {self.mutari_ramase}"
    