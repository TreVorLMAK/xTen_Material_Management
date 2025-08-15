from django.urls import path
from . import views

app_name = 'materials'

urlpatterns = [
    # Dashboard
    path('', views.dashboard, name='dashboard'),
    # Material CRUD
    path('materials/', views.material_list, name='material_list'),
    path('materials/create/', views.material_create, name='material_create'),
    path('materials/<int:pk>/', views.material_detail, name='material_detail'),
    path('materials/<int:pk>/edit/', views.material_edit, name='material_edit'),
    path('materials/<int:pk>/delete/', views.material_delete, name='material_delete'),
    # Transaction CRUD
    path('transactions/', views.transaction_list, name='transaction_list'),
    path('transactions/create/', views.transaction_create, name='transaction_create'),
    path('transactions/<int:pk>/', views.transaction_detail, name='transaction_detail'),
    # API endpoints
    path(
        'api/materials/<int:pk>/stock/',
        views.material_stock_api,
        name='material_stock_api',
    ),
]
