# Loops

Loops repetem um bloco de código várias vezes — úteis para tarefas repetitivas. Python tem dois tipos principais.

## 1. For

Itera sobre uma sequência (lista, string, range) e executa o bloco para cada elemento.

```python
for i in range(5):  # Vai de 0 a 4
    print("Iteração:", i)
```

Saída:

```
Iteração: 0
Iteração: 1
Iteração: 2
Iteração: 3
Iteração: 4
```

## 2. While

Continua executando enquanto a condição for `True`.

```python
contador = 0
while contador < 5:  # Continua enquanto 'contador' for menor que 5
    print("Contador:", contador)
    contador += 1  # Incrementa pra evitar loop infinito
```

Saída:

```
Contador: 0
Contador: 1
Contador: 2
Contador: 3
Contador: 4
```

**Diferença principal:** uso `for` quando sei de antemão quantas iterações vão rolar (percorrer uma lista, um range fixo); uso `while` quando o número de iterações depende de uma condição que pode mudar durante a execução.
