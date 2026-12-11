# Imports e Bibliotecas

Importar uma biblioteca é como ganhar acesso a um conjunto de funções, classes ou variáveis prontas pra tarefas específicas, sem precisar escrever tudo do zero. A biblioteca `datetime`, por exemplo, já traz ferramentas pra lidar com datas e horários.

```python
import datetime

data_atual = datetime.datetime.now()
print("Data e hora atual:", data_atual)
```

## Importando só o que preciso

```python
from datetime import datetime

data_atual = datetime.now()
print("Data e hora atual:", data_atual)
```

## Usando um apelido (alias)

```python
import datetime as dt

data_atual = dt.datetime.now()
print("Data e hora atual:", data_atual)
```

## Bibliotecas que uso mais

1. **Data e hora**: `datetime`, `time`.
2. **Matemática**: `math` — ex.: `math.sqrt(16)` → `4.0`
3. **Requisições web**: `requests`

```python
import requests
resposta = requests.get('https://example.com', timeout=5)
print(resposta.text)
```

4. **Manipulação de dados**: `pandas` — tratar e analisar datasets grandes.
5. **Segurança ofensiva**: `scapy` — criação e manipulação de pacotes de rede; e o [pwntools](https://docs.pwntools.com/en/stable/), biblioteca voltada pra CTF e desenvolvimento de exploits.

Muita coisa já vem embutida na linguagem, mas bibliotecas de terceiros preciso instalar com o `pip` (o gerenciador de pacotes do Python). Pra instalar o `scapy`, por exemplo: `pip install scapy`.
