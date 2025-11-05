from django.shortcuts import render
from .models import Pokemon
from django.views.generic import ListView, DateDetailView
import requests

import random

def index(request):
    pokemon_count = Pokemon.objects.count()
    return render(request, 'pokemonapi/index.html', {
        'pokemon_count': pokemon_count
    })


# def pokemon_list(request):
#     pokemons = Pokemon.objects.all()
#     return render(request, 'pokemonapi/pokemon_list.html', {'pokemons': pokemons})


class PokemonListView(ListView):
    model = Pokemon
    template_name = 'pokemonapi/pokemon_list.html'
    context_object_name = 'pokemon'

def pokemon_detail(request, pk):
    pokemon = Pokemon.objects.get(pk=pk)
    return render(request, 'pokemonapi/pokemon_detail.html', {'pokemon': pokemon})


def aggiungi_pokemon(request):
    
    message = None
    pokemon_aggiunto = None

    if request.method == "POST":
        nome_pokemon = request.POST.get('nome_pokemon').lower()
        url = f'https://pokeapi.co/api/v2/pokemon/{nome_pokemon}'
        response = requests.get(url)

        print(response.status_code)
        print(response.json())
        print(type(response))

        if response.status_code == 200:
            data = response.json()
            pokemon_id = data['id']
            nome = data['name']
            vita = data['stats'][0]['base_stat']
            attacco = data['stats'][1]['base_stat']
            difesa = data['stats'][2]['base_stat']
            attacco_speciale = data['stats'][3]['base_stat']
            difesa_speciale = data['stats'][4]['base_stat']
            velocita = data['stats'][5]['base_stat']
            url_immagine = data['sprites']['front_default']

            pokemon, created = Pokemon.objects.get_or_create(
                pokemon_id=pokemon_id,
                defaults={
                    'nome': nome,
                    'vita': vita,
                    'attacco': attacco,
                    'difesa': difesa,
                    'attacco_speciale': attacco_speciale,
                    'difesa_speciale': difesa_speciale,
                    'velocita': velocita,
                    'url_immagine': url_immagine
                }
            )

            if created:
                message = f'Pokémon {nome.capitalize()} aggiunto con successo!'
                pokemon_aggiunto = pokemon
            else:
                message = f'Il Pokémon {nome.capitalize()} esiste già nel database.'
                pokemon_aggiunto = pokemon
        else:
            message = 'Pokémon non trovato. Per favore, controlla il nome e riprova.'
    
    return render(request, 'pokemonapi/aggiungi_pokemon.html', {'message': message, 'pokemon_aggiunto': pokemon_aggiunto})
            
 
def combattimento_view(request):

    pokemon = Pokemon.objects.count()

    if pokemon < 2:
        message = 'Non ci sono abbastanza Pokémon per un combattimento. Aggiungi più Pokémon.'
        return render(request, 'pokemonapi/aggiungi_pokemon.html', {'message': message})
    
    prendo_tutti_i_pokemon = list(Pokemon.objects.all())
    pokemon1, pokemon2 = random.sample(prendo_tutti_i_pokemon, 2)

    stats_pokemon_1 = pokemon1.combattimento()
    stats_pokemon_2 = pokemon2.combattimento()

    if stats_pokemon_1 > stats_pokemon_2:
        vincitore = pokemon1
        perdente = pokemon2
        differenza = stats_pokemon_1 - stats_pokemon_2
    elif stats_pokemon_2 > stats_pokemon_1:
        vincitore = pokemon2
        perdente = pokemon1
        differenza = differenza = stats_pokemon_2 - stats_pokemon_1
    else:
        vincitore = None
        perdente = None
        differenza = 0

    return render(request, 'pokemonapi/combattimento.html', {
        'pokemon1': pokemon1, 'pokemon2': pokemon2, 
        "stats_pokemon_1": stats_pokemon_1, 
        "stats_pokemon_2": stats_pokemon_2,
        'vincitore': vincitore, 'perdente': perdente,
        'differenza': differenza,
    })