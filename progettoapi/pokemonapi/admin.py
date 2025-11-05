from django.contrib import admin
from .models import Pokemon
from django.utils.html import format_html

@admin.register(Pokemon)
class PokemonAdmin(admin.ModelAdmin):
    list_display = ('pokemon_image_thumb', 'pokemon_id', 'nome', 'vita', 'attacco', 'difesa', 'attacco_speciale', 'difesa_speciale', 'velocita')
    
    search_fields = ('nome', 'pokemon_id')
    
    list_filter = ('vita', 'attacco', 'difesa')

    ordering = ('pokemon_id',)

    list_per_page = 25

    # fields = [
    #     'pokemon_id', 
    #     'nome', 
    #     'vita', 
    #     'attacco', 
    #     'difesa',
    # ]

    fieldsets = (
        ('Base Information', {
            'fields': ('pokemon_id', 'nome', 'url_immagine')
        }),
        ('Stats', {
            'fields': ('vita', 'attacco', 'difesa', 'attacco_speciale', 'difesa_speciale', 'velocita')
        }),
    )

    readonly_fields = ('pokemon_image_thumb',)

    def pokemon_image_thumb(self, obj):
        if obj.url_immagine:
            return format_html('<img src="{}" width="75" height="75" />', obj.url_immagine)
        return "-"