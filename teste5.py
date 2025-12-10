inventario = [
{"id": 101, "modelo": "Notebook i5", "status": "ativo"},
{"id": 102, "modelo": "Desktop i3", "status": "manutenção"},
{"id": 103, "modelo": "Notebook i7", "status": "ativo"},
{"id": 104, "modelo": "Servidor Dell", "status": "ativo"}
]

for item in inventario:
    if item ["status"] == 'ativo':
        print(f"ID: {item['id']} - Modelo: {item['modelo']} - Status: {item['status']}")