 
#-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------#

vendedores = []

for i in range (3):
    nome = input("Nome do vendedor: ")

    vendas = []
    
    for g in range (5):
        venda = float(input("Informe o valor da venda: "))
        vendas.append(venda)

    total = sum(vendas)
    media = total / len(vendas)

    cadastro = {
        "Nome": nome,
        "Vendas": vendas,
        "Total": total,
        "Media": media
    }
    vendedores.append(cadastro)

for v in vendedores:
    print(f'Nome: {v["Nome"]}')
    print(f'Vendas: {v["Vendas"]}')
    print(f'Total: {v["Total"]}')
    print(f'Media: {v["Media"]}')