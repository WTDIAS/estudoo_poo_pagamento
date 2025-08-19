
from src.formas_pagamento import (
    PagamentoBoleto,
    PagamentoCartaoCredito,
    PagamentoCartaoDebito,
    PagamentoDinheiro,
    PagamentoPix
)


class FabricaPagamento:
    @staticmethod
    def criar_pagamento(tipo_str:str):
        if not isinstance(tipo_str,str) or not tipo_str.strip():
            raise ValueError(f"Tipo de pagamento {tipo_str} inválido.")
        if tipo_str == "boleto":
            return PagamentoBoleto()
        elif tipo_str == "cartao_credito":
            return PagamentoCartaoCredito()
        elif tipo_str == "cartao_debito":
            return PagamentoCartaoDebito()
        elif tipo_str == "dinheiro":
            return PagamentoDinheiro()
        elif tipo_str == "pix":
            return PagamentoPix()
        else:
            raise ValueError(f"Tipo de pagamento {tipo_str} não reconhecido.")
        