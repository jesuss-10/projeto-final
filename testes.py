"""Testes básicos do sistema."""
import unittest
from modelos_base import Carro, Moto
from frota import Frota


class TestSistemaFrota(unittest.TestCase):
    def test_calculo_carro(self):
        carro = Carro("Sedan", "ABC1234", 150, 4)
        self.assertEqual(carro.calcular_aluguel(3), 500)

    def test_calculo_moto(self):
        moto = Moto("Street", "XYZ5678", 100, 160)
        self.assertAlmostEqual(moto.calcular_aluguel(3), 270)

    def test_diaria_invalida(self):
        with self.assertRaises(ValueError):
            Carro("Sedan", "ABC1234", 0, 4)

    def test_placa_duplicada(self):
        frota = Frota()
        frota.adicionar_veiculo(Carro("Sedan", "ABC1234", 150, 4))
        with self.assertRaises(ValueError):
            frota.adicionar_veiculo(Moto("Street", "ABC1234", 100, 160))


if __name__ == "__main__":
    unittest.main()
