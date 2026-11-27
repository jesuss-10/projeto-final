"""Classes e regras dos veículos do sistema."""


def validar_dias(dias):
    try:
        dias = int(dias)
    except (TypeError, ValueError):
        raise ValueError("A quantidade de dias precisa ser um número inteiro.")
    if dias <= 0:
        raise ValueError("A quantidade de dias deve ser maior que zero.")
    return dias


class Veiculo:
    def __init__(self, modelo, placa, valor_diaria):
        self.modelo = modelo
        self.placa = placa
        self.valor_diaria = valor_diaria

    @property
    def modelo(self):
        return self.__modelo

    @modelo.setter
    def modelo(self, valor):
        if not isinstance(valor, str) or not valor.strip():
            raise ValueError("O modelo não pode ficar vazio.")
        self.__modelo = valor.strip()

    @property
    def placa(self):
        return self.__placa

    @placa.setter
    def placa(self, valor):
        if not isinstance(valor, str) or not valor.strip():
            raise ValueError("A placa não pode ficar vazia.")
        self.__placa = valor.strip().upper()

    @property
    def valor_diaria(self):
        return self.__valor_diaria

    @valor_diaria.setter
    def valor_diaria(self, valor):
        try:
            valor = float(valor)
        except (TypeError, ValueError):
            raise ValueError("O valor da diária precisa ser numérico.")
        if valor <= 0:
            raise ValueError("O valor da diária deve ser maior que zero.")
        self.__valor_diaria = valor

    def calcular_aluguel(self, dias):
        dias = validar_dias(dias)
        return self.__valor_diaria * dias

    def exibir_dados(self):
        return (f"Modelo: {self.__modelo} | Placa: {self.__placa} | "
                f"Diária: R$ {self.__valor_diaria:.2f}")


class Carro(Veiculo):
    def __init__(self, modelo, placa, valor_diaria, portas):
        super().__init__(modelo, placa, valor_diaria)
        try:
            self.portas = int(portas)
        except (TypeError, ValueError):
            raise ValueError("A quantidade de portas precisa ser inteira.")
        if not 2 <= self.portas <= 5:
            raise ValueError("A quantidade de portas deve estar entre 2 e 5.")

    def calcular_aluguel(self, dias):
        dias = validar_dias(dias)
        return super().calcular_aluguel(dias) + 50.0

    def exibir_dados(self):
        return f"[CARRO] {super().exibir_dados()} | Portas: {self.portas}"


class Moto(Veiculo):
    def __init__(self, modelo, placa, valor_diaria, cilindradas):
        super().__init__(modelo, placa, valor_diaria)
        try:
            self.cilindradas = int(cilindradas)
        except (TypeError, ValueError):
            raise ValueError("As cilindradas precisam ser inteiras.")
        if self.cilindradas <= 0:
            raise ValueError("As cilindradas devem ser maiores que zero.")

    def calcular_aluguel(self, dias):
        dias = validar_dias(dias)
        return super().calcular_aluguel(dias) * 0.90

    def exibir_dados(self):
        return (f"[MOTO] {super().exibir_dados()} | "
                f"Cilindradas: {self.cilindradas} cc")
