from dataclasses import dataclass
from Backend.tabla import Jucator, Tabla
from Backend.zaruri import Zaruri

@dataclass(frozen=True)
class Mutare:
    sursa: int
    destinatie: int
    zar: int

    def __str__(self) -> str:
        s = "BARA" if self.sursa == Tabla.POZITIE_BARA else str(self.sursa)
        d = "SCOASA" if self.destinatie == Tabla.POZITIE_SCOASA else str(self.destinatie)
        return f"{s} -> {d} (Zar: {self.zar})"


def _are_piese_mai_in_spate(tabla: Tabla, jucator: Jucator, sursa: int) -> bool:
    if jucator == Jucator.ALB:
        interval = range(18, sursa)
    else:
        interval = range(sursa + 1, 6)
    return any(tabla.piese_pe_coloana(i, jucator) > 0 for i in interval)


def mutari_pentru_zar(tabla: Tabla, jucator: Jucator, zar: int) -> list[Mutare]:
    mutari: list[Mutare] = []
    if tabla.are_piese_pe_bara(jucator):
        destinatie = (zar - 1) if jucator == Jucator.ALB else (24 - zar)
        if not tabla.este_coloana_blocata(destinatie, jucator):
            mutari.append(Mutare(Tabla.POZITIE_BARA, destinatie, zar))
        return mutari

    poate_scoate = tabla.toate_piesele_in_casa(jucator)

    for sursa in range(Tabla.NUMAR_COLOANE):
        if tabla.piese_pe_coloana(sursa, jucator) == 0:
            continue

        destinatie = sursa + zar * jucator.value

        if 0 <= destinatie < Tabla.NUMAR_COLOANE:
            if not tabla.este_coloana_blocata(destinatie, jucator):
                mutari.append(Mutare(sursa, destinatie, zar))
        elif poate_scoate:
            scoatere_exacta = (destinatie == 24) if jucator == Jucator.ALB else (destinatie == -1)
            if scoatere_exacta or not _are_piese_mai_in_spate(tabla, jucator, sursa):
                mutari.append(Mutare(sursa, Tabla.POZITIE_SCOASA, zar))

    return mutari

from Backend.zaruri import Zaruri


def _genereaza_secvente(
    tabla: Tabla,
    jucator: Jucator,
    zaruri_ramase: list[int],
    secventa_curenta: list[Mutare],
    rezultate: list[list[Mutare]],
) -> None:
    if not zaruri_ramase:
        rezultate.append(secventa_curenta)
        return

    a_mutat = False
    for zar in set(zaruri_ramase):
        mutari_posibile = mutari_pentru_zar(tabla, jucator, zar)
        for mutare in mutari_posibile:
            a_mutat = True
            tabla_noua = tabla.cloneaza()
            tabla_noua.muta_piesa(jucator, mutare.sursa, mutare.destinatie)

            zaruri_noi = zaruri_ramase.copy()
            zaruri_noi.remove(zar)

            _genereaza_secvente(
                tabla_noua,
                jucator,
                zaruri_noi,
                secventa_curenta + [mutare],
                rezultate,
            )

    if not a_mutat and secventa_curenta:
        rezultate.append(secventa_curenta)


def secvente_legale(
    tabla: Tabla, jucator: Jucator, zaruri_ramase: list[int]
) -> list[list[Mutare]]:
    toate_secventele: list[list[Mutare]] = []
    _genereaza_secvente(tabla, jucator, zaruri_ramase, [], toate_secventele)

    if not toate_secventele:
        return []

    lungime_maxima = max(len(s) for s in toate_secventele)
    secvente_maxime = [s for s in toate_secventele if len(s) == lungime_maxima]

    if lungime_maxima == 1 and len(set(zaruri_ramase)) > 1:
        zar_maxim = max(s[0].zar for s in secvente_maxime)
        secvente_maxime = [s for s in secvente_maxime if s[0].zar == zar_maxim]

    return secvente_maxime


def mutari_legale(
    tabla: Tabla, jucator: Jucator, zaruri_ramase: list[int]
) -> list[Mutare]:
    secvente = secvente_legale(tabla, jucator, zaruri_ramase)
    return list({s[0] for s in secvente})


def aplica_mutare(
    tabla: Tabla, jucator: Jucator, mutare: Mutare, zaruri: Zaruri
) -> bool:
    if mutare not in mutari_legale(tabla, jucator, zaruri.mutari_ramase):
        raise ValueError(f"Mutare ilegală: {mutare}")

    a_mancat = tabla.muta_piesa(jucator, mutare.sursa, mutare.destinatie)
    zaruri.foloseste(mutare.zar)
    return a_mancat