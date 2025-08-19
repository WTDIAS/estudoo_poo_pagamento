import os
import sys
import unittest
import io
from contextlib import redirect_stdout


sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from src.utilitarios import FormaPagamentoStr
from src.pedido import Pedido
from src.fabrica_pagamento import FabricaPagamento
from src.formas_pagamento import (
    PagamentoDinheiro,
    PagamentoBoleto,
    PagamentoCartaoCredito,
    PagamentoCartaoDebito,    
    PagamentoPix
)

class TestPedido(unittest.TestCase):
    def setUp(self) -> None:
        self.valor_valido_float = 9.99
        self.valor_valido_int = 9
        self.valores_invalidos = ["","  ",0.1,.9,"123","abc"]
        self.formas_esperadas = {
            FormaPagamentoStr.DINHEIRO: PagamentoDinheiro,
            FormaPagamentoStr.BOLETO: PagamentoBoleto,
            FormaPagamentoStr.CARTAO_CREDITO: PagamentoCartaoCredito,
            FormaPagamentoStr.CARTAO_DEBITO: PagamentoCartaoDebito,
            FormaPagamentoStr.PIX: PagamentoPix
        }

    def test_init_pedido_sucesso(self) -> None:
        """
        verifica que a criação de pedido esta funcionando para toda formas de pagamento e com
        valor int e float
        """        
        for forma_enum, classe_esperada in self.formas_esperadas.items():
            with self.subTest(forma_pagamento=forma_enum):
                Pedido(forma_enum, self.valor_valido_float)
                Pedido(forma_enum, self.valor_valido_int)
                instancia = FabricaPagamento.criar_pagamento(forma_enum.value)
                self.assertIsInstance(instancia, classe_esperada)
    
    def test_init_valor_pedido_falha(self):
        #verifica que irá levantar falha com valores inválidos para valor
        for valor in self.valores_invalidos:
            with self.subTest(valor=valor):
                with self.assertRaises(ValueError):
                    Pedido(FormaPagamentoStr.DINHEIRO,valor)

    def test_init_forma_pagamento_falha(self) -> None:
        #verifica que irá levantar falha com valores inválidos para forma de pagamento
        for valor in self.valores_invalidos:
            with self.subTest(valor=valor):
                with self.assertRaises(ValueError):
                    Pedido(valor,self.valor_valido_float)


    def test_fechar_pedido_sucesso(self) -> None:
        #verifica que o metodo fechar pedido esta funcionando corretamente.
        pedido = Pedido(FormaPagamentoStr.BOLETO,self.valor_valido_float)
        buffer = io.StringIO()

        with redirect_stdout(buffer):
            pedido.fechar_pedido()
            
        saida = buffer.getvalue()

        self.assertIn(f"Pedido efetuado no valor de: {self.valor_valido_float}.",saida)
        self.assertIn(f"{f"Processando pagamento no valor de: R${self.valor_valido_float} em boleto"}",saida)



if __name__ == "__main__":
    unittest.main()