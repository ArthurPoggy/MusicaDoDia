from __future__ import annotations

import calendar
from datetime import date

from django.contrib import messages
from django.core.exceptions import ImproperlyConfigured
from django.shortcuts import redirect, render
from django.urls import reverse
from django.utils import timezone

from .forms import RegistrarMusicaForm, SpotifyBuscaForm
from .models import EntradaMusical
from .services import SpotifyTrack, buscar_faixas

MESES_PT = [
    '',
    'Janeiro',
    'Fevereiro',
    'Março',
    'Abril',
    'Maio',
    'Junho',
    'Julho',
    'Agosto',
    'Setembro',
    'Outubro',
    'Novembro',
    'Dezembro',
]

try:
    from spotipy.exceptions import SpotifyException
except Exception:  # pragma: no cover - fallback quando a lib muda
    SpotifyException = Exception


def calendario(request):
    hoje = timezone.localdate()
    ano = int(request.GET.get('ano', hoje.year))
    mes = int(request.GET.get('mes', hoje.month))

    calendario_mes = calendar.Calendar(firstweekday=6)  # semana começa no domingo
    entradas = {
        entrada.data: entrada
        for entrada in EntradaMusical.objects.filter(data__year=ano, data__month=mes)
    }
    semanas = []
    for semana in calendario_mes.monthdatescalendar(ano, mes):
        semana_dias = []
        for dia in semana:
            semana_dias.append(
                {
                    'data': dia,
                    'no_mes': dia.month == mes,
                    'entrada': entradas.get(dia),
                    'is_hoje': dia == hoje,
                }
            )
        semanas.append(semana_dias)

    contexto = {
        'ano': ano,
        'mes': mes,
        'semanas': semanas,
        'mes_nome': MESES_PT[mes],
        'hoje': hoje,
        'anterior': _adjacent_month(ano, mes, -1),
        'proximo': _adjacent_month(ano, mes, 1),
    }
    return render(request, 'diario/calendario.html', contexto)


def dia_detalhe(request, ano: int, mes: int, dia: int):
    data_escolhida = date(year=ano, month=mes, day=dia)
    entrada = EntradaMusical.objects.filter(data=data_escolhida).first()

    if request.method == 'POST':
        form = RegistrarMusicaForm(request.POST)
        if form.is_valid():
            dados = form.cleaned_data
            entrada, _ = EntradaMusical.objects.update_or_create(
                data=dados['data'],
                defaults={
                    'spotify_track_id': dados['spotify_track_id'],
                    'nome_musica': dados['nome_musica'],
                    'artistas': dados['artistas'],
                    'album': dados.get('album', ''),
                    'spotify_url': dados['spotify_url'],
                    'preview_url': dados.get('preview_url', ''),
                    'imagem_album': dados.get('imagem_album', ''),
                },
            )
            messages.success(request, 'Música registrada com sucesso!')
            return redirect(
                reverse('diario:dia', kwargs={'ano': ano, 'mes': mes, 'dia': dia})
            )
        messages.error(request, 'Não foi possível salvar a música selecionada.')
    else:
        form = RegistrarMusicaForm(initial={'data': data_escolhida})

    busca_form = SpotifyBuscaForm(request.GET or None)
    termo_busca = ''
    if busca_form.is_valid():
        termo_busca = busca_form.cleaned_data.get('termo') or ''

    faixas: list[SpotifyTrack] = []
    erro_spotify = ''
    try:
        termo_para_busca = termo_busca or 'Top Brasil'
        faixas = buscar_faixas(termo_para_busca)
    except ImproperlyConfigured:
        erro_spotify = (
            'Configure as variáveis SPOTIFY_CLIENT_ID e SPOTIFY_CLIENT_SECRET antes de '
            'buscar músicas.'
        )
    except SpotifyException:
        erro_spotify = 'Não foi possível se conectar ao Spotify agora. Tente novamente.'

    contexto = {
        'data_selecionada': data_escolhida,
        'entrada': entrada,
        'form': form,
        'busca_form': busca_form,
        'faixas': faixas,
        'erro_spotify': erro_spotify,
        'termo_utilizado': termo_busca or 'Top Brasil',
    }
    return render(request, 'diario/dia.html', contexto)


def _adjacent_month(ano: int, mes: int, delta: int) -> dict[str, int]:
    novo_mes = mes + delta
    novo_ano = ano
    if novo_mes < 1:
        novo_mes = 12
        novo_ano -= 1
    elif novo_mes > 12:
        novo_mes = 1
        novo_ano += 1
    return {'ano': novo_ano, 'mes': novo_mes}
