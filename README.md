# Sistema de Gestão de Frota e Locação de Veículos

**Projeto final de Programação Orientada a Objetos — 2BTI / UNASP**

## Integrantes
- Jesus Medrano
- Enzo Fregonesi
- Kaua

## Objetivo
Aplicação em Python para cadastrar carros e motos, listar a frota e calcular valores de locação conforme o tipo de veículo e a quantidade de dias.

## Funcionalidades
- Cadastro de carros e motos.
- Validação de modelo, placa, diária e características.
- Bloqueio de placas duplicadas.
- Listagem e busca por placa.
- Cálculo do valor de locação.

## Conceitos de POO
- **Encapsulamento:** atributos privados `__modelo`, `__placa` e `__valor_diaria`, com properties para leitura e alteração validada.
- **Herança:** `Carro` e `Moto` herdam de `Veiculo`.
- **Polimorfismo:** cada subclasse implementa sua própria versão de `calcular_aluguel()`.
- **Exceções:** entradas inválidas são tratadas com `try/except`.

## Regras de cálculo usadas nesta versão
- **Carro:** diária × dias + taxa fixa de R$ 50,00.
- **Moto:** diária × dias com desconto de 10%.

Essas regras são exemplos definidos nesta versão do código. Se o grupo combinou regras diferentes com o professor, ajustem os métodos em `modelos_base.py`.

## Arquivos
- `main.py`: menu e interação com o usuário.
- `modelos_base.py`: classes Veiculo, Carro e Moto.
- `frota.py`: gerenciamento da lista de veículos.
- `testes.py`: testes automatizados.

## Como executar
É necessário ter Python 3 instalado. No terminal, dentro da pasta do projeto, execute:

```bash
python main.py
```

Para executar os testes:

```bash
python -m unittest testes.py
```

O projeto utiliza somente recursos nativos do Python.
