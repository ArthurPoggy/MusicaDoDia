from django.db import models


class EntradaMusical(models.Model):
    """Registro de música favorita para um determinado dia."""

    data = models.DateField(unique=True)
    spotify_track_id = models.CharField(max_length=64)
    nome_musica = models.CharField(max_length=255)
    artistas = models.CharField(max_length=255)
    album = models.CharField(max_length=255, blank=True)
    spotify_url = models.URLField()
    preview_url = models.URLField(blank=True)
    imagem_album = models.URLField(blank=True)
    criado_em = models.DateTimeField(auto_now_add=True)
    atualizado_em = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-data']
        verbose_name = 'Entrada musical'
        verbose_name_plural = 'Entradas musicais'

    def __str__(self) -> str:
        return f'{self.data}: {self.nome_musica} - {self.artistas}'
