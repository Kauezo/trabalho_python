class Pessoa:
    def __init__(self, nome, cpf, telefone, email):
        self._nome = nome
        self._cpf = cpf
        self._telefone = telefone
        self._email = email
    
    @property
    def nome(self):
        return self._nome
    
    @nome.setter
    def nome(self, valor):
        if valor == "" or valor == None:
            print("Erro: Nome não pode estar vazio!")
            return
        self._nome = valor
    
    @property
    def cpf(self):
        return self._cpf
    
    @cpf.setter
    def cpf(self, valor):
        cpf_limpo = valor.replace(".", "").replace("-", "")
        if len(cpf_limpo) == 11 and cpf_limpo.isdigit():
            self._cpf = valor
        else:
            print("Erro: CPF deve ter exatamente 11 dígitos!")
    
    @property
    def telefone(self):
        return self._telefone
    
    @property
    def email(self):
        return self._email
    
    def mostrar_dados(self):
        print("=" * 40)
        print("DADOS DA PESSOA")
        print("=" * 40)
        print(f"Nome: {self._nome}")
        print(f"CPF: {self._cpf}")
        print(f"Telefone: {self._telefone}")
        print(f"Email: {self._email}")
        print("=" * 40)