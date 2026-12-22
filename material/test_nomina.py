import unittest
from nomina import calcular_nomina


class TestNomina(unittest.TestCase):

    # ---- 12 casos: 2 (horas) x 3 (retención) x 2 (hijos) ----

    # <= 160 h, sin retención (< 1000 €)
    def test_01_hasta160_sin_retencion_sin_hijos(self):
        self.assertEqual(calcular_nomina(50, 10, False), 500)

    def test_02_hasta160_sin_retencion_con_hijos(self):
        self.assertEqual(calcular_nomina(50, 10, True), 550)

    # <= 160 h, retención 10 % (1000 - 1999 €)
    def test_03_hasta160_retencion10_sin_hijos(self):
        self.assertEqual(calcular_nomina(100, 10, False), 900)

    def test_04_hasta160_retencion10_con_hijos(self):
        self.assertEqual(calcular_nomina(100, 10, True), 950)

    # <= 160 h, retención 20 % (>= 2000 €)
    def test_05_hasta160_retencion20_sin_hijos(self):
        self.assertEqual(calcular_nomina(125, 16, False), 1600)

    def test_06_hasta160_retencion20_con_hijos(self):
        self.assertEqual(calcular_nomina(125, 16, True), 1650)

    # > 160 h, sin retención
    def test_07_mas160_sin_retencion_sin_hijos(self):
        self.assertEqual(calcular_nomina(161, 5, False), 807)

    def test_08_mas160_sin_retencion_con_hijos(self):
        self.assertEqual(calcular_nomina(161, 5, True), 857)

    # > 160 h, retención 10 %
    def test_09_mas160_retencion10_sin_hijos(self):
        self.assertEqual(calcular_nomina(161, 10, False), 1454)

    def test_10_mas160_retencion10_con_hijos(self):
        self.assertEqual(calcular_nomina(170, 10, True), 1625)

    # > 160 h, retención 20 %
    def test_11_mas160_retencion20_sin_hijos(self):
        self.assertEqual(calcular_nomina(200, 15, False), 2640)

    def test_12_mas160_retencion20_con_hijos(self):
        self.assertEqual(calcular_nomina(200, 15, True), 2690)

    # ---- 3 valores límite ----

    def test_13_limite_999_euros(self):          # bruto 999 -> sin retención
        self.assertEqual(calcular_nomina(111, 9, False), 999)

    def test_14_limite_1999_euros(self):         # bruto 1999 -> 10 %
        self.assertEqual(calcular_nomina(1, 1999, False), 1800)

    def test_15_limite_160_horas(self):          # justo 160 h -> sin horas extra
        self.assertEqual(calcular_nomina(160, 10, False), 1440)


if __name__ == '__main__':
    unittest.main()
