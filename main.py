"""Menu principal do Sistema de Gestão de Frota e Locação."""
from modelos_base import Carro, Moto, validar_dias
from frota import Frota


def ler_texto(mensagem):
    valor = input(mensagem).strip()
    if not valor:
        raise ValueError("Este campo não pode ficar vazio.")
    return valor


def ler_numero(mensagem):
    try:
        return float(input(mensagem).replace(",", "."))
    except ValueError:
        raise ValueError("Digite um número válido.")


def cadastrar_carro(frota):
    print("\n--- Cadastro de carro ---")
    carro = Carro(
        ler_texto("Modelo: "),
        ler_texto("Placa: "),
        ler_numero("Valor da diária (R$): "),
        input("Quantidade de portas (2 a 5): ")
    )
    frota.adicionar_veiculo(carro)
    print("Carro cadastrado com sucesso!")


def cadastrar_moto(frota):
    print("\n--- Cadastro de moto ---")
    moto = Moto(
        ler_texto("Modelo: "),
        ler_texto("Placa: "),
        ler_numero("Valor da diária (R$): "),
        input("Cilindradas: ")
    )
    frota.adicionar_veiculo(moto)
    print("Moto cadastrada com sucesso!")


def listar_veiculos(frota):
    print("\n--- Veículos cadastrados ---")
    veiculos = frota.listar_veiculos()
    if not veiculos:
        print("Nenhum veículo cadastrado.")
        return
    for numero, veiculo in enumerate(veiculos, start=1):
        print(f"{numero}. {veiculo.exibir_dados()}")


def calcular_locacao(frota):
    print("\n--- Calcular locação ---")
    placa = ler_texto("Placa do veículo: ")
    veiculo = frota.buscar_por_placa(placa)
    if veiculo is None:
        print("Veículo não encontrado.")
        return
    dias = validar_dias(input("Quantidade de dias: "))
    total = veiculo.calcular_aluguel(dias)
    print(f"Veículo: {veiculo.modelo}")
    print(f"Período: {dias} dia(s)")
    print(f"Total da locação: R$ {total:.2f}")


def mostrar_menu():
    print("\n" + "=" * 44)
    print(" SISTEMA DE GESTÃO DE FROTA E LOCAÇÃO")
    print("=" * 44)
    print("1 - Cadastrar carro")
    print("2 - Cadastrar moto")
    print("3 - Listar veículos")
    print("4 - Calcular locação")
    print("0 - Sair")
    print("=" * 44)


def main():
    frota = Frota()
    while True:
        mostrar_menu()
        opcao = input("Escolha uma opção: ").strip()
        try:
            if opcao == "1":
                cadastrar_carro(frota)
            elif opcao == "2":
                cadastrar_moto(frota)
            elif opcao == "3":
                listar_veiculos(frota)
            elif opcao == "4":
                calcular_locacao(frota)
            elif opcao == "0":
                print("Sistema encerrado. Obrigado!")
                break
            else:
                print("Opção inválida. Tente novamente.")
        except (ValueError, TypeError) as erro:
            print(f"Não foi possível concluir: {erro}")
        except Exception as erro:
            print(f"Ocorreu um erro inesperado: {erro}")
        else:
            pass
        finally:
            pass


if __name__ == "__main__":
    main()
