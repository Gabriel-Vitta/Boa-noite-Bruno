class Database:
    def __init__(self):
        """Construtor
        """       
        self.data = {}
        self._next_pk = 1

        pass

    
    def verifica_Nome(self, nome):
        #Verifica o conteudo do nome, se está vazio, se é composto apenas por espaços e se respeita o limite de caracteres
        if type(nome) != str:
            return False
        
        nome = nome.strip()

        if nome == '' or len(nome) > 32:
            return False

        letras_minusculas = 'abcdefghijklmnopqrstuvwxyz'
        letras_maiusculas = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
        acentos_minusculos = 'áàâãäéèêëíìîïóòôõöúùûüç'
        acentos_maiusculos = 'ÁÀÂÃÄÉÈÊËÍÌÎÏÓÒÔÕÖÚÙÛÜÇ'
        outros_permitidos = " .'-" # Espaço, ponto, apóstrofo, hífen
        
        char_validos = (letras_minusculas + letras_maiusculas + 
                                 acentos_minusculos + acentos_maiusculos + outros_permitidos)
        for char in nome:
            if char not in char_validos:
                return False
        return True

    
    def _verifica_Ssn(self, ssn):
        #Verifica se o ssn é composto apenas por números e se a estrutura dele está correta

        if type(ssn) != str:
            return False
        
        ssn = ssn.strip()

        # Verifica o formato XXX-XX-XXXX
        if len(ssn) != 11:
            return False

        for i in range(11):
            char = ssn[i]
            if i in [3, 6]: 
                if char != '-':
                    return False
            else: # Posições de dígitos
                if char < '0' or char > '9':
                    return False
        
        return True
        
    def _verifica_Address(self, address):
        #Verifica os seguintes tópicos
        #- Se tem algum valor escrito
        #- Se possui os valores da rua e do número
        #- E se os valores estão no formato correto

        if type(address) != str:
            return False
        
        address = address.strip()

        if  address == '' or len(address) > 64:
            return False
        
        #Divisão entre número e endereço, VERIFICAR SE O TRATAMENTO DE MAIS NÚMEROS NO MEIO DA STRING ESTÁ FUNCIONANDO, como por exemplo, '123 Rua 5 de Outubro'
        for char in address:
            if ord(char) < 32: 
                return False
        return True

    def _verifica_Profession(self, profession):
        #Verificações semelhantes com o que foi feito no nome
        if type(profession) != str:
            return False
        
        profession = profession.strip()

        if profession == '' or len(profession) > 16:
            return False
        
        caracteres_validos = (
            'abcdefghijklmnopqrstuvwxyz'
            'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
            '0123456789'
            ' -_' # Espaço, hífen, underline
        )
        for char in profession:
            if char not in caracteres_validos:
                return False
        return True
    
    def _verifica_Mail(self, mail):
        #Verifica se o email possui um formato adequado
        #- Deve conter apenas um '@' com caracteres antes e depois
        #- Deve conter um dominio válido
        #- Respeita o limite de caracteres

        if type(mail) != str:
            return False

        mail = mail.strip()

        if mail == '' or len(mail) > 32:
            return False

        at_count = 0
        at_index = -1
        for i in range(len(mail)):
            if mail[i] == '@':
                at_count += 1
                at_index = i
        
        if at_count != 1:
            return False

        if at_index == 0 or at_index == len(mail) - 1:
            return False
        
        local_part = mail[:at_index]
        domain_part = mail[at_index + 1:]

        if '.' not in domain_part:
            return False
        
        if local_part == '' or domain_part == '':
            return False

        # Validar caracteres permitidos no email inteiro
        caracteres_validos = "abcdefghijklmnopqrstuvwxyz" \
        "ABCDEFGHIJKLMNOPQRSTUVWXYZ" \
        "0123456789" \
        "._%-"
        for c in mail:
            if c not in caracteres_validos:
                if c != '@':
                    return False

        last_dot_index = -1
        for i in range(len(domain_part)):
            if domain_part[i] == '.':
                last_dot_index = i
        
        if last_dot_index == len(domain_part) - 1:
             return False
        
        return True
    
    def _verifica_Sex(self, sex):
        #Verifica se o sex é um valor válido dentre as opções
        if type(sex) != str:
            return False

        sex = sex.strip()
        if len(sex) != 1:
             return False
        
        sex_upper = ''
        if sex[0] >= 'a' and sex[0] <= 'z':
            sex_upper = chr(ord(sex[0]) - 32)
        else:
            sex_upper = sex[0]
        
        return sex_upper in ['M', 'F']

    
    
    def create(self, data):
        """Insere uma nova entrada no banco de dados.

        Parameters:
        data (dict): Os dados que serão inseridos. Os campos de data são:

        name (str): O nome da pessoal que será inserida.
        ssn (str): O social security number da pessoa que será inserida.
        address (str): O endereço da pessoa que será inserida.
        profession (str): Qual a profissão da pessoa que será inserida.
        email (str): O email da pessoa que será inserida.

        Por exemplo:

        data = {
          'name': 'John Doe',
          'ssn': '111-11-1111',
          'address': '123 Fake Street',
          'profession': 'youtuber',
          'sex': 'M',
          'mail': 'doe@fake.domain.com'
        }

        Nenhum dos campos pode ser vazio ou None.

        Returns:
        int or None: A chave primária da nova entrada no banco de dados caso a
                     inserção seja feita com sucesso, None caso contrário.
        
        return None
        """
        if type(data) != dict:
            return None
        
        campos_obrigatorios = ["name", "ssn", "address", "profession", "sex", "mail"] 
            
        for campos in campos_obrigatorios:
            if campos not in data or data[campos] is None:
                return None
            if type(data[campos]) != str:
                return None
            if data[campos].strip() == '':
                return None

        if not self._verifica_Nome(data["name"]):
            return None
        
        if not self._verifica_Ssn(data["ssn"]):
            return None
        
        if not self._verifica_Address(data["address"]):
            return None
        
        if not self._verifica_Profession(data["profession"]):
            return None
        
        if not self._verifica_Sex(data["sex"]):
            return None
        
        if not self._verifica_Mail(data["mail"]):
            return None
        
        # Verifica se SSN já existe (acho que não precisa mas tá ai)
        ssn_limpo = data["ssn"].strip()
        for existing_data in self.data.values():
            if existing_data["ssn"] == ssn_limpo:
                return None
            
        pk_prox = self.pk
        self.data[pk_prox] = {
            "name": data["name"].strip(),
            "ssn": ssn_limpo,
            "address": data["address"].strip(),
            "profession": data["profession"].strip(), 
            "sex": data["sex"].strip().upper(), 
            "mail": data["mail"].strip()
        }
        self.pk += 1
        return pk_prox
        
    def _verifica_condicao(self, entry, pk, condicao):
        if type(condicao) != str:
            return False
            
        parts = condicao.split('=', 1)
        if len(parts) != 2:
            return False
            
        campo = parts[0].strip()
        valor = parts[1].strip()
        
        # Remove aspas se presentes (simples ou duplas)
        if len(valor) > 1 and ((valor[0] == '"' and valor[-1] == '"') or (valor[0] == "'" and valor[-1] == "'")):
            valor = valor[1:-1]
        
        # Conversão manual para minúsculo
        def to_lower_manual(s):
            lower_s = ''
            for char in s:
                if char >= 'A' and char <= 'Z':
                    lower_s += chr(ord(char) + 32)
                else:
                    lower_s += char
            return lower_s
        
        if campo == "pk":
            return str(pk) == valor
        
        elif campo in entry:
            if campo in ["ssn", "sex"]:
                return entry[campo] == valor
            
            else:
                entry_lower = to_lower_manual(entry[campo])
                search_lower = to_lower_manual(valor)

                return entry_lower == search_lower 

        return False
        
    def retrieve(self, query):
        """Recupera uma entrada do banco de dados.

        Parameters:
        query (str): A query que deve ser buscada, seguindo o padrão abaixo.

        '<op> <conditions>'
        'op' pode ser 'and', 'or' ou 'not'
        '<conditions>' seguem o padrão <field>=<value>

        Por exemplo, uma busca por nome 'das cruzes' ou email 'gmail' seria:
        'or;name="das cruzes";email="gmail"'

        Neste caso podemos ter o campo 'pk' (primary key) também. Neste caso
        temos a seguinte query: 'and;pk=7'

        Os operadores 'and' e 'or' podem ter qualquer número de argumentos
        enquanto o operador 'not' pode ter somente um argumento.

        Returns:
        dict or None: O dicionário com os dados encontrados no formato abaixo.
        {
        pk1: {"name": "...", "ssn": "...", ...},
        pk2: {"name": "...", "ssn": "...", ...},
        ...
        }

        Se nenhuma entrada foi encontra, o método deve retornar um dicionário
        vazio. Se houve um erro durante a execução, o método deve retornar None.
        """

        if type(query) != str:
            return None

        parts = [p.strip() for p in query.split(";")]
        if len(parts) < 1:
            return {}

        op = parts[0].lower()
        conditions = parts[1:]

        if op not in ["and", "or", "not"]:
            return None
        
        # Valida número de condições para 'not'
        if op == 'not' and len(conditions) != 1:
            return None
        
        # Se 'and' ou 'or' sem condições, retorna {}
        if op in ['and', 'or'] and len(conditions) == 0:
            return {}
        
        results = {}

        for pk, entry in self.data.items():
            match = False

            if op == "and":
                match = True
                for condition in conditions:
                    if not self._verifica_condicao(entry, pk, condition):
                        match = False
                        break
            elif op == "or":
                for condition in conditions:
                    if self._verifica_condicao(entry, pk, condition):
                        match = True
                        break
            elif op == "not":
                match = not self._verifica_condicao(entry, pk, conditions[0])
                
            if match:
                results[pk] = entry.copy()

        return results
            

    def update(self, pk, data):
        """Atualiza os dados da entrada com chave primaria 'pk' com os demais
        valores.

        Parameters:
        pk (int): Chave primária
        data (dict): Os dados que serão atualizados no formato descrito no
                     método create.
        
        Returns:
        int or None: A chave primária da entrada que foi atualizada caso as
                     alterações tenham sido feitas com sucesso, None caso
                     contrário.
        """
        if type(pk) != int or pk not in self.data:
            return None
        
        if type(data) != dict:
            return None

        data_modificada = self.data[pk].copy()

        campos_obrigatorios = ["name", "ssn", "address", "profession", "sex", "mail"]

        for campos, valor in data.items():    
            if campos in campos_obrigatorios and valor is not None and type(valor) == str:
                data_modificada[campos] = valor

        if not self._verifica_Nome(data_modificada["name"]):
                return None
            
        if not self._verifica_Ssn(data_modificada["ssn"]):
            return None
        
        if not self._verifica_Address(data_modificada["address"]):
            return None
        
        if not self._verifica_Profession(data_modificada["profession"]):
            return None
        
        if not self._verifica_Sex(data_modificada["sex"]):
            return None
        
        if not self._verifica_Mail(data_modificada["mail"]):
            return None

        ssn_limpo = data_modificada["ssn"].strip()
        for existing_pk, existing_data in self.data.items():
            if existing_pk != pk and existing_data["ssn"] == ssn_limpo:
                return None
            
        self.data[pk] = {
            "name": data_modificada["name"].strip(),
            "ssn": ssn_limpo,
            "address": data_modificada["address"].strip(),
            "profession": data_modificada["profession"].strip(), # Alterado
            # Garante que o sexo é armazenado como M ou F maiúsculo (conforme a validação)
            "sex": data_modificada["sex"].strip().upper(), 
            "mail": data_modificada["mail"].strip()
        }

        return pk

    def delete(self, pk):
        """Apaga a entrada com chave primária 'pk' do banco de dados.

        Parameters:
        pk (int): Chave primária

        Returns:
        bool ou None: True caso a chave tenha sido apagada, False caso a chave
                      não exista ou None caso algum erro ocorra.
        """
        if type(pk) != int:
            return None
        
        if pk in self.data:
            del self.data[pk]      
            return True       
        return False
    