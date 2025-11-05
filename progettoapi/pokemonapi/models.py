from django.db import models


class Pokemon(models.Model):
    nome = models.CharField(max_length=100)
    pokemon_id = models.IntegerField(unique=True)
    vita = models.IntegerField()
    attacco = models.IntegerField()
    difesa = models.IntegerField()
    difesa_speciale = models.IntegerField()
    attacco_speciale = models.IntegerField()
    velocita = models.IntegerField()
    url_immagine = models.URLField()

    def __str__(self):
        return self.nome.capitalize()
    
    def combattimento(self):
        return self.attacco + self.attacco_speciale + self.difesa + self.difesa_speciale