from django import forms


class SpotifyBuscaForm(forms.Form):
    termo = forms.CharField(
        label='Buscar no Spotify',
        max_length=120,
        required=False,
        widget=forms.TextInput(
            attrs={
                'placeholder': 'Nome do artista, faixa ou playlist',
                'class': 'form-control',
            }
        ),
    )


class RegistrarMusicaForm(forms.Form):
    data = forms.DateField(widget=forms.HiddenInput())
    spotify_track_id = forms.CharField(widget=forms.HiddenInput())
    nome_musica = forms.CharField(widget=forms.HiddenInput())
    artistas = forms.CharField(widget=forms.HiddenInput())
    album = forms.CharField(required=False, widget=forms.HiddenInput())
    spotify_url = forms.URLField(widget=forms.HiddenInput())
    preview_url = forms.CharField(required=False, widget=forms.HiddenInput())
    imagem_album = forms.URLField(required=False, widget=forms.HiddenInput())
