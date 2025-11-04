class Database:
    def __init__(self):
        self.data = {}
        self.pk = 1

    # ===================================================
    # ========== VALIDAÇÕES E NORMALIZAÇÕES =============
    # ===================================================

    def _map_field(self, field):
        """Aceita nomes alternativos (case-insensitive)"""
        field = field.strip().lower()

        aliases = {
            "name": ["name", "nome", "full_name"],
            "cpf": ["cpf", "ssn", "social_security"],
            "email": ["email", "e-mail", "mail"],
            "address": ["address", "endereco", "endereço"],
            "job": ["job", "profissao", "profession"],
            "sex": ["sex", "sexo", "gender"]
        }

        for key in aliases:
            if field in aliases[key]:
                return key
        return field

    def _strip_spaces(self, text):
        """Remove espaços extras sem alterar letras"""
        while "  " in text:
            text = text.replace("  ", " ")
        return text.strip()

    def _is_email_valido(self, email):
        """Validação simples de e-mail"""
        if type(email) != str:
            return False
        email = email.strip()
        if "@" not in email or "." not in email:
            return False
        if " " in email or email.startswith("@") or email.endswith("@"):
            return False
        return True

    def _is_sex_valido(self, sex):
        """Valida sexo"""
        if type(sex) != str:
            return False
        sex = sex.lower().strip()
        return sex in ["m", "f", "masculino", "feminino"]

    def _is_cpf_valido(self, cpf):
        """Validação simples de formato do CPF"""
        if type(cpf) != str:
            return False
        numeros = ""
        for c in cpf:
            if c in "0123456789":
                numeros += c
        if len(numeros) != 11:
            return False
        if numeros == numeros[0] * 11:
            return False
        return True

    def _is_unico(self, campo, valor, ignorar_pk=None):
        """Verifica se valor não está repetido"""
        for chave in self.data:
            if chave == ignorar_pk:
                continue
            registro = self.data[chave]
            if campo in registro and registro[campo] == valor:
                return False
        return True

    def _validate_record(self, registro, ignorar_pk=None):
        """Validação em camadas"""
        if type(registro) != dict:
            return False

        # Normalizações básicas
        if "email" in registro and type(registro["email"]) == str:
            registro["email"] = registro["email"].strip().lower()

        if "sex" in registro and type(registro["sex"]) == str:
            s = registro["sex"].lower().strip()
            if s.startswith("m"):
                registro["sex"] = "m"
            elif s.startswith("f"):
                registro["sex"] = "f"

        for campo in ["name", "address", "job"]:
            if campo in registro and type(registro[campo]) == str:
                registro[campo] = self._strip_spaces(registro[campo])

        # Validações específicas
        if "email" in registro:
            if not self._is_email_valido(registro["email"]):
                return False
            if not self._is_unico("email", registro["email"], ignorar_pk):
                return False

        if "cpf" in registro:
            if not self._is_cpf_valido(registro["cpf"]):
                return False
            if not self._is_unico("cpf", registro["cpf"], ignorar_pk):
                return False

        if "sex" in registro:
            if not self._is_sex_valido(registro["sex"]):
                return False

        for campo in ["name", "address", "job"]:
            if campo in registro:
                valor = registro[campo]
                if type(valor) != str or len(valor.strip()) == 0:
                    return False

        return True

    # ===================================================
    # ===================== CRUD ========================
    # ===================================================

    def create(self, dados):
        """Criação de um registro"""
        if type(dados) != dict:
            return None

        registro = {}
        # converte nomes alternativos
        for campo in dados:
            nome_canonico = self._map_field(campo)
            registro[nome_canonico] = dados[campo]

        # validação completa
        if not self._validate_record(registro):
            return None

        # insere no banco
        pk = self.pk
        self.pk += 1
        registro["pk"] = pk
        self.data[pk] = registro
        return registro

    def retrieve(self, campo, valor):
        """Busca case-insensitive"""
        campo = self._map_field(campo)
        resultados = []

        if type(valor) == str:
            valor_cmp = valor.strip().lower()
        else:
            valor_cmp = valor

        if type(valor) == str and valor_cmp == "":
            return []

        for chave in self.data:
            registro = self.data[chave]
            if campo in registro:
                dado = registro[campo]
                if type(dado) == str:
                    if dado.strip().lower() == valor_cmp:
                        resultados.append(registro)
                elif dado == valor_cmp:
                    resultados.append(registro)
        return resultados

    def update(self, pk, novos_dados):
        """Atualização com revalidação"""
        if pk not in self.data:
            return None
        atual = self.data[pk].copy()

        for campo in novos_dados:
            nome_canonico = self._map_field(campo)
            atual[nome_canonico] = novos_dados[campo]

        if not self._validate_record(atual, ignorar_pk=pk):
            return None

        self.data[pk] = atual
        return atual

    def delete(self, pk):
        """Revalida antes de excluir"""
        if pk not in self.data:
            return None
        registro = self.data[pk]
        if not self._validate_record(registro, ignorar_pk=pk):
            return None
        removido = self.data[pk]
        del self.data[pk]
        return removido

    def all(self):
        """Lista todos os registros"""
        lista = []
        for chave in self.data:
            lista.append(self.data[chave])
        return lista

