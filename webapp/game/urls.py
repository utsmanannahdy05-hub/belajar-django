from django.urls import path
from . import views

urlpatterns = [

    #halaman awal
    path('', views.index),
    #halaman moba/ = MOBILE LEGENDS
    path('moba/', views.moba_view),
    #halaman genshin/ = GENSHIN IMPACT
    path('genshin/', views.genshin_view),
]