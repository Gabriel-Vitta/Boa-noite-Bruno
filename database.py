class Database:
    def __init__(self):
        """Construtor
        """       
        self.data = {}
        self.pk = 1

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

        # Tratamento do nome
        
        simbolos_proibidos = [';', '!', '@', '#', '"', "'", '$', '%', '¨', '&', '*', '(', ')', '-', '_', '=', '+']

        if nome is None or nome == '':
            return None
        
        if type(nome) != str:
            return None
        
        if any(c.isdigit() for c in nome):
            return None

        if any(simbolo in nome for simbolo in simbolos_proibidos):
            return None
        
        if len(nome) > 32:
            return None
               
        # Tratamento do ssm

        if type(ssm) != str:
            return None
        
        if len(ssm) != 11:
            return None
        
        n_limpo = ssm.replace("-","")
        
        if not all(c in '0123456789' for c in n_limpo):
            return None
        
        # Tratamento sexo hehe

        if (sex.upper() not in  ("M", "F")):
            return None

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
        return None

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
        return None