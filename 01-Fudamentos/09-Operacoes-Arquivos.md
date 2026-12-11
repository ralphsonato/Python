# Operações com Arquivos

Python tem funções nativas para ler, escrever e adicionar conteúdo a arquivos.

## Lendo um arquivo

```python
# Abre o arquivo em modo leitura
with open('sites.txt', 'r') as arquivo:
    for linha in arquivo:
        print(linha.strip())  # strip() remove espaços e quebras de linha extras
```

- **Uso típico**: importar uma lista de sites para enumeração ou análise.
- Abro o arquivo com `open()`, o parâmetro `"r"` é de "read". Também dá pra usar `readlines()` pra percorrer cada linha como item de uma lista.

## Escrevendo em um arquivo

```python
# Abre o arquivo em modo escrita
with open('resultado.txt', 'w') as arquivo:
    arquivo.write('Scan concluído com sucesso!\n')
    arquivo.write('Vulnerabilidades encontradas: 3\n')
```

- **Uso típico**: salvar o resultado de um scan de vulnerabilidade.
- **Atenção**: o modo `'w'` sobrescreve o conteúdo do arquivo.

## Adicionando a um arquivo (append)

```python
# Abre o arquivo em modo append
with open('resultado.txt', 'a') as arquivo:
    arquivo.write('Site: example.com - Status: Seguro\n')
```

**Uso típico**: logar resultados de scan continuamente, sem apagar o que já tem.

## Lendo e escrevendo arquivos binários

Para arquivos como imagens ou binários compilados, uso os modos `'rb'` ou `'wb'`.

```python
# Lendo um arquivo binário (ex: uma imagem)
with open('imagem.jpg', 'rb') as arquivo:
    dados = arquivo.read()

# Escrevendo dados binários
with open('copia.jpg', 'wb') as arquivo:
    arquivo.write(dados)
```
