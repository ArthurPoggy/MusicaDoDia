from __future__ import annotations

from dataclasses import dataclass
from typing import List

from django.conf import settings
from django.core.exceptions import ImproperlyConfigured
import spotipy
from spotipy.oauth2 import SpotifyClientCredentials


def _build_client() -> spotipy.Spotify:
    if not settings.SPOTIFY_CLIENT_ID or not settings.SPOTIFY_CLIENT_SECRET:
        raise ImproperlyConfigured(
            'Defina SPOTIFY_CLIENT_ID e SPOTIFY_CLIENT_SECRET no ambiente.'
        )
    auth_manager = SpotifyClientCredentials(
        client_id=settings.SPOTIFY_CLIENT_ID,
        client_secret=settings.SPOTIFY_CLIENT_SECRET,
    )
    return spotipy.Spotify(auth_manager=auth_manager)


@dataclass
class SpotifyTrack:
    track_id: str
    name: str
    artists: str
    album: str
    spotify_url: str
    preview_url: str
    image_url: str


def buscar_faixas(termo: str, limit: int = 12) -> List[SpotifyTrack]:
    """Busca faixas no Spotify pelo termo informado."""
    client = _build_client()
    results = client.search(q=termo or 'Top Hits', limit=limit, type='track')
    tracks = []
    for item in results['tracks']['items']:
        image_url = ''
        album_images = item['album'].get('images')
        if album_images:
            image_url = album_images[0]['url']
        track = SpotifyTrack(
            track_id=item['id'],
            name=item['name'],
            artists=', '.join(artist['name'] for artist in item['artists']),
            album=item['album']['name'],
            spotify_url=item['external_urls']['spotify'],
            preview_url=item.get('preview_url') or '',
            image_url=image_url,
        )
        tracks.append(track)
    return tracks
