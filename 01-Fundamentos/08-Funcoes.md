# Funções

Uma **função** é um bloco de código reutilizável, que posso chamar quantas vezes precisar. Evita repetição e deixa o código mais organizado.

**Exemplo 1 — cálculo de distância entre dois pontos:**

```python
def calcular_distancia(x1, y1, x2, y2):
    distancia = ((x2 - x1)**2 + (y2 - y1)**2)**0.5
    return distancia

print(calcular_distancia(1, 2, 4, 6))  # Saída: 5.0
```

**Exemplo 2 — saída condicional:**

```python
def saudar_usuario(nome, eh_admin):
    if eh_admin:
        print(f"Bem-vindo, Admin {nome}!")
    else:
        print(f"Olá, {nome}!")

saudar_usuario("Alice", True)   # Saída: Bem-vindo, Admin Alice!
saudar_usuario("Bob", False)    # Saída: Olá, Bob!
```

Estrutura de uma função:

```python
def nome_da_funcao(parametros):
    # Bloco de código (instruções)
    return resultado  # Opcional: retorna um valor
```

Exemplo simples:

```python
def saudar(nome):
    print("Olá " + nome + "! Prazer em te conhecer.")

saudar("Ben")  # Saída: Olá Ben! Prazer em te conhecer.
```

- O `def` marca o início da função, seguido do nome que eu escolho (aqui, `saudar`).
- Os parênteses `()` guardam os parâmetros — os valores que passo para a função usar. Aqui, é um nome.
- Os dois pontos `:` marcam o fim do cabeçalho da função. Tudo que vem indentado depois pertence ao corpo da função, igual no `if`.

**Chamando a função:** basta usar o nome seguido de parênteses, passando os argumentos que ela espera.
