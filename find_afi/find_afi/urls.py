from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('configuracoes/', views.configuracoes, name='configuracoes'),
    path('explorar/', views.explorar, name='explorar'),
    path('img/<str:filename>', views.image, name='images'),
    path('thumbnail/<str:filename>', views.thumbnail, name='thumbnail'),
    
    path('list/<str:path_name>', views.list_files, name='listar_arquivos'),
    path('player/<str:path>/<str:filename>', views.player, name='player'),
    path("stream/<path:path_name>/<path:file_name>/", views.stream, name="stream"),
]
