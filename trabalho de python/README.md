# Sistema de Gerenciamento de Loja de Livros

## Como Executar

### Opção 1 (Recomendada - sem __pycache__):
```bash
python3 -B menu_principal.py
```

### Opção 2 (Script automático):
```bash
python3 executar.py
```

### Opção 3 (Normal):
```bash
python3 menu_principal.py
```

## Funcionalidades
- Gerenciar Livros (cadastrar, listar, buscar, editar, excluir)
- Gerenciar Clientes (cadastrar, listar, buscar, histórico, excluir)
- Gerenciar Funcionários (cadastrar, listar, buscar, vendas, excluir)
- Realizar Vendas
- Relatórios e Estatísticas

## Conceitos Python Demonstrados
- Classes e Objetos
- Herança (Pessoa -> Cliente, Funcionario)
- @property e @setter
- Estruturas de Dados (listas, tuplas, dicionários)
- Estruturas de Controle (if/else, while, for)
- Tratamento de Exceções (try/except)
- Funções e Métodos
- Encapsulamento (atributos privados)

## Arquivos do Projeto
- `menu_principal.py` - Arquivo principal
- `gerenciador_simples.py` - Sistema de gerenciamento
- `pessoa.py` - Classe base
- `cliente.py` - Classe cliente (herda de Pessoa)
- `funcionario.py` - Classe funcionário (herda de Pessoa)
- `livro.py` - Classe livro
- `executar.py` - Script para executar sem __pycache__
