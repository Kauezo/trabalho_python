from gerenciador_simples import GerenciadorLoja
from datetime import datetime

def obter_data_atual():
    return datetime.now().strftime("%d/%m/%Y")

def exibir_menu_principal():
    print("\n" + "="*50)
    print("    SISTEMA DE GERENCIAMENTO DE LOJA DE LIVROS")
    print("="*50)
    print("1. Gerenciar Livros")
    print("2. Gerenciar Clientes") 
    print("3. Gerenciar Funcionários")
    print("4. Realizar Venda")
    print("5. Relatórios")
    print("6. Sair do Sistema")
    print("="*50)

def exibir_menu_livros():
    print("\n" + "="*40)
    print("        GERENCIAR LIVROS")
    print("="*40)
    print("1. Cadastrar Livro")
    print("2. Listar Livros")
    print("3. Buscar Livro")
    print("4. Editar Livro")
    print("5. Excluir Livro")
    print("6. Voltar ao Menu Principal")
    print("="*40)

def exibir_menu_clientes():
    print("\n" + "="*40)
    print("        GERENCIAR CLIENTES")
    print("="*40)
    print("1. Cadastrar Cliente")
    print("2. Listar Clientes")
    print("3. Buscar Cliente")
    print("4. Ver Histórico de Compras")
    print("5. Excluir Cliente")
    print("6. Voltar ao Menu Principal")
    print("="*40)

def exibir_menu_funcionarios():
    print("\n" + "="*40)
    print("        GERENCIAR FUNCIONÁRIOS")
    print("="*40)
    print("1. Cadastrar Funcionário")
    print("2. Listar Funcionários")
    print("3. Buscar Funcionário")
    print("4. Ver Vendas do Funcionário")
    print("5. Excluir Funcionário")
    print("6. Voltar ao Menu Principal")
    print("="*40)

def gerenciar_livros(gerenciador):
    while True:
        exibir_menu_livros()
        try:
            opcao = input("Escolha uma opção (1-6): ").strip()
            if opcao == "1":
                print("\n--- CADASTRAR NOVO LIVRO ---")
                titulo = input("Título do livro: ").strip()
                autor = input("Autor do livro: ").strip()
                isbn = input("ISBN do livro: ").strip()
                categoria = input("Categoria do livro: ").strip()
                try:
                    preco = float(input("Preço do livro (R$): "))
                    estoque = int(input("Quantidade em estoque: "))
                    gerenciador.cadastrar_livro(titulo, autor, isbn, categoria, preco, estoque)
                except ValueError:
                    print("Erro: Preço e estoque devem ser números válidos!")
            elif opcao == "2":
                gerenciador.listar_livros()
            elif opcao == "3":
                print("\n--- BUSCAR LIVRO ---")
                titulo = input("Digite o título do livro: ").strip()
                livro = gerenciador.buscar_livro_por_titulo(titulo)
                if livro:
                    print("\nLivro encontrado:")
                    livro.mostrar_dados()
                else:
                    print("Livro não encontrado!")
            elif opcao == "4":
                print("\n--- EDITAR LIVRO ---")
                isbn = input("Digite o ISBN do livro: ").strip()
                try:
                    novo_preco = input("Novo preço (deixe vazio para não alterar): ").strip()
                    novo_preco = float(novo_preco) if novo_preco else None
                    novo_estoque = input("Novo estoque (deixe vazio para não alterar): ").strip()
                    novo_estoque = int(novo_estoque) if novo_estoque else None
                    gerenciador.editar_livro(isbn, novo_preco, novo_estoque)
                except ValueError:
                    print("Erro: Valores inválidos!")
            elif opcao == "5":
                print("\n--- EXCLUIR LIVRO ---")
                isbn = input("Digite o ISBN do livro a ser excluído: ").strip()
                confirmacao = input("Tem certeza? (s/n): ").strip().lower()
                if confirmacao == 's':
                    gerenciador.excluir_livro(isbn)
                else:
                    print("Operação cancelada.")
            elif opcao == "6":
                break
            else:
                print("Opção inválida! Escolha entre 1 e 6.")
        except KeyboardInterrupt:
            print("\nOperação cancelada pelo usuário.")
        except Exception as erro:
            print(f"Erro inesperado: {erro}")

def gerenciar_clientes(gerenciador):
    while True:
        exibir_menu_clientes()
        try:
            opcao = input("Escolha uma opção (1-6): ").strip()
            if opcao == "1":
                print("\n--- CADASTRAR NOVO CLIENTE ---")
                nome = input("Nome do cliente: ").strip()
                cpf = input("CPF do cliente: ").strip()
                telefone = input("Telefone do cliente: ").strip()
                email = input("Email do cliente: ").strip()
                endereco = input("Endereço do cliente: ").strip()
                data_cadastro = obter_data_atual()
                gerenciador.cadastrar_cliente(nome, cpf, telefone, email, endereco, data_cadastro)
            elif opcao == "2":
                gerenciador.listar_clientes()
            elif opcao == "3":
                print("\n--- BUSCAR CLIENTE ---")
                cpf = input("Digite o CPF do cliente: ").strip()
                cliente = gerenciador.buscar_cliente_por_cpf(cpf)
                if cliente:
                    print("\nCliente encontrado:")
                    cliente.mostrar_dados_cliente()
                else:
                    print("Cliente não encontrado!")
            elif opcao == "4":
                print("\n--- HISTÓRICO DE COMPRAS ---")
                cpf = input("Digite o CPF do cliente: ").strip()
                cliente = gerenciador.buscar_cliente_por_cpf(cpf)
                if cliente:
                    cliente.mostrar_historico_compras()
                else:
                    print("Cliente não encontrado!")
            elif opcao == "5":
                print("\n--- EXCLUIR CLIENTE ---")
                cpf = input("Digite o CPF do cliente a ser excluído: ").strip()
                confirmacao = input("Tem certeza? (s/n): ").strip().lower()
                if confirmacao == 's':
                    gerenciador.excluir_cliente(cpf)
                else:
                    print("Operação cancelada.")
            elif opcao == "6":
                break
            else:
                print("Opção inválida! Escolha entre 1 e 6.")
        except KeyboardInterrupt:
            print("\nOperação cancelada pelo usuário.")
        except Exception as erro:
            print(f"Erro inesperado: {erro}")

def gerenciar_funcionarios(gerenciador):
    while True:
        exibir_menu_funcionarios()
        try:
            opcao = input("Escolha uma opção (1-6): ").strip()
            if opcao == "1":
                print("\n--- CADASTRAR NOVO FUNCIONÁRIO ---")
                nome = input("Nome do funcionário: ").strip()
                cpf = input("CPF do funcionário: ").strip()
                telefone = input("Telefone do funcionário: ").strip()
                email = input("Email do funcionário: ").strip()
                cargo = input("Cargo do funcionário: ").strip()
                try:
                    salario = float(input("Salário do funcionário (R$): "))
                    data_admissao = obter_data_atual()
                    gerenciador.cadastrar_funcionario(nome, cpf, telefone, email, cargo, salario, data_admissao)
                except ValueError:
                    print("Erro: Salário deve ser um número válido!")
            elif opcao == "2":
                gerenciador.listar_funcionarios()
            elif opcao == "3":
                print("\n--- BUSCAR FUNCIONÁRIO ---")
                cpf = input("Digite o CPF do funcionário: ").strip()
                funcionario = gerenciador.buscar_funcionario_por_cpf(cpf)
                if funcionario:
                    print("\nFuncionário encontrado:")
                    funcionario.mostrar_dados_funcionario()
                else:
                    print("Funcionário não encontrado!")
            elif opcao == "4":
                print("\n--- VENDAS DO FUNCIONÁRIO ---")
                cpf = input("Digite o CPF do funcionário: ").strip()
                funcionario = gerenciador.buscar_funcionario_por_cpf(cpf)
                if funcionario:
                    funcionario.mostrar_historico_vendas()
                else:
                    print("Funcionário não encontrado!")
            elif opcao == "5":
                print("\n--- EXCLUIR FUNCIONÁRIO ---")
                cpf = input("Digite o CPF do funcionário a ser excluído: ").strip()
                confirmacao = input("Tem certeza? (s/n): ").strip().lower()
                if confirmacao == 's':
                    gerenciador.excluir_funcionario(cpf)
                else:
                    print("Operação cancelada.")
            elif opcao == "6":
                break
            else:
                print("Opção inválida! Escolha entre 1 e 6.")
        except KeyboardInterrupt:
            print("\nOperação cancelada pelo usuário.")
        except Exception as erro:
            print(f"Erro inesperado: {erro}")

def realizar_venda(gerenciador):
    print("\n--- REALIZAR VENDA ---")
    try:
        cpf_cliente = input("CPF do cliente: ").strip()
        cpf_funcionario = input("CPF do funcionário: ").strip()
        isbn_livro = input("ISBN do livro: ").strip()
        quantidade = int(input("Quantidade a ser vendida: "))
        data_venda = obter_data_atual()
        gerenciador.realizar_venda(cpf_cliente, cpf_funcionario, isbn_livro, quantidade, data_venda)
    except ValueError:
        print("Erro: Quantidade deve ser um número inteiro!")
    except Exception as erro:
        print(f"Erro ao realizar venda: {erro}")

def exibir_relatorios(gerenciador):
    print("\n--- RELATÓRIOS E ESTATÍSTICAS ---")
    print("1. Relatório de Vendas")
    print("2. Estatísticas do Sistema")
    print("3. Voltar ao Menu Principal")
    try:
        opcao = input("Escolha uma opção (1-3): ").strip()
        if opcao == "1":
            gerenciador.mostrar_relatorio_vendas()
        elif opcao == "2":
            gerenciador.mostrar_estatisticas()
        elif opcao == "3":
            return
        else:
            print("Opção inválida!")
    except Exception as erro:
        print(f"Erro: {erro}")

def main():
    print("Iniciando Sistema de Gerenciamento de Loja de Livros...")
    gerenciador = GerenciadorLoja()
    while True:
        try:
            exibir_menu_principal()
            opcao = input("Escolha uma opção (1-6): ").strip()
            if opcao == "1":
                gerenciar_livros(gerenciador)
            elif opcao == "2":
                gerenciar_clientes(gerenciador)
            elif opcao == "3":
                gerenciar_funcionarios(gerenciador)
            elif opcao == "4":
                realizar_venda(gerenciador)
            elif opcao == "5":
                exibir_relatorios(gerenciador)
            elif opcao == "6":
                print("\nObrigado por usar o Sistema de Gerenciamento de Loja de Livros!")
                print("Saindo do sistema...")
                break
            else:
                print("Opção inválida! Escolha entre 1 e 6.")
        except KeyboardInterrupt:
            print("\n\nSistema interrompido pelo usuário.")
            print("Saindo...")
            break
        except Exception as erro:
            print(f"Erro inesperado: {erro}")
            print("Tente novamente.")

if __name__ == "__main__":
    main()