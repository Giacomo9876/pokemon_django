from django.urls import path
from .views import index, pokemon_detail, PokemonListView, aggiungi_pokemon, combattimento_view

app_name = 'pokemonapi'

urlpatterns = [

    path("index/", index, name="index"),
    path("pokemons/", PokemonListView.as_view(), name="pokemon_list"),
    path("pokemons/<int:pk>/", pokemon_detail, name="pokemon_detail"),
    path("aggiungi_pokemon/", aggiungi_pokemon, name="aggiungi_pokemon"),
    path("combatti/", combattimento_view, name="combattimento_view"),
    

]