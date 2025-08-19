import sys
import os
import unittest
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from src.fabrica_pagamento import FabricaPagamento
from src.utilitarios import FormaPagamentoStr
from src.formas_pagamento import (
    PagamentoBoleto,
    PagamentoCartaoCredito,
    PagamentoCartaoDebito,
    PagamentoDinheiro,
    PagamentoPix
)

class TestFabricaPagamento(unittest.TestCase):      

    def test_criar_pagamento_sucesso(self) -> None:
        #verifica se cada forma de pagamento esta sendo criada conforme esperado
        pagamento_boleto = FabricaPagamento.criar_pagamento(FormaPagamentoStr.BOLETO.value)
        self.assertIsInstance(pagamento_boleto,PagamentoBoleto)
        pagamento_cartao_credito = FabricaPagamento.criar_pagamento(FormaPagamentoStr.CARTAO_CREDITO.value)
        self.assertIsInstance(pagamento_cartao_credito,PagamentoCartaoCredito)
        pagamento_cartao_debito = FabricaPagamento.criar_pagamento(FormaPagamentoStr.CARTAO_DEBITO.value)
        self.assertIsInstance(pagamento_cartao_debito,PagamentoCartaoDebito)
        pagamento_dinheiro = FabricaPagamento.criar_pagamento(FormaPagamentoStr.DINHEIRO.value)
        self.assertIsInstance(pagamento_dinheiro,PagamentoDinheiro)
        pagamento_pix = FabricaPagamento.criar_pagamento(FormaPagamentoStr.PIX.value)
        self.assertIsInstance(pagamento_pix, PagamentoPix)

    def test_criar_pagamento_falha(self) -> None:
        #verifica varias possibilidades que resultará em falha ao tentar criar um pagamento
        valores_invalidos = ["outro","","  ",123,[],(),{}]
        for valor_invalido in valores_invalidos:
            with self.subTest(valor = valor_invalido):
                with self.assertRaises(ValueError):
                    FabricaPagamento.criar_pagamento(valor_invalido)


            
if __name__ == "__main__":
    unittest.main()