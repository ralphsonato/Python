# Download de Arquivos

```python
import requests

url = 'https://download.sysinternals.com/files/PSTools.zip'
resposta = requests.get(url, allow_redirects=True, timeout=10)
resposta.raise_for_status()  # Estoura erro se o download falhar

with open('PSTools.zip', 'wb') as arquivo:
    arquivo.write(resposta.content)
```

