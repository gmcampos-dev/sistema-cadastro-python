""""""
"""
Classes e Objetos
"""

from decorators.log import log_acao

class Usuario: # Classe mãe

    def __init__(self, id: int, nome: str, email: str, ativo: bool = True):
        self.__id = id
        self.__nome = nome
        self.__email = email
        self.__ativo = ativo
    
    @property
    def id(self) -> int:
        return self.__id
    
    @property
    def nome(self) -> str:
        return self.__nome
    
    @nome.setter
    def nome(self, valor: str) -> str:
        if not isinstance(valor, str) or not valor.strip():
            raise ValueError("Nome inválido!")
        self.__nome = valor
    
    @property
    def email(self) -> str:
        return self.__email
    
    @email.setter
    def email(self, valor: str) -> str:
        if "@" not in valor:
            raise ValueError("E-mail inválido!")
        self.__email = valor

    @property
    def ativo(self) -> bool:
        return self.__ativo
    
    @ativo.setter
    def ativo(self, valor: bool) -> bool:
        if not isinstance(valor, bool):
            raise TypeError("Ativo deve ser bool")
        self.__ativo = valor    

    def ativar(self) -> None:
        if not self.__ativo:
            self.__ativo = True
    
    def desativar(self) -> None:
        if self.__ativo:
            self.__ativo = False
    
    def __str__(self) -> str:
        status = "Ativo" if self.__ativo else "Inativo"
        return f"Usuário(id={self.__id}, Nome={self.__nome}, Email={self.__email}, status={status})"

    def to_dict(self) -> dict:
        return {
            "id": self.__id,
            "nome": self.__nome,
            "email": self.__email,
            "ativo": self.__ativo
        }

class Clientes(Usuario):

    def __init__(self, id: int, nome: str, email: str, telefone=None, ativo: bool = True):
        super().__init__(id, nome, email, ativo)
        self.__telefone = telefone

    @property
    def telefone(self):
        return self.__telefone
    
    @telefone.setter
    def telefone(self, valor: str) -> str:
        if not isinstance(valor, str):
            raise ValueError("Telefone inválido!")
        self.__telefone = valor
    
    def __str__(self):
        status = "Ativo" if self.ativo else "Inativo"
        return f"Cliente(id={self.id}, Nome={self.nome}, Email={self.email}, telefone={self.telefone}, status={status})"

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "nome": self.nome,
            "email": self.email,
            "telefone": self.telefone,
            "ativo": self.ativo
        }


class UsuarioAdmin(Usuario):

    def __init__(self, id: int, nome: str, email: str, permissoes, ativo: bool = True):
        super().__init__(id, nome, email, ativo)
        self.__permissoes = set(permissoes)
        self.usuarios = {}
        self.clientes = {}

    def tem_permissao(self, permissao: str) -> bool:
        return permissao in self.__permissoes
    
    @log_acao('Cadastrar usuário', 'Usuário')
    def cadastrar_usuario(self, id, nome, email, ativo=True): # Cadastro de usuarios,
                                         # Checa se tem permissão para cadastrar usuários
                                         # Se sim, cadastra o novo usuario.
        if not self.tem_permissao("cadastrar_usuario"):
            raise PermissionError("Sem permissão para cadastrar usuário")
        if id in self.usuarios:
            raise ValueError("Já existe usuário cadastrado com essa ID")
        usuario = Usuario(id, nome, email, ativo)
        self.usuarios[id] = usuario
        print("\nUsuário cadastrado com sucesso!")

    @log_acao('Ativar usuário', 'Usuário')
    def ativar_usuario(self, id): # Verifica se tem permissão
                                                        # para ativar usuário, se sim, ativa.
        if not self.tem_permissao("ativar_usuario"):
            raise PermissionError("Sem permissão para ativar usuários")
        if id not in self.usuarios:
            raise ValueError("Usuário não encontrado!")
        usuario = self.usuarios[id]
        usuario.ativar()
        print('\nUsuário ativado com sucesso')

    @log_acao('Desativar usuário', 'Usuário')
    def desativar_usuario(self, id): # Verifica se tem permissão
                                                           # para desativar usuário, se sim, ativa.
        if not self.tem_permissao("desativar_usuario"):
            raise PermissionError("Sem permissão para desativar usuários")
        if id not in self.usuarios:
            raise ValueError("Usuário não encontrado!")
        usuario = self.usuarios[id]
        usuario.desativar()
        print(f'\nUsuário desativado com sucesso')

    @log_acao('Deletar usuário', 'Usuário')
    def deletar_usuario(self, id): # Verifica se tem permissão
                                                         # para deletar usuário, se sim, deleta.
        if not self.tem_permissao("deletar_usuario"):
            raise PermissionError("Sem permissão para deletar usuários")
        if id not in self.usuarios:
            raise ValueError("Usuário não encontrado!")
        usuario = self.usuarios[id]
        nome_usuario = usuario.nome
        usuario.desativar()
        print(f'\nUsuario {nome_usuario} deletado com sucesso')

    @log_acao('Editar usuário', 'Usuário')
    def editar_usuario(self, id, nome=None, email=None, ativo=None): # Verifica se tem permissão
                                                                               # para editar usuário, se sim, edita.
        if not self.tem_permissao("editar_usuario"):
            raise PermissionError("\nSem permissão para editar usuários")
        if id not in self.usuarios:
            raise ValueError("\nUsuário não encontrado!")
        usuario = self.usuarios[id]
        nome_anterior = usuario.nome
        if nome is not None:
            usuario.nome = nome
        if email is not None:
            usuario.email = email
        if ativo is not None:
            usuario.ativo = ativo
        print(f'\nUsuario {nome_anterior} alterado com sucesso!')

    @log_acao('Listar usuários', 'Usuário')
    def listar_usuarios(self) -> None:
        print("\nLista de usuários:")
        for id, usuario in self.usuarios.items():
            print(f"ID: {id} -> Nome: {usuario.nome}")
    
    @log_acao('Usuários ativos', 'Usuário')
    def usuarios_ativos(self):
        print("\nLista de usuários ativos:")
        encontrou_ativo = False

        for id, usuario in self.usuarios.items():
            if usuario.ativo:
                print(f"ID {id} -> Nome: {usuario.nome}")
                encontrou_ativo = True
        
        if not encontrou_ativo:
            print("\nNenhum usuário ativo")
    
    @log_acao('Cadastrar clientes', 'Cliente')
    def cadastrar_cliente(self, id, nome, email, telefone, ativo=True): # Cadatro de clientes,
                                         # Chega se tem permissão para cadastrar clientes
                                         # Se sim, cadastra o novo cliente.
        if not self.tem_permissao("cadastrar_cliente"):
            raise PermissionError("\nSem permissão para cadastrar cliente")
        if id in self.clientes:
            raise ValueError("\nJá existe cliente cadastrado com essa ID")
        cliente = Clientes(id, nome, email, telefone, ativo)
        self.clientes[id] = cliente
        print("\nCliente cadastrado com sucesso!")

    @log_acao('Ativar clientes', 'Cliente')
    def ativar_cliente(self, id): # Verifica se tem permissão
                                                         # para ativar cliente, se sim, ativa.
        if not self.tem_permissao("ativar_cliente"):
            raise PermissionError("\nSem permissão para ativar clientes")
        if id not in self.clientes:
            raise ValueError("\nCliente não encontrado!")
        cliente = self.clientes[id]
        cliente.ativar()
        print("\nCliente ativado com sucesso")

    @log_acao('Desativar clientes', 'Cliente')
    def desativar_cliente(self, id): # Verifica se tem permissão
                                                            # para desativar cliente, se sim, desativa
        if not self.tem_permissao("desativar_cliente"):
            raise PermissionError("\nSem permissão para desativar clientes")
        if id not in self.clientes:
            raise ValueError("\nCliente não encontrado!")
        cliente = self.clientes[id]
        cliente.desativar()
        print("\nCliente desativado com sucesso!")

    @log_acao('Editar clientes', 'Cliente')
    def editar_cliente(self, id, nome=None, email=None, telefone=None): # Verifica se tem permissão
                                                                                               # para editar cliente, se sim, edita.
        if not self.tem_permissao("editar_cliente"):
            raise PermissionError("\nSem permissão para editar cliente")
        if id not in self.clientes:
            raise ValueError("\nCliente não encontrado")
        cliente = self.clientes[id]
        nome_anterior = cliente.nome
        if nome is not None:
            cliente.nome = nome
        if email is not None:
            cliente.email = email
        if telefone is not None:
            cliente.telefone = telefone
        print(f"\nCliente {nome_anterior} alterado com sucesso")

    @log_acao('Listar clientes', 'Cliente')
    def listar_clientes(self) -> None:
        print("\nLista de clientes:")
        for id, cliente in self.clientes.items():
            print(f"\nID: {id} -> Nome: {cliente.nome}")

    @log_acao('clientes ativos', 'Cliente')
    def clientes_ativos(self):
        print("\nLista de clientes ativos:")
        encontrou_ativo = False

        for id, cliente in self.clientes.items():
            if cliente.ativo:
                print(f"ID: {id} -> Nome: {cliente.nome}")
                encontrou_ativo = True
            
        if not encontrou_ativo: 
            print("\nNenhum cliente ativo!")
            
        