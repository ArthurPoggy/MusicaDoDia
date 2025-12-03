from django.contrib import admin

from .models import EntradaMusical


@admin.register(EntradaMusical)
class EntradaMusicalAdmin(admin.ModelAdmin):
    list_display = ('data', 'nome_musica', 'artistas')
    search_fields = ('nome_musica', 'artistas')
    ordering = ('-data',)
