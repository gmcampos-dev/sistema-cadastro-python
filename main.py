""""""
"""
main.py do sistema, criação do menu, admin etc
"""

from models.models import UsuarioAdmin

admin = UsuarioAdmin(
    id=1,
    nome="admin",
    email="sysadm@gmail.com",
    permissoes=[
        "cadastrar_usuario",
        "ativar_usuario",
        "desativar_usuario",
        "deletar_usuario",
        "editar_usuario",
        "listar_usuarios",
        "usuarios_ativos",

        "cadastrar_cliente",
        "ativar_cliente",
        "desativar_cliente",
        "editar_cliente",
        "listar_clientes",
        "clientes_ativos"
    ]
)

menu = [
    "1 - Cadastrar Usuários",
    "2 - Ativar Usuário",
    "3 - Desativar Usuário",
    "4 - Deletar Usuário",
    "5 - Editar Usuário",
    "6 - Listar Usuários",
    "7 - Usuários Ativos",
    "",
    "8 - Cadastrar Clientes",
    "9 - Ativar Cliente",
    "10 - Desativar Cliente",
    "11 - Editar Cliente",
    "12 - Listar Clientes",
    "13 - Clientes Ativos",
    "",
    "0 - Sair"
]

def mostrar_menu():
    print()
    print("\n".join(menu))

def pedir_id(msg):
    while True:
        try:
            return int(input(msg))
        except ValueError:
            print("ID inválido! Digite um número.")

while True:
    mostrar_menu()
    opcao = input("Escolha a opção (0 para sair): ")

    if opcao == "0":
        print("Saindo do sistema...")
        break

    elif opcao == "1":
        id = pedir_id("ID: ")
        nome = input("Nome: ")
        email = input("Email: ")

        admin.cadastrar_usuario(id, nome, email)

    elif opcao == "2":
        id = pedir_id("Qual ID do usuário que deseja ativar: ")

        admin.ativar_usuario(id)

    elif opcao == "3":
        id = pedir_id("Qual ID do usuário que deseja desativar: ")

        admin.desativar_usuario(id)
    
    elif opcao == "4":
        id = pedir_id("Qual ID do usuário que deseja deletar: ")

        admin.deletar_usuario(id)
    
    elif opcao == "5":
        id = pedir_id("Qual ID do usuário que deseja editar o cadastro: ")

        print("Deixe em branco o campo que não for alterar")

        nome = input("Novo nome: ")
        email = input("Novo email: ")

        admin.editar_usuario(
            id,
            nome=nome if nome else None,
            email=email if email else None
        )
    
    elif opcao == "6":
        admin.listar_usuarios()
    
    elif opcao == "7":
        admin.usuarios_ativos()
    
    elif opcao == "8":
        id = pedir_id("ID: ")
        nome = input("Nome: ")
        email = input("Email: ")
        telefone = input("Telefone: ")

        admin.cadastrar_cliente(id, nome, email, telefone)
    
    elif opcao == "9":
        id = pedir_id("Qual ID do cliente que deseja ativar: ")

        admin.ativar_cliente(id)
    
    elif opcao == "10":
        id = pedir_id("Qual ID do cliente que deseja desativar: ")

        admin.desativar_cliente(id)

    elif opcao == "11":
        id = pedir_id("Qual ID do cliente que deseja editar o cadastro: ")

        print("Deixe em branco o campo que não for alterar")

        nome = input("Novo nome: ")
        email = input("Novo email: ")
        telefone = input("Novo telefone: ")

        admin.editar_cliente(
            id,
            nome=nome if nome else None,
            email=email if email else None,
            telefone=telefone if telefone else None
        )
    
    elif opcao == "12":
        admin.listar_clientes()
    
    elif opcao == "13":
        admin.clientes_ativos()
    
    else:
        print("\nDigite uma opção válida entre as opções do MENU")