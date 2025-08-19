
from abc import ABC, abstractmethod


class ProcessarPagamento(ABC):
    @abstractmethod
    def processar_pagamento(self, valor:float) -> None:
        pass


class PagamentoDinheiro(ProcessarPagamento):
    def processar_pagamento(self, valor:float) -> str:
        return(f"Processando pagamento no valor de: R${valor} em dinheiro")
    
class PagamentoPix(ProcessarPagamento):
    def processar_pagamento(self, valor:float) -> str:
        return(f"Processando pagamento no valor de: R${valor} em PIX")
    
class PagamentoCartaoCredito(ProcessarPagamento):
    def processar_pagamento(self, valor:float) -> str:
        return(f"Processando pagamento no valor de: R${valor} em cartão de crédito")
    
class PagamentoCartaoDebito(ProcessarPagamento):
    def processar_pagamento(self, valor:float) -> str:
        return(f"Processando pagamento no valor de: R${valor} em cartão de débito")
    
class PagamentoBoleto(ProcessarPagamento):
    def processar_pagamento(self, valor:float) -> str:
        return(f"Processando pagamento no valor de: R${valor} em boleto")