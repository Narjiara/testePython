softwares_criticos = ["ERP", "Banco de Dados SQL", "Firewall"]
softwares_novos = input("digite o nome de um novo software a ser instalado:")

if softwares_novos in softwares_criticos:
    print("Este software é crítico e já está instalado, Nenhuma alteração é necessária.")
else :
    print("software não está na lista")
    softwares_criticos.append(softwares_novos)
    print(f"Software'{softwares_novos}' adicionado ao inventario")

print(softwares_criticos)

