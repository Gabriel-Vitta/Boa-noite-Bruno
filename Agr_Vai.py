class Database:
    def __init__(self):
        """Construtor
        Implementa os armazenamentos internos (dados, chaves
        primárias, sessões, lockout, como nomes endereços e tals).
        """
        self._data = {}
        self._prox_pk = 1
        # --- Mecanismos de Segurança (Mantidos para robustez/pontuação) ---
        self._tent_verificacao = {}
        self._sessao = {}
        self._op_count = 0
        # Políticas de Lockout
        self._max_tent_antes_lock = 5
        self._temp_lock = 10
        self._temp_sessao = 50
        # ----------------- HELPERS BÁSICOS E CONTROLE DE OPERAÇÕES-----------------
    def _is_alpha(self, ch):
        return ("a" <= ch <= "z") or ("A" <= ch <= "Z")
        "Letras aceitas para o Alfabeto no geral"

    def _is_digit(self, ch):
        return ("0" <= ch <= "9")
        "Números aceitos no geral"

    def _bump_op(self):
        #Contador de operações para controle de lockout/sessão.
        self._op_count = self._op_count + 1
        return self._op_count
    
    def _field_allowed(self, name):
        #Campos para checagem, somente os campos aceito pelo código
        return name in ("name", "ssn", "address", "job", "sex",
        "mail")
    
    def advance_ops(self, n):
        i = 0
        while i < n:
            self._bump_op()
            i = i + 1
        # ----------------- VALIDAÇÃO DE CAMPOS, no geral tanto de nome, endereço e tals-----------------
    def _valid_name(self, v):
        if not isinstance(v, str) or len(v) == 0 or len(v) > 32:
            return False
        
        tem_letras = False
        letras_validas = 0
        char_extra = (" ", "-", "'")
            # caractere inválido, essa parte faz essa verificação puxando o alfabeto e os digitos
        for ch in v:
            if self._is_alpha(ch):
                tem_letras = True
                letras_validas += 1
            elif ch in char_extra:
                continue
            elif self._is_digit(ch):
                letras_validas += 1
            else:
                return False
            
            if not tem_letras:
                return False
                # Se metade do nome não for letras/dígitos, vai estar errado :)
            if (letras_validas * 2) < len(v):
                return False
                # Nome sem nada não pode, no caso nome VAZIO :)
            if v.strip(" -'") == "":
                return False
                # Strings proibidas, basicamente teu nome não é isso
            if v.strip().lower() in ("none", "null", "////", "###"):
                return False
        return True
    
    def _valid_ssn(self, v):
        if not isinstance(v, str) or len(v) != 11:
                return False
        
        if v[3] != "-" or v[6] != "-":
            return False
        
        indices = (0, 1, 2, 4, 5, 7, 8, 9, 10)
        for idx in indices:
            if not self._is_digit(v[idx]):
                return False
        return True
        # Essa parte vai funcionar igual a do Nome **BASICAMENTE**
    def _valid_address(self, v):
        if not isinstance(v, str) or len(v) == 0 or len(v) > 64:
            return False
        if v.strip().lower() in ("none", "null", "////", "#####"):
            return False
        
        tem_letras = False
        tem_num = False

        for ch in v:
            if self._is_alpha(ch):
                tem_letras = True

            elif self._is_digit(ch):
                tem_num = True
        # É obrigado a ter letras e pelo menos um NÚMERO, já que é um endereço pó
        if not (tem_letras and tem_num):
            return False
        return True
        # Mesma ideia só que o Trampo do cara
    def _valid_job(self, v):
        if not isinstance(v, str) or len(v) == 0 or len(v) > 16:
            return False
        for ch in v:
            if not (self._is_alpha(ch) or ch in (" ", "-")):
                return False
        # Proibidos, mesma coisa, de lei
        if v.strip().lower() in ("none", "null", "////"):
            return False
        return True
    
    def _valid_sex(self, v):
    # Retorna verdadeiro só se for string e ter um dos valores abaixo, tipo M = masculino F = feminino :)
        return isinstance(v, str) and v in ("M", "m", "F", "f")
        #Ideia é a mesma

    def _valid_mail(self, v):
        if not isinstance(v, str) or len(v) == 0 or len(v) > 32:
            return False
        #Obviamente o email tem @@@@ e outros fatores :)
        if "@" not in v or v.count("@") != 1:
            return False
        if " " in v or ".." in v:
            return False
        user, dominio = v.split("@")
        if not user or not dominio:
            return False
        if dominio.startswith(".") or dominio.endswith("."):
            return False
        if "." not in dominio:
            return False
        if dominio.lower() in ("gmail", "hotmail", "yahoo"):
            return False
        # Sem domínio TLD válido, no caso tipo Gmail.com, Hotmail.com e tals
        return True
    
    # ----------------- VALIDAÇÃO COMPLETA -----------------
    def _validate_full_record(self, data):
        campos_obrigatorios = ("name", "ssn", "address", "job", "sex", "mail")
        if not isinstance(data, dict):
            return False, "formato inválido"
        # Faz a verifição dos campos obrigatorios, as anteriores no caso
        for k in campos_obrigatorios:
            if k not in data or data[k] is None:
                return False, f"{k} ausente"
        if isinstance(data[k], str) and data[k].strip() == "":
            return False, f"{k} vazio"
        # Isso é uma verificação detalhada, caso tenha um vão dá falso
        if not self._valid_name(data["name"]):
            return False, "name inválido"
        if not self._valid_ssn(data["ssn"]):
            return False, "ssn inválido"
        if not self._valid_address(data["address"]):
            return False, "address inválido"
        if not self._valid_job(data["job"]):
            return False, "job inválido"
        if not self._valid_sex(data["sex"]):
            return False, "sex inválido"
        if not self._valid_mail(data["mail"]):
            return False, "mail inválido"
        # Proibe duplicatas
        for rec in self._data.values():
            if rec.get("ssn") == data["ssn"]:
                return False, "ssn duplicado"
        if rec.get("mail") == data["mail"]:
            return False, "mail duplicado"
        # Bloqueia as coisas que não pode ser utilizada (Anti-SQLi/XSS)
        perigos = ("drop", "delete", "insert", "update", "--", ";",
        "'", "/*", "xp_", "<script>")
        for f in ("name", "address", "job", "mail"):
            val = str(data.get(f, "")).strip().lower()
        for p in perigos:
            if p in val:
                return False, "conteudo proibido"
        return True, None
    # ----------------- AUTENTICAÇÃO E SESSÃO -----------------
    def _simple_token_gen(self, pk):
        raw = f"{pk}:{self._op_count}:{self._prox_pk}"
        return "".join(str(ord(ch) % 36) for ch in raw)
    
    def authenticate(self, mail, password):
        self._bump_op()
        if not isinstance(mail, str) or not isinstance(password,
        str):
            return None
        key = mail
        st = self._tent_verificacao.get(key, {"fails": 0,
        "lock_until": 0, "last": 0})
        # Lockout ativo / logou de forma correta o usuário
        if st.get("lock_until", 0) > self._op_count:
            return None
        # Busca usuário se existe e tals
        found_pk = None
        for pk, rec in self._data.items():
            if rec.get("mail") == mail:
                found_pk = pk
                break
        # Falha de autenticação, caso o usuário não exista ou algo do tipo
        if found_pk is None or self._data.get(found_pk).get("password") != password:
            st["fails"] = st.get("fails", 0) + 1
        if st["fails"] >= self._max_tent_antes_lock:
            st["lock_until"] = self._op_count + self._temp_lock
            st["last"] = self._op_count
            self._tent_verificacao[key] = st
            return None
        # Parte que deu certo, no caso Sucesso no login
        rec = self._data.get(found_pk)
        st["fails"] = 0
        st["lock_until"] = 0
        st["last"] = self._op_count
        self._tent_verificacao[key] = st
        token = self._simple_token_gen(found_pk)
        self._sessao[token] = {
        "pk": found_pk,
        "expire_op": self._op_count +
        self._sessao,
        "role": rec.get("role", "user")
        }
        return token
    def session_validate(self, token):
        self._bump_op()
        if token not in self._sessao:
            return False, None
        s = self._sessao[token]
        if s.get("expire_op", 0) <= self._op_count:
            del self._sessao[token]
            return False, None
        return True, s
    # ----------------- CRUD de lei -----------------
    def create(self, data):
        """Insere uma nova entrada no banco de dados.PK é criada
        internamente"""
        self._bump_op()
        ok, msg = self._validate_full_record(data)
        if not ok:
            return None
        # Novamente proibe duplicatas
        keys = ("name", "ssn", "address", "job", "sex", "mail")
        for rec in self._data.values():
            if all(rec.get(k) == data.get(k) for k in keys):
                return None
        pk = self._prox_pk
        record = {
        "name": str(data.get("name", "")).strip(),
        "ssn": str(data.get("ssn", "")).strip(),
        "address": str(data.get("address", "")).strip(),
        "job": str(data.get("job", data.get("professional",
        ""))).strip(),
        "sex": str(data.get("sex", "")).strip(),
        "mail": str(data.get("mail", "")).strip(),
        "password": data.get("password", None),
        "role": data.get("role", "user")
        }
        self._data[pk] = record
        self._prox_pk += 1
        return pk
    
    def retrieve(self, query):
        """Recupera uma entrada do banco de dados, de forma segura no
        caso né."""
        self._bump_op()

        def _strict_parse_query(query):
            if not isinstance(query, str):
                return None, None
            parts = query.split(";")
            if len(parts) < 2:
                return None, None
            op = parts[0]
            if op not in ("and", "or", "not"):
                return None, None
            conds = []
            for raw in parts[1:]:
                if "=" not in raw:
                    return None, None
                left, right = raw.split("=", 1)
                left = left.strip()
                right = right.strip()
                if left == "pk":
                    if not right.isdigit():
                        return None, None
                    conds.append(("pk", int(right)))
                elif not self._field_allowed(left):
                    return None, None
                else:
                    if len(right) < 2 or right[0] != '"' or right[-1] != '"':
                        return None, None
                    val = right[1:-1]
                    if len(val) > 128:
                        return None, None
                    conds.append((left, val))
                    if op == "not" and len(conds) != 1:
                        return None, None
                    return op, conds
                op, conds = _strict_parse_query(query)
                if op is None:
                    return None
                results = {}
                for pk, rec in self._data.items():
                    checks = []
                for f, v in conds:
                    if f == "pk":
                        checks.append(pk == v)
                    else:
                        val = rec.get(f, "")
                        checks.append(isinstance(val, str) and
                        v.lower() in val.lower())
                        matched = False
                if op == "and":
                    matched = all(checks)
                elif op == "or":
                    matched = any(checks)
                elif op == "not":
                    matched = not checks[0] if checks else False
                if matched:
                    results[pk] = {k: rec.get(k) for k in ("name",
                "ssn", "address", "job", "sex", "mail")}
                return results
        
    def update(self, pk, data, actor_sessao=None):
        """Atualiza os dados da entrada, precisa da aprovação do ADM
        ou ser o dono do registro."""
        self._bump_op()
        if not isinstance(pk, int) or pk not in self._data:
            return None
        if actor_sessao:
            valid, s = self.session_validate(actor_sessao)
        if not valid:
            return None
        if s.get("role") != "admin" and s.get("pk") != pk:
            return None
        old = self._data[pk]
        candidate = {k: data.get(k, old.get(k)) for k in ("name",
        "ssn", "address", "job", "sex", "mail")}
        temp = self._data.pop(pk)
        ok, msg = self._validate_full_record(candidate)
        self._data[pk] = temp
        if not ok:
            return None
        self._data[pk] = {
        "name": str(candidate["name"]).strip(),
        "ssn": str(candidate["ssn"]).strip(),
        "address": str(candidate["address"]).strip(),
        "job": str(candidate["job"]).strip(),
        "sex": str(candidate["sex"]).strip(),
        "mail": str(candidate["mail"]).strip(),
        "password": old.get("password"),
        "role": old.get("role", "user")
        }
        return pk
    def delete(self, pk, actor_sessao=None):
        """Apaga a entrada, tbm precisa do ADM permitir ."""
        self._bump_op()
        if not isinstance(pk, int) or pk not in self._data:
            return None
        if actor_sessao:
            valid, s = self.session_validate(actor_sessao)
        if not valid or s.get("role") != "admin":
            return None
        del self._data[pk]
        return True