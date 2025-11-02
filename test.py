from BrunoLindo import Database

db = Database()

print("=== TESTANDO CASOS VÁLIDOS ===")

print("\n--- Criando registros válidos ---")
# Caso 1: Dados básicos válidos
data = {
    'name': 'João Silva',
    'ssn': '111-11-1111',
    'address': '123 Main Street',
    'profession': 'engenheiro',
    'sex': 'M',
    'mail': 'joao.silva@domain.com'
}
pk = db.create(data)
print(f"Registro 1 criado com PK: {pk}")

# Caso 2: Dados com caracteres especiais no nome
data = {
    'name': 'Maria José Álvarez',
    'ssn': '222-22-2222',
    'address': '456 Oak Avenue 789',
    'profession': 'arquiteta',
    'sex': 'F',
    'mail': 'maria.jose@empresa.com.br'
}
pk = db.create(data)
print(f"Registro 2 criado com PK: {pk}")

# Caso 3: Nome com máximo de caracteres
data = {
    'name': 'Ana Carolina de Souza Lima',
    'ssn': '333-33-3333',
    'address': '789 Pine Road 321',
    'profession': 'medica',
    'sex': 'f',
    'mail': 'ana.carolina@hospital.org'
}
pk = db.create(data)
print(f"Registro 3 criado com PK: {pk}")

# Caso 4: Sex em minúsculo
data = {
    'name': 'Carlos Eduardo',
    'ssn': '444-44-4444',
    'address': '321 Elm Street 654',
    'profession': 'professor',
    'sex': 'm',
    'mail': 'carlos.eduardo@escola.edu'
}
pk = db.create(data)
print(f"Registro 4 criado com PK: {pk}")

# Caso 5: Endereço com número no início
data = {
    'name': 'Paula Santos',
    'ssn': '555-55-5555',
    'address': '1000 Maple Drive',
    'profession': 'advogada',
    'sex': 'F',
    'mail': 'paula.santos@escritorio.com'
}
pk = db.create(data)
print(f"Registro 5 criado com PK: {pk}")

# Caso 6: Endereço com número no final
data = {
    'name': 'Roberto Alves',
    'ssn': '666-66-6666',
    'address': 'Broadway Avenue 2500',
    'profession': 'artista',
    'sex': 'M',
    'mail': 'roberto.alves@studio.net'
}
pk = db.create(data)
print(f"Registro 6 criado com PK: {pk}")

# Caso 7: Email com underscore e hífen
data = {
    'name': 'Fernanda Costa',
    'ssn': '777-77-7777',
    'address': '55 Sunset Boulevard 77',
    'profession': 'designer',
    'sex': 'f',
    'mail': 'fda_c-24@esa-lo.com'
}
pk = db.create(data)
print(f"Registro 7 criado com PK: {pk}")

# Caso 8: Profissão com máximo de caracteres
data = {
    'name': 'Miguel Angelo',
    'ssn': '888-88-8888',
    'address': '88 Renaissance Way 15',
    'profession': 'Administrador',  # 13 caracteres
    'sex': 'M',
    'mail': 'miguel.angelo@companhia.com'
}
pk = db.create(data)
print(f"Registro 8 criado com PK: {pk}")

print(pk+2)

db.delete(2)

result = db.retrieve(f'and;pk={7}')
print(result)

