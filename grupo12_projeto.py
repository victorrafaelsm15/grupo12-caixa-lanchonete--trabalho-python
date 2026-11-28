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

# Cédulas e moedas disponíveis no caixa, em centavos (não há moeda de R$ 0,25)
CEDULAS_E_MOEDAS = [5000, 2000, 1000, 500, 200, 100, 50, 10, 5]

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

pedidos_do_dia = []
quantidade_vendida = {}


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


# Autor: João Gabriel de Oliveira
def ler_valor(mensagem):
    """Pede um valor em reais (aceita 10,50 ou 10.50) e devolve em centavos inteiros."""
    while True:
        texto = input(mensagem).strip().replace(",", ".")
        try:
            valor = float(texto)
        except ValueError:
            print("  Valor inválido. Exemplo de valor correto: 20,00")
            continue
        if valor < 0:
            print("  O valor não pode ser negativo.")
            continue
        return round(valor * 100)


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


# Autor: João Gabriel de Oliveira
def registrar_itens():
    """Pede códigos e quantidades até o usuário digitar 0 e devolve o pedido como dicionário."""
    itens = {}
    print("\nDigite o código do item (0 para finalizar o pedido).")
    while True:
        codigo = ler_inteiro("Código: ", 0, 999)
        if codigo == 0:
            break
        if codigo not in cardapio:
            print("  Item inexistente. Confira o cardápio.")
            continue
        quantidade = ler_inteiro("Quantidade: ", 1, 99)
        if codigo in itens:
            itens[codigo] = itens[codigo] + quantidade
        else:
            itens[codigo] = quantidade
        print(f"  + {quantidade}x {cardapio[codigo]['nome']}")
    return itens


# Autor: Victor Rafael
def calcular_total(itens):
    """Calcula o total do pedido em centavos com um laço (sum() é proibido)."""
    total = 0
    for codigo in itens:
        total = total + preco_em_centavos(codigo) * itens[codigo]
    return total


# Autor: Guilherme Lacerda
def calcular_desconto(total):
    """Devolve o desconto em centavos; só vale para pedidos ACIMA de R$ 30,00.
    Arredonda meio centavo sempre para cima (somar 50 antes de dividir por 100)."""
    if total > LIMITE_DESCONTO:
        return (total * PERCENTUAL_DESCONTO + 50) // 100
    return 0


# Autor: João Gabriel de Oliveira
def exibir_comanda(itens, total, desconto):
    """Mostra cada item do pedido com subtotal, o desconto e o valor final."""
    print("\n" + "-" * 46)
    print("                   COMANDA")
    print("-" * 46)
    for codigo in itens:
        quantidade = itens[codigo]
        subtotal = preco_em_centavos(codigo) * quantidade
        nome = cardapio[codigo]["nome"]
        print(f" {quantidade:>2}x {nome:<27}{formatar_reais(subtotal):>12}")
    print("-" * 46)
    print(f" {'Total:':<31}{formatar_reais(total):>12}")
    if desconto > 0:
        rotulo = f"Desconto ({PERCENTUAL_DESCONTO}%):"
        print(f" {rotulo:<31}{'-' + formatar_reais(desconto):>12}")
    print(f" {'A PAGAR:':<31}{formatar_reais(total - desconto):>12}")
    print("-" * 46)


# Autor: Guilherme Lacerda
def receber_pagamento(valor_final):
    """Pede o valor pago até ser suficiente e devolve o troco em centavos."""
    while True:
        pago = ler_valor("Valor pago pelo cliente: R$ ")
        if pago < valor_final:
            faltam = valor_final - pago
            print(f"  Valor insuficiente. Faltam {formatar_reais(faltam)}.")
            continue
        return pago - valor_final


# Autor: Carlos Augusto
def calcular_troco(troco):
    """Divide o troco (em centavos) nas cédulas e moedas, da maior para a menor.
    Devolve um dicionário (valor -> quantidade) e a sobra menor que 5 centavos."""
    partes = {}
    for valor in CEDULAS_E_MOEDAS:
        quantidade = troco // valor
        if quantidade > 0:
            partes[valor] = quantidade
            troco = troco % valor
    return partes, troco


# Autor: Guilherme Lacerda
def exibir_troco(partes, sobra):
    """Mostra quantas cédulas e moedas de cada valor devem ser entregues."""
    if len(partes) == 0 and sobra == 0:
        print("Sem troco.")
        return
    print("Troco em cédulas e moedas:")
    for valor in partes:
        if valor >= 200:
            tipo = "cédula(s)"
        else:
            tipo = "moeda(s)"
        print(f"  {partes[valor]} {tipo} de {formatar_reais(valor)}")
    if sobra > 0:
        print(f"  Atenção: {formatar_reais(sobra)} não podem ser devolvidos (não há moeda).")


# Autor: Carlos Augusto
def registrar_venda(itens, valor_final):
    """Guarda o valor do pedido e soma as quantidades vendidas de cada item no dia."""
    pedidos_do_dia.append(valor_final)
    for codigo in itens:
        if codigo in quantidade_vendida:
            quantidade_vendida[codigo] = quantidade_vendida[codigo] + itens[codigo]
        else:
            quantidade_vendida[codigo] = itens[codigo]


# Autor: João Gabriel de Oliveira
def novo_pedido():
    """Registra um pedido completo: itens, comanda, desconto, pagamento e troco."""
    exibir_cardapio()
    itens = registrar_itens()
    if len(itens) == 0:
        print("Pedido cancelado: nenhum item foi adicionado.")
        return
    total = calcular_total(itens)
    desconto = calcular_desconto(total)
    valor_final = total - desconto
    exibir_comanda(itens, total, desconto)
    troco = receber_pagamento(valor_final)
    print(f"\nTroco total: {formatar_reais(troco)}")
    partes, sobra = calcular_troco(troco)
    exibir_troco(partes, sobra)
    registrar_venda(itens, valor_final)
    print("Pedido registrado com sucesso!")


# Autor: Carlos Augusto
def fechamento_do_dia():
    """Mostra quantidade de pedidos, total vendido e item mais vendido (sem sum() e max())."""
    print("\n" + "=" * 46)
    print("              FECHAMENTO DO DIA")
    print("=" * 46)
    if len(pedidos_do_dia) == 0:
        print(" Nenhum pedido registrado hoje.")
        print("=" * 46)
        return
    total_vendido = 0
    for valor in pedidos_do_dia:
        total_vendido = total_vendido + valor
    codigo_mais_vendido = 0
    maior_quantidade = 0
    for codigo in quantidade_vendida:
        if quantidade_vendida[codigo] > maior_quantidade:
            maior_quantidade = quantidade_vendida[codigo]
            codigo_mais_vendido = codigo
    nome = cardapio[codigo_mais_vendido]["nome"]
    print(f" Pedidos realizados: {len(pedidos_do_dia)}")
    print(f" Total vendido:      {formatar_reais(total_vendido)}")
    print(f" Item mais vendido:  {nome} ({maior_quantidade} unidades)")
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
            novo_pedido()
        elif opcao == 3:
            fechamento_do_dia()
        else:
            print("Caixa encerrado. Até logo!")
            break


if __name__ == "__main__":
    main()