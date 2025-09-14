# How to connect to an API using Python.
# https://developer.mozilla.org/en-US/docs/Web/HTTP/Status
# https://pokeapi.co/

import requests

base_url = "https://pokeapi.co/api/v2/"

def get_pokemon_info(name):
    url = f"{base_url}/pokemon/{name}"
    response = requests.get(url)
    # print(response)

    if response.status_code == 200:
        pokemon_data = response.json()
        return pokemon_data
        # print(pokemon_data)
        # print("Okay and data retrived")
    else:
        print(f"Failed to retrieve the data {response.status_code}")

pokemon_name = "typhlosion"
pokemon_info = get_pokemon_info(pokemon_name)

if pokemon_info:
    print(f"{pokemon_info["name"].capitalize()}")
    print(f"{pokemon_info["id"]}")
    print(f"{pokemon_info["height"]}")
    print(f"{pokemon_info["weight"]}")