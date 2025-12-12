from django.urls import path
from . import views

urlpatterns = [
    path('', views.enter_name, name='home'),
    path('play/', views.play_game, name='play'),
    path('submit/', views.submit_word, name='submit_word'),
    path('result/', views.result, name='result'),
]
