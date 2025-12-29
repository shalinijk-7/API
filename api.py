import requests
import json
from tabulate import tabulate
def define_api_interface():
   print("\n---defining API interface---\n")
   api_url= "https://api.openweathermap.org/data/2.5/weather"
   supported_methods = ["GET"]
   print(f"API Endpoint: {api_url}")
   print(f"Supported Methods: {supported_methods}")
def remote_api_example():
    print("\n---remote API example---\n")
    url_age = "https://api.agify.io?name=michael"
    try:
        response = requests.get(url_age)
        response.raise_for_status()
        data = response.json()
        print("Agify API Response(predict age):")
        print(tabulate(data.items(), headers=["Field", "Value"]))
    except requests.exceptions.RequestException as e:
        print(f"Error fetching Agify API: ",{e})
        url_crypto = "https://api.coingecko.com/api/v3/simple/price?ids=bitcoin&vs_currencies=usd"
        try:
            response = requests.get(url_crypto)
            response.raise_for_status()
            crypto_data = response.json()
            print("\nCoingecko API Response(bitcoin price USD):")
            print(tabulate(crypto_data['bitcoin'].items(), headers=["Currency", "Price"]))
        except requests.exceptions.RequestException as e:
            print(f"Error fetching Coingecko API: ",{e})
        url_covid="https://disease.sh/v3/covid-19/all"
        