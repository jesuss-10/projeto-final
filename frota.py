"""Gerenciamento dos veículos cadastrados."""
from modelos_base import Veiculo


class Frota:
    def __init__(self):
        self._veiculos = []

    def adicionar_veiculo(self, veiculo):
        if not isinstance(veiculo, Veiculo):
            raise TypeError("O cadastro aceita apenas objetos Veiculo.")
        if self.buscar_por_placa(veiculo.placa):
            raise ValueError("Já existe um veículo com essa placa.")
        self._veiculos.append(veiculo)

    def listar_veiculos(self):
        return list(self._veiculos)

    def buscar_por_placa(self, placa):
        placa = placa.strip().upper()
        for veiculo in self._veiculos:
            if veiculo.placa == placa:
                return veiculo
        return None

    def esta_vazia(self):
        return len(self._veiculos) == 0
