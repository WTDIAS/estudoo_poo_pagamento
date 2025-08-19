from enum import Enum

class FormaPagamentoStr(Enum):
   BOLETO = "boleto"
   CARTAO_CREDITO = "cartao_credito"
   CARTAO_DEBITO = "cartao_debito"
   DINHEIRO = "dinheiro"
   PIX = "pix"
