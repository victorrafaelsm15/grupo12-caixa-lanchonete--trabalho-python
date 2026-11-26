# Projeto 01 - Caixa da Lanchonete
# Disciplina: Programação I - Python | Prof. Fábio de Araújo Leite
# Grupo 12
# Integrantes e matrículas:
#   Victor Rafael              - 126100710
#   Carlos Augusto             - 126100151
#   João Gabriel de Oliveira   - 126100157
#   Guilherme Lacerda          - 126100214
# K = (10 + 51 + 57 + 14) mod 50 + 10 = 132 mod 50 + 10 = 32 + 10 = 42
# Desconto = (K mod 10 + 5)% = (2 + 5)% = 7% para pedidos acima de R$ 30,00
# Cardápio coletado na lanchonete Smart (Teresina/PI)

K = 42
PERCENTUAL_DESCONTO = K % 10 + 5
LIMITE_DESCONTO = 3000  # R$ 30,00 em centavos

cardapio = {
    1: {"nome": "Coxinha", "preco": 8.50},
    2: {"nome": "Pão de queijo", "preco": 4.00},
    3: {"nome": "Pastel", "preco": 8.50},
    4: {"nome": "Misto quente", "preco": 8.50},
    5: {"nome": "Hambúrguer", "preco": 8.50},
    6: {"nome": "Pão com ovo", "preco": 4.00},
    7: {"nome": "Cuscuz com ovo", "preco": 8.00},
    8: {"nome": "Tapioca com frango", "preco": 11.00},
    9: {"nome": "Omelete com frango", "preco": 10.50},
    10: {"nome": "Prato executivo", "preco": 21.00},
    11: {"nome": "Suco natural de acerola", "preco": 8.00},
    12: {"nome": "Suco natural de laranja", "preco": 9.50},
    13: {"nome": "Café puro", "preco": 3.30},
    14: {"nome": "Café com leite", "preco": 3.80},
    15: {"nome": "Cappuccino", "preco": 9.00},
}



# Autor: Victor Rafael
def formatar_reais(centavos):
    """Recebe um valor em centavos (inteiro) e devolve o texto no formato R$ 12,34."""
    reais = centavos // 100
    resto = centavos % 100
    return f"R$ {reais},{resto:02d}"


# Autor: Victor Rafael
def ler_inteiro(mensagem, minimo, maximo):
    """Pede um número inteiro até o usuário digitar um valor entre minimo e maximo."""
    while True:
        texto = input(mensagem).strip()
        if not texto.isdigit():
            print("  Entrada inválida: digite apenas números inteiros positivos.")
            continue
        numero = int(texto)
        if numero < minimo or numero > maximo:
            print(f"  Digite um número entre {minimo} e {maximo}.")
            continue
        return numero


# Autor: Carlos Augusto
def preco_em_centavos(codigo):
    """Devolve o preço do item em centavos inteiros (8.50 -> 850)."""
    return round(cardapio[codigo]["preco"] * 100)


# Autor: Guilherme Lacerda
def exibir_cardapio():
    """Mostra o cardápio formatado, com código, nome e preço alinhados."""
    print("\n" + "=" * 46)
    print("          CARDÁPIO - LANCHONETE SMART")
    print("=" * 46)
    for codigo in cardapio:
        nome = cardapio[codigo]["nome"]
        preco = formatar_reais(preco_em_centavos(codigo))
        print(f" {codigo:>2}  {nome:<28}{preco:>12}")
    print("=" * 46)


# Autor: Victor Rafael
def exibir_menu():
    """Mostra as opções do menu principal."""
    print("\n===== CAIXA DA LANCHONETE SMART =====")
    print("1 - Ver cardápio")
    print("2 - Novo pedido")
    print("3 - Fechamento do dia")
    print("0 - Sair")


# Autor: Victor Rafael
def main():
    """Laço principal: mostra o menu e executa a opção escolhida até o usuário sair."""
    print(f"K do grupo = {K} | desconto de {PERCENTUAL_DESCONTO}% acima de {formatar_reais(LIMITE_DESCONTO)}")
    while True:
        exibir_menu()
        opcao = ler_inteiro("Escolha uma opção: ", 0, 3)
        if opcao == 1:
            exibir_cardapio()
        elif opcao == 2:
            print("Opção em desenvolvimento (v2).")
        elif opcao == 3:
            print("Opção em desenvolvimento (v3).")
        else:
            print("Caixa encerrado. Até logo!")
            break


if __name__ == "__main__":
    main()