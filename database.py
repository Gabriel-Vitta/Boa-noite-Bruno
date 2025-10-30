class Database:
    def __init__(self):
        """Construtor
        """       
        self.data = {}
        self.pk = 1

    def valida_Entrada(self, campo):
        #Função para verificar se todos os caracteres são válidos
        char_validos = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyzÀÁÂÃÄÅÆÇÈÉÊËÌÍÎÏÐÑÒÓÔÕÖÙÚÛÜÝàáâãäåæçèéêëìíîïðñòóôõöùúûüýÿ "
        if any(c not in char_validos for c in campo):
            return False
        
        return True
    
    def verifica_Nome(self, nome):
        #Verifica o conteudo do nome, se está vazio, se é composto apenas por espaços e se respeita o limite de caracteres
        if type(nome) != str:
            return False
        
        if len(nome) == 0 or len(nome) > 32 or len(nome.strip('')) == 0:
            return False
        
        if not self.valida_Entrada(nome):
            return False
        
        return True
    
    def verifica_Ssn(ssn):
        #Verifica se o ssm é composto apenas por números e se a estrutura dele está correta

        if type(ssn) != str:
            return False
        
        if len(ssn) != 11 or ssn[3] != '-' or ssn[6] != '-' or ssn[:3].isdigit() == False or ssn[4:6].isdigit() == False or ssn[7:].isdigit() == False:
            return False
        
    def verifica_Address(self, address):
        #Verifica os seguintes tópicos
        #- Se tem algum valor escrito
        #- Se possui os valores da rua e do número
        #- E se os valores estão no formato correto

        if len(address) == 0 or len(address) > 64 or len(address.strip(' ')) == 0:
            return False
        
        #Divisão entre número e endereço, VERIFICAR SE O TRATAMENTO DE MAIS NÚMEROS NO MEIO DA STRING ESTÁ FUNCIONANDO, como por exemplo, '123 Rua 5 de Outubro'
        address_dividido = address.split()
        numero = None
        rua = []

        for i, p in enumerate(address_dividido):
            if p.isdigit() and (i == 0 or i == len(address_dividido)-1):
                numero = p
            else:
                rua.append(p)

        if numero is None:
            for p in address_dividido:
                if p.isdigit():
                    numero = p
                    break 

        if not rua:
            return False
        
        if numero is None or not numero.isdigit():
            return False
        
        if not self.valida_Entrada(rua):
            return False
        
        return True

    def verifica_Profession(self, profession):
        #Verificações semelhantes com o que foi feito no nome
        if len(profession) == 0 or len(profession) > 16 or len(profession.strip(' ')) == 0:
            return False
        
        if not self.valida_Entrada(profession):
            return False

        return True
    def verifica_Sex(sex):
        #Verifica se o sex é um valor válido dentre as opções
        if type(sex) != str:
            return False

        if sex not in ['M', 'F', 'm', 'f']:
            return False
        
        return True

    def verifica_Mail(mail):
        #Verifica se o email possui um formato adequado
        #- Deve conter apenas um '@' com caracteres antes e depois
        #- Deve conter um dominio válido
        #- Respeita o limite de caracteres

        if type(mail) != str:
            return False
    
        p = mail.find('@')
        if len(mail) == 0 or len(mail) > 32 or p == -1 or p == 0 or p == len(mail) - 1 or '.' not in mail[p + 1:] or mail[p + 1:].startswith('.') or mail[p + 1:].endswith('.'):
                return False

        if ' ' in mail:
            return False

        nome, dominio = mail.split('@')

        #Divir o email em 3 partes, nome, dominio e final, exemplo: halanviado, @outlook, .com
        for part in dominio.split('.'):
            if len(part) != 2:
                return False

            if not any(c.isalnum() for c in part):
                return False
            
        dominio_valido = ["gmail.com", "outlook.com", "hotmail.com", "yahoo.com", "icloud.com", "aol.com", "protonmail.com", "zoho.com", "mail.com", "uol.com.br"]
        final_validos = (".com", ".org", ".net", ".edu", ".gov", ".br")

        if dominio not in dominio_valido:
            return False

        if not dominio.endswith(final_validos):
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
        ssm = data.get('ssn')
        address = data.get('address')
        profession = data.get('profession')
        sex = data.get('sex')
        mail = data.get('mail')
        
        self.data[self.pk] = data
        self.pk = self.pk + 1
        return self.pk - 1
        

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

        parts = query.split(";")
        if len(parts) < 2:
            return None

        op = parts[0].lower()
        conditions = parts[1:]

        results = {}

        for pk, item in self.lixeira():
            condicoes_resultado = []

            for condition in conditions:
                if "=" not in condition:
                    return None  

            campo, value = condition.split("=", 1)
            campo = campo.strip()
            value = value.strip('"').strip()

            if campo == "pk":
                condicoes_resultado.append(str(pk) == value)
            
            else:

                if campo in item:
                    condicoes_resultado.append(str(item[campo]) == value)
                else:
                    condicoes_resultado.append(False)

        if op == "and":
            condicao_final = all(condicoes_resultado)

        elif op == "or":
            condicao_final = any(condicoes_resultado)

        elif op == "not":
            if len(condicoes_resultado) != 1:
                return None          
            
            condicao_final = not condicoes_resultado[0]
        else:
            return None  

        if condicao_final:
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
        return None

    def delete(self, pk):
        """Apaga a entrada com chave primária 'pk' do banco de dados.

        Parameters:
        pk (int): Chave primária

        Returns:
        bool ou None: True caso a chave tenha sido apagada, False caso a chave
                      não exista ou None caso algum erro ocorra.
        """

        if not self.data:
            return None

        if not isinstance(pk, int):
            return None
        
        if pk not in self.data:
            return False
        
        if pk in self.data:
            self.lixeira[pk] = self.data[pk]
            del self.data[pk]                    
            return True       
              
        else:
            return False
 