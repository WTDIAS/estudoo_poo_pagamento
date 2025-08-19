#=================================================
# Estudo de POO com Python - Conceitos aprendidos:
#=================================================
# .Enum
# .factory
# .Abstração
# .Herança
# .Encapsulamento
# .Testes unitários
#=================================================

import os
import sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from src.pedido import Pedido
from src.utilitarios import FormaPagamentoStr

if __name__ == "__main__":    
    pedido1 = Pedido(FormaPagamentoStr.BOLETO,9.99)
    pedido1.fechar_pedido()
    pedido2 = Pedido(FormaPagamentoStr.CARTAO_CREDITO,10)
    pedido2.fechar_pedido()
    pedido3 = Pedido(FormaPagamentoStr.CARTAO_DEBITO,100)
    pedido3.fechar_pedido()
    pedido4 = Pedido(FormaPagamentoStr.DINHEIRO,999.99)
    pedido4.fechar_pedido()
    pedido5 = Pedido(FormaPagamentoStr.PIX,9999.99)
    pedido5.fechar_pedido()
