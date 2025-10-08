class Livro:
    CATEGORIAS = ("Ficção", "Não-Ficção", "Técnico", "Infantil", "Romance", "Mistério", "Biografia", "História")
    STATUS = ("Disponível", "Vendido", "Reservado", "Danificado")
    
    def __init__(self, titulo, autor, isbn, categoria, preco, estoque=1):
        self._titulo = titulo
        self._autor = autor
        self._isbn = isbn
        self._categoria = categoria
        self._preco = preco
        self._estoque = estoque
        self._status = "Disponível"
    
    @property
    def titulo(self):
        return self._titulo
    
    @property
    def autor(self):
        return self._autor
    
    @property
    def isbn(self):
        return self._isbn
    
    @property
    def categoria(self):
        return self._categoria
    
    @property
    def preco(self):
        return self._preco
    
    @preco.setter
    def preco(self, valor):
        try:
            preco_float = float(valor)
            if preco_float >= 0:
                self._preco = preco_float
                print(f"Preço alterado para R$ {preco_float:.2f}")
            else:
                print("Erro: Preço deve ser um número positivo!")
        except:
            print("Erro: Preço deve ser um número válido!")
    
    @property
    def estoque(self):
        return self._estoque
    
    @estoque.setter
    def estoque(self, valor):
        try:
            quantidade_int = int(valor)
            if quantidade_int >= 0:
                self._estoque = quantidade_int
                print(f"Estoque alterado para {quantidade_int} unidades")
            else:
                print("Erro: Estoque deve ser um número não negativo!")
        except:
            print("Erro: Estoque deve ser um número inteiro válido!")
    
    @property
    def status(self):
        return self._status
    
    def vender_livro(self, quantidade=1):
        if self._estoque >= quantidade and self._status == "Disponível":
            self._estoque = self._estoque - quantidade
            print(f"Venda realizada! {quantidade} unidade(s) vendida(s)")
            if self._estoque == 0:
                self._status = "Vendido"
                print("Estoque esgotado!")
            return True
        else:
            if self._estoque < quantidade:
                print(f"Erro: Estoque insuficiente! Disponível: {self._estoque}")
            else:
                print("Erro: Livro não está disponível para venda!")
            return False
    
    def adicionar_estoque(self, quantidade):
        if quantidade > 0:
            self._estoque = self._estoque + quantidade
            print(f"Estoque atualizado! Adicionadas {quantidade} unidades")
            if self._status == "Vendido":
                self._status = "Disponível"
                print("Livro voltou a ficar disponível!")
        else:
            print("Erro: Quantidade deve ser maior que zero!")
    
    def mostrar_dados(self):
        print("=" * 50)
        print("DADOS DO LIVRO")
        print("=" * 50)
        print(f"Título: {self._titulo}")
        print(f"Autor: {self._autor}")
        print(f"ISBN: {self._isbn}")
        print(f"Categoria: {self._categoria}")
        print(f"Preço: R$ {self._preco:.2f}")
        print(f"Estoque: {self._estoque} unidades")
        print(f"Status: {self._status}")
        print("=" * 50)