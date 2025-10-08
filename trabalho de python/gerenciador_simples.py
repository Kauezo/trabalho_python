from livro import Livro
from cliente import Cliente
from funcionario import Funcionario

class GerenciadorLoja:
    def __init__(self):
        self.lista_livros = []
        self.lista_clientes = []
        self.lista_funcionarios = []
        self.lista_vendas = []
        self.categorias_livros = ("Ficção", "Não-Ficção", "Técnico", "Infantil", "Romance", "Mistério")
        self.status_livros = ("Disponível", "Vendido", "Reservado")
        self.cargos_funcionarios = ("Vendedor", "Gerente", "Administrador")
    
    def cadastrar_livro(self, titulo, autor, isbn, categoria, preco, estoque):
        try:
            for livro in self.lista_livros:
                if livro.isbn == isbn:
                    print("Erro: Já existe um livro com este ISBN!")
                    return False
            novo_livro = Livro(titulo, autor, isbn, categoria, preco, estoque)
            self.lista_livros.append(novo_livro)
            print(f"Livro '{titulo}' cadastrado com sucesso!")
            return True
        except Exception as erro:
            print(f"Erro ao cadastrar livro: {erro}")
            return False
    
    def listar_livros(self):
        print("\n" + "="*60)
        print("LISTA DE LIVROS CADASTRADOS")
        print("="*60)
        if len(self.lista_livros) == 0:
            print("Nenhum livro cadastrado ainda.")
        else:
            for i, livro in enumerate(self.lista_livros, 1):
                print(f"{i}. {livro.titulo} - {livro.autor}")
                print(f"   ISBN: {livro.isbn}")
                print(f"   Preço: R$ {livro.preco:.2f}")
                print(f"   Estoque: {livro.estoque}")
                print("-" * 40)
    
    def buscar_livro_por_titulo(self, titulo_busca):
        for livro in self.lista_livros:
            if livro.titulo.lower() == titulo_busca.lower():
                return livro
        return None
    
    def editar_livro(self, isbn, novo_preco=None, novo_estoque=None):
        livro_encontrado = None
        for livro in self.lista_livros:
            if livro.isbn == isbn:
                livro_encontrado = livro
                break
        if livro_encontrado == None:
            print("Livro não encontrado!")
            return False
        if novo_preco != None:
            livro_encontrado.preco = novo_preco
        if novo_estoque != None:
            livro_encontrado.estoque = novo_estoque
        print("Livro editado com sucesso!")
        return True
    
    def excluir_livro(self, isbn):
        for i, livro in enumerate(self.lista_livros):
            if livro.isbn == isbn:
                titulo = livro.titulo
                del self.lista_livros[i]
                print(f"Livro '{titulo}' excluído com sucesso!")
                return True
        print("Livro não encontrado!")
        return False
    
    def cadastrar_cliente(self, nome, cpf, telefone, email, endereco, data_cadastro):
        try:
            for cliente in self.lista_clientes:
                if cliente.cpf == cpf:
                    print("Erro: Já existe um cliente com este CPF!")
                    return False
            novo_cliente = Cliente(nome, cpf, telefone, email, endereco, data_cadastro)
            self.lista_clientes.append(novo_cliente)
            print(f"Cliente '{nome}' cadastrado com sucesso!")
            return True
        except Exception as erro:
            print(f"Erro ao cadastrar cliente: {erro}")
            return False
    
    def listar_clientes(self):
        print("\n" + "="*60)
        print("LISTA DE CLIENTES CADASTRADOS")
        print("="*60)
        if len(self.lista_clientes) == 0:
            print("Nenhum cliente cadastrado ainda.")
        else:
            for i, cliente in enumerate(self.lista_clientes, 1):
                print(f"{i}. {cliente.nome}")
                print(f"   CPF: {cliente.cpf}")
                print(f"   Email: {cliente.email}")
                print(f"   Total Gasto: R$ {cliente.total_gasto:.2f}")
                print("-" * 40)
    
    def buscar_cliente_por_cpf(self, cpf_busca):
        for cliente in self.lista_clientes:
            if cliente.cpf == cpf_busca:
                return cliente
        return None
    
    def excluir_cliente(self, cpf):
        for i, cliente in enumerate(self.lista_clientes):
            if cliente.cpf == cpf:
                nome = cliente.nome
                del self.lista_clientes[i]
                print(f"Cliente '{nome}' excluído com sucesso!")
                return True
        print("Cliente não encontrado!")
        return False
    
    def cadastrar_funcionario(self, nome, cpf, telefone, email, cargo, salario, data_admissao):
        try:
            for funcionario in self.lista_funcionarios:
                if funcionario.cpf == cpf:
                    print("Erro: Já existe um funcionário com este CPF!")
                    return False
            novo_funcionario = Funcionario(nome, cpf, telefone, email, cargo, salario, data_admissao)
            self.lista_funcionarios.append(novo_funcionario)
            print(f"Funcionário '{nome}' cadastrado com sucesso!")
            return True
        except Exception as erro:
            print(f"Erro ao cadastrar funcionário: {erro}")
            return False
    
    def listar_funcionarios(self):
        print("\n" + "="*60)
        print("LISTA DE FUNCIONÁRIOS CADASTRADOS")
        print("="*60)
        if len(self.lista_funcionarios) == 0:
            print("Nenhum funcionário cadastrado ainda.")
        else:
            for i, funcionario in enumerate(self.lista_funcionarios, 1):
                print(f"{i}. {funcionario.nome}")
                print(f"   CPF: {funcionario.cpf}")
                print(f"   Cargo: {funcionario.cargo}")
                print(f"   Salário: R$ {funcionario.salario:.2f}")
                print("-" * 40)
    
    def buscar_funcionario_por_cpf(self, cpf_busca):
        for funcionario in self.lista_funcionarios:
            if funcionario.cpf == cpf_busca:
                return funcionario
        return None
    
    def excluir_funcionario(self, cpf):
        for i, funcionario in enumerate(self.lista_funcionarios):
            if funcionario.cpf == cpf:
                nome = funcionario.nome
                del self.lista_funcionarios[i]
                print(f"Funcionário '{nome}' excluído com sucesso!")
                return True
        print("Funcionário não encontrado!")
        return False
    
    def realizar_venda(self, cpf_cliente, cpf_funcionario, isbn_livro, quantidade, data_venda):
        try:
            cliente = self.buscar_cliente_por_cpf(cpf_cliente)
            if cliente == None:
                print("Cliente não encontrado!")
                return False
            funcionario = self.buscar_funcionario_por_cpf(cpf_funcionario)
            if funcionario == None:
                print("Funcionário não encontrado!")
                return False
            livro = None
            for l in self.lista_livros:
                if l.isbn == isbn_livro:
                    livro = l
                    break
            if livro == None:
                print("Livro não encontrado!")
                return False
            if livro.estoque < quantidade:
                print(f"Estoque insuficiente! Disponível: {livro.estoque}")
                return False
            if livro.vender_livro(quantidade):
                cliente.adicionar_compra(livro, quantidade, data_venda)
                funcionario.adicionar_venda(cliente, livro, quantidade, data_venda)
                venda = {
                    'cliente': cliente,
                    'funcionario': funcionario,
                    'livro': livro,
                    'quantidade': quantidade,
                    'valor_total': livro.preco * quantidade,
                    'data_venda': data_venda
                }
                self.lista_vendas.append(venda)
                print("Venda realizada com sucesso!")
                return True
            else:
                print("Erro ao realizar venda!")
                return False
        except Exception as erro:
            print(f"Erro ao realizar venda: {erro}")
            return False
    
    def mostrar_relatorio_vendas(self):
        print("\n" + "="*60)
        print("RELATÓRIO DE VENDAS")
        print("="*60)
        if len(self.lista_vendas) == 0:
            print("Nenhuma venda realizada ainda.")
        else:
            total_geral = 0
            for i, venda in enumerate(self.lista_vendas, 1):
                print(f"{i}. Cliente: {venda['cliente'].nome}")
                print(f"   Livro: {venda['livro'].titulo}")
                print(f"   Quantidade: {venda['quantidade']}")
                print(f"   Valor: R$ {venda['valor_total']:.2f}")
                print(f"   Data: {venda['data_venda']}")
                print("-" * 40)
                total_geral = total_geral + venda['valor_total']
            print(f"TOTAL GERAL: R$ {total_geral:.2f}")
    
    def mostrar_estatisticas(self):
        print("\n" + "="*60)
        print("ESTATÍSTICAS DO SISTEMA")
        print("="*60)
        print(f"Total de Livros: {len(self.lista_livros)}")
        print(f"Total de Clientes: {len(self.lista_clientes)}")
        print(f"Total de Funcionários: {len(self.lista_funcionarios)}")
        print(f"Total de Vendas: {len(self.lista_vendas)}")
        if len(self.lista_vendas) > 0:
            total_vendas = 0
            for venda in self.lista_vendas:
                total_vendas = total_vendas + venda['valor_total']
            print(f"Faturamento Total: R$ {total_vendas:.2f}")