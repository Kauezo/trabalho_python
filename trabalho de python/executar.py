#!/usr/bin/env python3
import sys
import os

# Adiciona a flag -B para evitar criação de __pycache__
sys.dont_write_bytecode = True

# Importa e executa o menu principal
from menu_principal import main

if __name__ == "__main__":
    main()
