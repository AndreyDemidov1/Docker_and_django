from django.urls import path
from . import views

app_name = 'furniture'

urlpatterns = [
    path('', views.furniture_list, name='list'),
    path('<int:pk>/', views.furniture_detail, name='detail'),
    path('create/', views.furniture_create, name='create'),
    path('<int:pk>/update/', views.furniture_update, name='update'),
    path('<int:pk>/delete/', views.furniture_delete, name='delete'),
    path('categories/', views.category_list, name='category_list'),
    path('categories/create/', views.category_create, name='category_create'),
    path('categories/<int:pk>/update/', views.category_update, name='category_update'),
    path('categories/<int:pk>/delete/', views.category_delete, name='category_delete'),
    path('api/furniture/', views.furniture_api, name='api_furniture'),
]
