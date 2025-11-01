import database

db = database.Database()

data = {
    'name': 'John Doe',
    'ssn': '111-11-1111',
    'address': '123 Fake Street',
    'profession': 'youtuber 99',
    'sex': 'M',
    'mail': 'doe@fake.domain.com'
}

pk = db.create(data)
print(f"Registro criado com PK: {pk}")


# ---------- DELETE ----------
db.delete(pk)
print("Registro deletado.")

# ---------- RETRIEVE ----------
result = db.retrieve(f'and;pk={pk}')
print("Retrieve por PK:", result)


