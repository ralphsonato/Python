# Download de Arquivos

```python
import requests

url = 'https://download.sysinternals.com/files/PSTools.zip'
resposta = requests.get(url, allow_redirects=True, timeout=10)
resposta.raise_for_status()  # Estoura erro se o download falhar

with open('PSTools.zip', 'wb') as arquivo:
    arquivo.write(resposta.content)
```

Corrigi aqui dois problemas que o script original tinha: sem `timeout`, uma conexão travada deixa o script pendurado pra sempre; sem `raise_for_status()`, um erro HTTP (404, 500) passa batido e eu acabo salvando uma página de erro como se fosse o arquivo.
