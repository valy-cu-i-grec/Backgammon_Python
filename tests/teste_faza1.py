import unittest
from Backend.tabla import Jucator, Tabla
from Backend.zaruri import Zaruri
from Backend.reguli import Mutare, aplica_mutare, mutari_legale


def tabla_goala() -> Tabla:
    t = Tabla()
    t.coloane = [0] * Tabla.NUMAR_COLOANE
    t.bara = {Jucator.ALB: 0, Jucator.NEGRU: 0}
    t.scoase = {Jucator.ALB: 0, Jucator.NEGRU: 0}
    return t


class TestFaza1(unittest.TestCase):
    def test_pozitie_initiala(self) -> None:
        t = Tabla()
        total_alb = sum(x for x in t.coloane if x > 0)
        total_negru = sum(-x for x in t.coloane if x < 0)

        self.assertEqual(total_alb, 15)
        self.assertEqual(total_negru, 15)
        self.assertEqual(t.bara[Jucator.ALB], 0)
        self.assertEqual(t.scoase[Jucator.NEGRU], 0)

    def test_zaruri_duble_si_consum(self) -> None:
        z = Zaruri()
        z.seteaza(4, 4)

        self.assertTrue(z.este_dubla())
        self.assertEqual(z.mutari_ramase, [4, 4, 4, 4])

        z.foloseste(4)
        self.assertEqual(len(z.mutari_ramase), 3)

        with self.assertRaises(ValueError):
            z.foloseste(6)

    def test_poarta_adversarului_blocheaza_mutarea(self) -> None:
        t = tabla_goala()
        t.coloane[0] = 1
        t.coloane[3] = -2

        mutari = mutari_legale(t, Jucator.ALB, [3])
        self.assertEqual(mutari, [])

    def test_capturare_piesa_singura(self) -> None:
        t = tabla_goala()
        t.coloane[0] = 1
        t.coloane[3] = -1

        z = Zaruri()
        z.seteaza(3, 5)

        a_mancat = aplica_mutare(t, Jucator.ALB, Mutare(0, 3, 3), z)

        self.assertTrue(a_mancat)
        self.assertEqual(t.coloane[3], 1)
        self.assertEqual(t.bara[Jucator.NEGRU], 1)
        self.assertEqual(z.mutari_ramase, [5])

    def test_reintrare_obligatorie_de_pe_bara(self) -> None:
        t = tabla_goala()
        t.bara[Jucator.ALB] = 1
        t.coloane[10] = 2

        mutari = mutari_legale(t, Jucator.ALB, [2, 5])

        self.assertTrue(len(mutari) > 0)
        for m in mutari:
            self.assertEqual(m.sursa, Tabla.POZITIE_BARA)

    def test_scoatere_piese_cu_zar_mai_mare(self) -> None:
        t = tabla_goala()
        t.coloane[20] = 1
        t.coloane[22] = 1

        mutari = mutari_legale(t, Jucator.ALB, [6])

        self.assertIn(Mutare(20, Tabla.POZITIE_SCOASA, 6), mutari)
        self.assertNotIn(Mutare(22, Tabla.POZITIE_SCOASA, 6), mutari)

    def test_regula_zarului_mai_mare(self) -> None:
        t = tabla_goala()
        t.coloane[0] = 1
        t.coloane[7] = -2

        mutari = mutari_legale(t, Jucator.ALB, [2, 5])

        self.assertEqual(mutari, [Mutare(0, 5, 5)])


if __name__ == "__main__":
    unittest.main()