# How to connect to an API using Python


import requests

base_url = "https://pokeapi.co/api/v2/"

def get_pokemon_info(name):
    url = f"{base_url}/pokemon/{name}"
    resoponse = requests.get(url)
    
    if resoponse.status_code == 200:
       pokemoon_data = resoponse.json()
       return pokemoon_data
    else:
        print(f"Error: {resoponse.status_code}")


pokemoon_name = "Typhlosion"
pokemon_info = get_pokemon_info(pokemoon_name)
# print(pokemon_info)

if pokemon_info:
    print(f"Name: {pokemon_info['name'].capitalize()}")
    print(f"ID: {pokemon_info['id']}")
    print(f"Height: {pokemon_info['height']}")
    print(f"Weight: {pokemon_info['weight']}")
