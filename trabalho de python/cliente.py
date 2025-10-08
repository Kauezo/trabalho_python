from pessoa import Pessoa

class Cliente(Pessoa):
    def __init__(self, nome, cpf, telefone, email, endereco, data_cadastro):
        super().__init__(nome, cpf, telefone, email)
        self._endereco = endereco
        self._data_cadastro = data_cadastro
        self._compras_realizadas = []
        self._total_gasto = 0.0
    
    @property
    def endereco(self):
        return self._endereco
    
    @property
    def data_cadastro(self):
        return self._data_cadastro
    
    @property
    def total_gasto(self):
        return self._total_gasto
    
    @property
    def compras_realizadas(self):
        return self._compras_realizadas
    
    def adicionar_compra(self, livro, quantidade=1, data_compra=""):
        valor_total = livro.preco * quantidade
        compra = {
            'livro': livro,
            'quantidade': quantidade,
            'valor_total': valor_total,
            'data_compra': data_compra
        }
        self._compras_realizadas.append(compra)
        self._total_gasto = self._total_gasto + valor_total
        print(f"Compra adicionada! Valor: R$ {valor_total:.2f}")
    
    def mostrar_historico_compras(self):
        print("=" * 60)
        print(f"HISTÓRICO DE COMPRAS - {self.nome}")
        print("=" * 60)
        if len(self._compras_realizadas) == 0:
            print("Cliente ainda não fez nenhuma compra.")
        else:
            for i, compra in enumerate(self._compras_realizadas, 1):
                print(f"{i}. Livro: {compra['livro'].titulo}")
                print(f"   Quantidade: {compra['quantidade']}")
                print(f"   Valor: R$ {compra['valor_total']:.2f}")
                print(f"   Data: {compra['data_compra']}")
                print("-" * 40)
        print(f"TOTAL GASTO: R$ {self._total_gasto:.2f}")
        print("=" * 60)
    
    def mostrar_dados_cliente(self):
        print("=" * 50)
        print("DADOS DO CLIENTE")
        print("=" * 50)
        print(f"Nome: {self.nome}")
        print(f"CPF: {self.cpf}")
        print(f"Telefone: {self.telefone}")
        print(f"Email: {self.email}")
        print(f"Endereço: {self._endereco}")
        print(f"Data de Cadastro: {self._data_cadastro}")
        print(f"Total Gasto: R$ {self._total_gasto:.2f}")
        print(f"Número de Compras: {len(self._compras_realizadas)}")
        print("=" * 50)