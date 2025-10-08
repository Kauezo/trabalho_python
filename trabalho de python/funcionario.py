from pessoa import Pessoa

class Funcionario(Pessoa):
    NIVEL_ACESSO = ("Vendedor", "Gerente", "Administrador")
    
    def __init__(self, nome, cpf, telefone, email, cargo, salario, data_admissao):
        super().__init__(nome, cpf, telefone, email)
        self._cargo = cargo
        self._salario = salario
        self._data_admissao = data_admissao
        self._vendas_realizadas = []
    
    @property
    def cargo(self):
        return self._cargo
    
    @property
    def salario(self):
        return self._salario
    
    @salario.setter
    def salario(self, valor):
        try:
            salario_float = float(valor)
            if salario_float >= 0:
                self._salario = salario_float
                print(f"Salário alterado para R$ {salario_float:.2f}")
            else:
                print("Erro: Salário deve ser um número positivo!")
        except:
            print("Erro: Salário deve ser um número válido!")
    
    @property
    def data_admissao(self):
        return self._data_admissao
    
    @property
    def vendas_realizadas(self):
        return self._vendas_realizadas
    
    def adicionar_venda(self, cliente, livro, quantidade=1, data_venda=""):
        valor_total = livro.preco * quantidade
        venda = {
            'cliente': cliente,
            'livro': livro,
            'quantidade': quantidade,
            'valor_total': valor_total,
            'data_venda': data_venda
        }
        self._vendas_realizadas.append(venda)
        print(f"Venda adicionada! Valor: R$ {valor_total:.2f}")
    
    def calcular_total_vendas(self):
        total = 0.0
        for venda in self._vendas_realizadas:
            total = total + venda['valor_total']
        return total
    
    def mostrar_historico_vendas(self):
        print("=" * 60)
        print(f"HISTÓRICO DE VENDAS - {self.nome}")
        print("=" * 60)
        if len(self._vendas_realizadas) == 0:
            print("Funcionário ainda não realizou nenhuma venda.")
        else:
            for i, venda in enumerate(self._vendas_realizadas, 1):
                print(f"{i}. Cliente: {venda['cliente'].nome}")
                print(f"   Livro: {venda['livro'].titulo}")
                print(f"   Quantidade: {venda['quantidade']}")
                print(f"   Valor: R$ {venda['valor_total']:.2f}")
                print(f"   Data: {venda['data_venda']}")
                print("-" * 40)
        print(f"TOTAL DE VENDAS: R$ {self.calcular_total_vendas():.2f}")
        print("=" * 60)
    
    def mostrar_dados_funcionario(self):
        print("=" * 50)
        print("DADOS DO FUNCIONÁRIO")
        print("=" * 50)
        print(f"Nome: {self.nome}")
        print(f"CPF: {self.cpf}")
        print(f"Telefone: {self.telefone}")
        print(f"Email: {self.email}")
        print(f"Cargo: {self._cargo}")
        print(f"Salário: R$ {self._salario:.2f}")
        print(f"Data de Admissão: {self._data_admissao}")
        print(f"Número de Vendas: {len(self._vendas_realizadas)}")
        print(f"Total de Vendas: R$ {self.calcular_total_vendas():.2f}")
        print("=" * 50)