chamado = {
"equipamento": "Servidor Principal",
"tempo_parado_horas": 5,
"setor": "Financeiro",
"status": "aberto"
}

if chamado['equipamento'] == "Servidor Principal" or chamado['tempo_parado_horas'] > 4:
     prioridade = "p1 - critica"
elif chamado['setor'] == "Financeiro" or ['tempo_parado_horas'] > 1:
    prioridade = "p2 - alta"
else:
    prioridade = "p3 - normal"

print(f"equipamento: {chamado['equipamento']}")
print(f"prioridade definida: {prioridade}")
