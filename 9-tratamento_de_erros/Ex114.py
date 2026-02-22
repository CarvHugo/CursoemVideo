import requests
from requests import RequestException

try:
    resposta = requests.get("https://www.pudim.com.br")
except RequestException:
    print('\033[31mNão foi possível acessar o site.\033[m')
else:
    print('\033[32mO site está acessível no momento!\033[m')