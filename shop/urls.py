from django.urls import path
from . import views

app_name = 'shop'

urlpatterns = [
    path('', views.recommend_view, name='recommend'),
    path('api/', views.recommend_api, name='recommend_api'),
]
