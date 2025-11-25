from django.urls import path
from . import views, forms


urlpatterns = [
    path('', views.home),
    path('dishes/<str:dish>', views.menuitems),
    path('home', views.form_view),
    path('display_date', views.display_date, name='display_date'),
    path('menu/', views.menu, name='menu'),
    path('about/', views.about),
    path('menu/', views.menu),
    path('menu_cards/', views.menu_by_id)
]