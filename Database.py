class Database:
    def __init__(self):
        """Construtor
        """       
        self.data = {}
        self.pk = 1
        self.lixeira = {}

    def valida_Entrada(self, campo):
        #Função para verificar se todos os caracteres são válidos
        char_validos = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyzÀÁÂÃÄÅÆÇÈÉÊËÌÍÎÏÐÑÒÓÔÕÖÙÚÛÜÝàáâãäåæçèéêëìíîïðñòóôõöùúûüýÿ "
        if any(c not in char_validos for c in campo):
            return False   
        return True
    
    def endereco_valido(self, campo):
        #Função para verificar se todos os caracteres são válidos
        char_validos = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyzÀÁÂÃÄÅÆÇÈÉÊËÌÍÎÏÐÑÒÓÔÕÖÙÚÛÜÝàáâãäåæçèéêëìíîïðñòóôõöùúûüýÿ 1234567890"
        if any(c not in char_validos for c in campo):
            return False   
        return True
    
    def verifica_Nome(self, nome):
        #Verifica o conteudo do nome, se está vazio, se é composto apenas por espaços e se respeita o limite de caracteres
        if type(nome) != str:
            return False
        
        if len(nome) == 0 or len(nome) > 32 or len(nome.strip()) == 0:
            return False
        
        if not self.valida_Entrada(nome):
            return False
        
        return True
    
    def verifica_Ssn(self, ssn):
        #Verifica se o ssn é composto apenas por números e se a estrutura dele está correta

        # Verifica se o ssn é uma string
        if type(ssn) != str:
            return False

        # Verifica o formato XXX-XX-XXXX
        if len(ssn) != 11:
            return False

        if not (ssn[:3].isdigit() and ssn[4:6].isdigit() and ssn[7:11].isdigit()):
            return False

        if ssn[3] != '-' or ssn[6] != '-':
            return False
        
        return True
        
    def verifica_Address(self, address):
        #Verifica os seguintes tópicos
        #- Se tem algum valor escrito
        #- Se possui os valores da rua e do número
        #- E se os valores estão no formato correto

        if type(address) != str or len(address) == 0 or len(address) > 64 or len(address.strip()) == 0:
            return False
        
        #Divisão entre número e endereço, VERIFICAR SE O TRATAMENTO DE MAIS NÚMEROS NO MEIO DA STRING ESTÁ FUNCIONANDO, como por exemplo, '123 Rua 5 de Outubro'
        address_dividido = address.split()
        numero = None
        rua = []

        for i, p in enumerate(address_dividido):
            if p.isdigit() and (i == 0 or i == len(address_dividido) - 1):
                numero = p
            else:
                rua.append(p)

        if numero is None:
            for p in address_dividido:
                if p.isdigit():
                    numero = p
                    break 

        if not rua or numero is None or not numero.isdigit():
            return False

        if not all(self.endereco_valido(p) for p in rua):
            return False

        return True

    def verifica_Profession(self, profession):
        #Verificações semelhantes com o que foi feito no nome
        if len(profession) == 0 or len(profession) > 16 or len(profession.strip()) == 0:
            return False
        
        if not self.valida_Entrada(profession):
            return False

        return True
    
    def verifica_Sex(self, sex):
        #Verifica se o sex é um valor válido dentre as opções
        if type(sex) != str:
            return False

        if sex not in ['M', 'F', 'm', 'f']:
            return False
        
        return True

    def verifica_Mail(self, mail):
        #Verifica se o email possui um formato adequado
        #- Deve conter apenas um '@' com caracteres antes e depois
        #- Deve conter um dominio válido
        #- Respeita o limite de caracteres

        if type(mail) != str:
            return False

        if len(mail) == 0 or len(mail) > 32 or ' ' in mail:
            return False

        # Validar caracteres permitidos no email inteiro
        caracteres_validos = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789.@_-"
        if any(c not in caracteres_validos for c in mail):
            return False

        parts = mail.split('@')
        if len(parts) != 2:
            return False

        nome, dominio = parts
        if len(nome) == 0 or len(dominio) == 0:
            return False

        # Verificar se o nome não começa ou termina com ponto
        if nome.startswith('.') or nome.endswith('.'):
            return False

        # Verificar se o domínio tem pelo menos um ponto e formato válido
        if '.' not in dominio or dominio.startswith('.') or dominio.endswith('.'):
            return False

        # Verificar se não há pontos consecutivos
        if '..' in nome or '..' in dominio:
            return False


        return True
    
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
    
        if data is None:
            return None
        
        campos_obrigatorios = ['name', 'ssn', 'address', 'profession', 'sex', 'mail']
            
        for campos in campos_obrigatorios:
            if not data.get(campos):
                return None
                
        nome = data.get('name')
        ssn = data.get('ssn')
        address = data.get('address')
        profession = data.get('profession')
        sex = data.get('sex')
        mail = data.get('mail')

        if not self.verifica_Nome(nome):
            return None
        
        if not self.verifica_Ssn(ssn):
            return None
        
        if not self.verifica_Address(address):
            return None
        
        if not self.verifica_Profession(profession):
            return None
        
        if not self.verifica_Sex(sex):
            return None
        
        if not self.verifica_Mail(mail):
            return None
        
        self.data[self.pk] = data
        pk2 = self.pk
        self.pk += 1
        return pk2
        
        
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
        if not isinstance(query, str) or ";" not in query:
            return None

        parts = [p.strip() for p in query.split(";") if p.strip()]
        if len(parts) < 2:
            return None

        op = parts[0].lower()
        conditions = parts[1:]

        if op not in ["and", "or", "not"]:
            return None

        results = {}

        for pk, item in self.data.items():
            match = False

            if op == "and":
                match = True
                for condition in conditions:
                    if "=" not in condition:
                        return None
                    campo, value = condition.split("=", 1)
                    campo = campo.strip().lower()
                    value = value.strip().strip('"').strip("'")

                    if campo == "pk":
                        if str(pk) != str(value):
                            match = False
                            break

                    elif campo in item:
                        if str(item[campo]).strip().lower() != value.lower():
                            match = False
                            break
                    else:
                        match = False
                        break

            elif op == "or":
                for condition in conditions:
                    if "=" not in condition:
                        return None
                    campo, value = condition.split("=", 1)
                    campo = campo.strip().lower()
                    value = value.strip().strip('"').strip("'")

                    if campo == "pk" and str(pk).lower() == value.lower():
                        match = True
                        break
                    elif campo in item and str(item[campo]).strip().lower() == value.lower():
                        match = True
                        break

            elif op == "not":
                if len(conditions) != 1 or "=" not in conditions[0]:
                    return None
                campo, value = conditions[0].split("=", 1)
                campo = campo.strip().lower()
                value = value.strip().strip('"').strip("'")

                if campo == "pk":
                    match = str(pk).lower() != value.lower()
                elif campo in item:
                    match = str(item[campo]).strip().lower() != value.lower()
                else:
                    match = True

            if match:
                results[pk] = item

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
        if not pk in self.data:
            return None

        if data is None:
            return None

        campos_obrigatorios = ['name', 'ssn', 'address', 'profession', 'sex', 'mail']

        for campos in campos_obrigatorios:
            if not data.get(campos):
                return None

        nome = data.get('name')
        ssn = data.get('ssn')
        address = data.get('address')
        profession = data.get('profession')
        sex = data.get('sex')
        mail = data.get('mail')

        if not self.verifica_Nome(nome):
            return None

        if not self.verifica_Ssn(ssn):
            return None

        if not self.verifica_Address(address):
            return None

        if not self.verifica_Profession(profession):
            return None

        if not self.verifica_Sex(sex):
            return None

        if not self.verifica_Mail(mail):
            return None

        self.data[pk] = data

        return pk

    def delete(self, pk):
        """Apaga a entrada com chave primária 'pk' do banco de dados.

        Parameters:
        pk (int): Chave primária

        Returns:
        bool ou None: True caso a chave tenha sido apagada, False caso a chave
                      não exista ou None caso algum erro ocorra.
        """

        if not isinstance(pk, int):
            return None
        
        if pk not in self.data:
            return False
        
        self.lixeira[pk] = self.data[pk]
        del self.data[pk]      
        return True       
    
    