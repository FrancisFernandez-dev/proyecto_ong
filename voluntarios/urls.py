from django.urls import path
from . import views

urlpatterns = [
    path('', views.inicio, name='inicio'),

    # voluntarios
    path('voluntarios/', views.lista_voluntarios, name='lista_voluntarios'),
    path('voluntarios/crear/', views.crear_voluntario, name='crear_voluntario'),
    path('voluntarios/<int:id>/editar/', views.editar_voluntario, name='editar_voluntario'),
    path('voluntarios/<int:id>/eliminar/', views.eliminar_voluntario, name='eliminar_voluntario'),

    # eventos
    path('eventos/', views.lista_eventos, name='lista_eventos'),
    path('eventos/crear/', views.crear_evento, name='crear_evento'),
    path('eventos/<int:id>/editar/', views.editar_evento, name='editar_evento'),
    path('eventos/<int:id>/eliminar/', views.eliminar_evento, name='eliminar_evento'),
]