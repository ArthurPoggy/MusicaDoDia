from django.urls import path

from . import views

app_name = 'diario'

urlpatterns = [
    path('', views.calendario, name='calendario'),
    path('<int:ano>/<int:mes>/<int:dia>/', views.dia_detalhe, name='dia'),
]
