import os
import sys
import unittest
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from src.formas_pagamento import (
    PagamentoDinheiro,
    PagamentoBoleto,
    PagamentoCartaoCredito,
    PagamentoCartaoDebito,    
    PagamentoPix
)


class TestFormaPagamento(unittest.TestCase):
    def setUp(self) -> None:
        self.valor_valido_int = 9
        self.valor_valido_float = 9.99
        """A variável valor já é testada na classe pedido"""
        
    def test_forma_pagamento_dinheiro_sucesso(self) -> None:
        #verifica que o metodo processar pagamento esta funcionando adequadamente tanto para valor int quanto float
        str_retorno_float = PagamentoDinheiro().processar_pagamento(self.valor_valido_float)
        self.assertEqual(str_retorno_float,f"Processando pagamento no valor de: R${self.valor_valido_float} em dinheiro")
        str_retorno_int = PagamentoDinheiro().processar_pagamento(self.valor_valido_int)
        self.assertEqual(str_retorno_int,f"Processando pagamento no valor de: R${self.valor_valido_int} em dinheiro")

    def test_forma_pagamento_boleto_sucesso(self) -> None:
        #verifica que o metodo processar pagamento esta funcionando adequadamente tanto para valor int quanto float
        str_retorno_float = PagamentoBoleto().processar_pagamento(self.valor_valido_float)
        self.assertEqual(str_retorno_float,f"Processando pagamento no valor de: R${self.valor_valido_float} em boleto")
        str_retorno_int = PagamentoBoleto().processar_pagamento(self.valor_valido_int)
        self.assertEqual(str_retorno_int,f"Processando pagamento no valor de: R${self.valor_valido_int} em boleto")

    def test_forma_pagamento_cartao_credito_sucesso(self) -> None:
        #verifica que o metodo processar pagamento esta funcionando adequadamente tanto para valor int quanto float
        str_retorno_float = PagamentoCartaoCredito().processar_pagamento(self.valor_valido_float)
        self.assertEqual(str_retorno_float,f"Processando pagamento no valor de: R${self.valor_valido_float} em cartão de crédito")
        str_retorno_int = PagamentoCartaoCredito().processar_pagamento(self.valor_valido_int)
        self.assertEqual(str_retorno_int,f"Processando pagamento no valor de: R${self.valor_valido_int} em cartão de crédito")

    def test_forma_pagamento_catao_debito_sucesso(self) -> None:
        #verifica que o metodo processar pagamento esta funcionando adequadamente tanto para valor int quanto float
        str_retorno_float = PagamentoCartaoDebito().processar_pagamento(self.valor_valido_float)
        self.assertEqual(str_retorno_float,f"Processando pagamento no valor de: R${self.valor_valido_float} em cartão de débito")
        str_retorno_int = PagamentoCartaoDebito().processar_pagamento(self.valor_valido_int)
        self.assertEqual(str_retorno_int,f"Processando pagamento no valor de: R${self.valor_valido_int} em cartão de débito")

    def test_forma_pagamento_catao_pix_sucesso(self) -> None:
        #verifica que o metodo processar pagamento esta funcionando adequadamente tanto para valor int quanto float
        str_retorno_float = PagamentoPix().processar_pagamento(self.valor_valido_float)
        self.assertEqual(str_retorno_float,f"Processando pagamento no valor de: R${self.valor_valido_float} em boleto")
        str_retorno_int = PagamentoPix().processar_pagamento(self.valor_valido_int)
        self.assertEqual(str_retorno_int,f"Processando pagamento no valor de: R${self.valor_valido_int} em boleto")

if __name__ == "__main__":
    unittest.main()