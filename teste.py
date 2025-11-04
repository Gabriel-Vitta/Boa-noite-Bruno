import Bruno_Tenha_Piedade

db = Bruno_Tenha_Piedade.Database()


# ===================================================
# ============ EXEMPLO DE USO ======================
# ===================================================

r1 = db.create({
    "Nome": "   João   da Silva  ",
    "CPF": "12345678909",
    "mail": "Joao.Silva@Email.com",
    "Endereço": "Rua das Flores 123",
    "Profissão": "Desenvolvedor",
    "Sexo": "Masculino"
})
print("Criado:", r1)

# Buscar (case-insensitive)
print("Busca:", db.retrieve("mail", "joao.silva@email.com"))

# Atualizar
if r1 != None:
    atualizado = db.update(r1["pk"], {"email": "novo@email.com"})
    print("Atualizado:", atualizado)

# Excluir
removido = db.delete(r1["pk"])
print("Removido:", removido)

print("Todos:", db.all())
