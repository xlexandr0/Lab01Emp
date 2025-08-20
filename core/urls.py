from django.urls import path
from . import views

urlpatterns = [
    path('', views.item_list, name='item_list'),
    path("categories/", views.category_list, name="category_list"),
]
