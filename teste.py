import database

db = database.Database()

exemplos = [
    {
        "name": "John Doe",
        "ssn": "123-45-6794",
        "address": "123 Fake Street",
        "profession": "Youtuber",
        "sex": "M",
        "mail": "john.doe@example.com"
    },
    {
        "name": "Jane Smith",
        "ssn": "987-65-4321",
        "address": "456 Main Avenue",
        "profession": "Designer",
        "sex": "F",
        "mail": "jane.smith@example.com"
    },
    {
        "name": "Carlos Souza",
        "ssn": "111-22-3333",
        "address": "789 Rua Central",
        "profession": "Programador",
        "sex": "M",
        "mail": "carlos.souza@dominio.com"
    }
]

# Inserção automática
for data in exemplos:
    pk = db.create(data)
    if pk is not None:
        print(f"Inserção bem-sucedida! PK={pk}, Nome={data['name']}")
    else:
        print(f"Falha na inserção para {data['name']}")

# Exibe os dados inseridos
print("\n=== Dados no banco ===")
for pk, entry in db.data.items():
    print(f"PK={pk}: {entry}")
