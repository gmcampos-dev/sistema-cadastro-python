""""""
"""
Decoradores do sistema
"""

import datetime
from functools import wraps

def log_acao(acao: str, tipo: str):
    """Decorador para registrar ações administrativas no sistema"""
    def decorator(func):
        @wraps(func)
        def wrapper(self, *args, **kwargs):
            resultado = None
            try:
                resultado  = func(self, *args, **kwargs)
            finally:
                agora = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                linha = f"{agora} - Admin {self.nome} realizou '{acao}' em {tipo}\n"

                with open("log.txt", "a") as arquivo:
                    arquivo.write(linha)
            return resultado
        return wrapper
    return decorator
