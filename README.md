
# 💳 Estudo de POO em Python – Sistema de Pagamentos

Este projeto é um exemplo prático do uso de **Programação Orientada a Objetos (POO)** em Python, aplicando conceitos de **Factory**, **Enum**, abstração e testes unitários.  
O sistema simula o fechamento de pedidos com diferentes formas de pagamento.

## 🚀 Conceitos abordados
- **Enum** para padronizar formas de pagamento
- **Factory** para criação de objetos de pagamento dinamicamente
- **Abstração** com classes e métodos abstratos
- **Herança** para especialização das formas de pagamento
- **Encapsulamento** com validações em propriedades
- **Testes unitários com `unittest`**

---

## 📂 Estrutura do projeto
```

poo\_pagamentos/
│
├── src/
│   ├── **init**.py
│   ├── fabrica\_pagamento.py   # Implementa o Factory Method
│   ├── formas\_pagamento.py    # Define as formas de pagamento (abstração e herança)
│   ├── pedido.py              # Classe Pedido que utiliza o Factory para processar pagamentos
│   ├── utilitarios.py         # Enum para formas de pagamento
│   ├── main.py                # Execução principal
│
├── tests/
│   ├── **init**.py
│   ├── test\_fabrica\_pagamento.py
│   ├── test\_formas\_pagamento.py
│   ├── test\_pedido.py
│
├── .gitignore
├── README.md

````

---

## 🛠️ Tecnologias utilizadas
- **Python 3.10+**
- **unittest** (biblioteca padrão do Python para testes)

---

## 📜 Como executar o projeto

### Executar o código principal
```bash
python src/main.py
````

---

## 🧪 Executando os testes

Para rodar os testes, basta executar o arquivo de testes diretamente:

```bash
python tests/test_fabrica_pagamento.py
python tests/test_formas_pagamento.py
python tests/test_pedido.py
```

Como cada script contém:

```
if __name__ == "__main__":
    unittest.main()
```

Os testes serão executados automaticamente.

---

## 📌 Funcionalidades principais

* **Classe `FormaPagamentoStr` (Enum)**

  * Define os tipos possíveis de pagamento: boleto, cartão crédito, cartão débito, dinheiro e PIX.

* **Classe `ProcessarPagamento` (abstrata)**

  * Define a interface para todas as formas de pagamento.

* **Classes concretas (`PagamentoDinheiro`, `PagamentoPix`, `PagamentoCartaoCredito`, `PagamentoCartaoDebito`, `PagamentoBoleto`)**

  * Implementam a interface de processamento de pagamento.

* **Classe `FabricaPagamento`**

  * Cria instâncias das classes de pagamento dinamicamente conforme o tipo solicitado.

* **Classe `Pedido`**

  * Valida o valor e a forma de pagamento.
  * Usa a fábrica para processar o pagamento.
  * Exibe a confirmação do pedido.

---

## 📷 Exemplo de uso

```python
from src.pedido import Pedido
from src.utilitarios import FormaPagamentoStr

pedido1 = Pedido(FormaPagamentoStr.BOLETO, 9.99)
pedido1.fechar_pedido()

pedido2 = Pedido(FormaPagamentoStr.CARTAO_CREDITO, 100)
pedido2.fechar_pedido()
```

### 💡 Saída esperada:

```
Pedido efetuado no valor de: 9.99.
Processando pagamento no valor de: R$9.99 em boleto

Pedido efetuado no valor de: 100.00.
Processando pagamento no valor de: R$100.00 em cartão de crédito
```

---

## 📄 Licença

Este projeto está sob a licença MIT.
Sinta-se à vontade para utilizar, modificar e distribuir.

---

✍️ **Autor:** Waldir Tiago Dias \
💬 Projeto criado para fins de estudo e prática de POO em Python.
