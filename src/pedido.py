from src.fabrica_pagamento import FabricaPagamento
from src.utilitarios import FormaPagamentoStr

class Pedido:
    def __init__(self,forma_pagamento_str:FormaPagamentoStr,valor:float):
        self.valor = valor
        self.forma_pagamento_str = forma_pagamento_str

    @property
    def valor(self) -> float:
        return self._valor
    
    @valor.setter
    def valor(self,valor:float) -> None:
        if not isinstance(valor,(float,int)):
            raise ValueError(f"Valor informado: {valor} não é um float nem int.")
        elif valor < 1:
            raise ValueError(f"Valor informado: {valor} deve ser maior que 1")
        self._valor = valor

    @property
    def forma_pagamento_str(self) -> FormaPagamentoStr:
        return self._tipo_pagamento
    
    @forma_pagamento_str.setter
    def forma_pagamento_str(self,valor:FormaPagamentoStr) -> None:
        if not isinstance(valor,FormaPagamentoStr):
            raise ValueError(f"Tipo de pagamento {valor} inválido. Type: {type(valor)}")
        self._tipo_pagamento = valor


    def fechar_pedido(self) -> None:
        valor_formatado = f"{self.valor:.2f}"
        forma_pagamento = FabricaPagamento.criar_pagamento(self.forma_pagamento_str.value)
        print(f"Pedido efetuado no valor de: {valor_formatado}.")
        print(f"{forma_pagamento.processar_pagamento(valor_formatado)}")