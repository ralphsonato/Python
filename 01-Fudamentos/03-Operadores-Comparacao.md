# Operadores de Comparação

Os **operadores de comparação** avaliam condições e comparam valores, retornando um booleano (`True` ou `False`) de acordo com a condição. São essenciais para controlar o fluxo de um programa, como em estruturas condicionais e loops.

| Operador | Símbolo | Descrição | Exemplo | Resultado |
| --- | --- | --- | --- | --- |
| Igual a | `==` | Verifica se dois valores são iguais | `5 == 5` | `True` |
| Diferente de | `!=` | Verifica se dois valores são diferentes | `5 != 3` | `True` |
| Maior que | `>` | Verifica se o valor da esquerda é maior | `5 > 3` | `True` |
| Menor que | `<` | Verifica se o valor da esquerda é menor | `3 < 5` | `True` |
| Maior ou igual a | `>=` | Verifica se o valor da esquerda é maior ou igual | `5 >= 5` | `True` |
| Menor ou igual a | `<=` | Verifica se o valor da esquerda é menor ou igual | `3 <= 5` | `True` |

Esses operadores aparecem junto com `if`, `elif` e `else` para tomar decisões no programa:

```python
idade = 18
if idade >= 18:
    print("Pode votar.")
else:
    print("Ainda não pode votar.")
```
