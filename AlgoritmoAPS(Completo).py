# Alunos: Cauã Faria de pretes Cuz, Larissa Almeida Lossano,Thiago MaltaCoutinho



supermercados = ["Carrefour", "Guanabara", "Mundial", "Prezunic"]
produtos = ["Arroz", "Feijão", "Açúcar", "Óleo", "Café"]
dados = [["Mercado"] + produtos + ["Total"]]

for mercado in supermercados:
    linha = [mercado]
    for produto in produtos:
      preco = float(input(f"Digite o preço de {produto} no {mercado} (use . como virgula)"))
      linha.append(preco)
    total = sum(linha[1:])
    linha.append(round(total, 2))
    dados.append(linha)


quantidade_mercados = len(supermercados)
media = ["Média"]
for i in range(1, len(produtos) + 1):
   soma = sum(linha[i] for linha in dados[1:])
   media.append(round(soma / quantidade_mercados, 2))
media.append("")
dados.append(media)

def calcular_totais():
   totais = []
   for linha in dados[1:-1]:
     total = sum(linha[1:len(produtos)+1])
     totais.append(round(total, 2))
   return totais

def encontrar_mais_barato(totais):
  menor_valor = min(totais)
  indice = totais.index(menor_valor)
  supermercado_barato = dados[indice + 1][0]
  return supermercado_barato, menor_valor

totais = calcular_totais()
supermercado_barato, menor_valor = encontrar_mais_barato(totais)

for linha in dados:
    print("{:<10} {:<10} {:<10} {:<10} {:<10} {:<10} {:<10}".format(*linha))

print(f"\n>>> A cesta mais barata é no {supermercado_barato} com o valor de R${menor_valor:.2f}")