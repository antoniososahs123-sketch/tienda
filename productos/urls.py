from django.urls import path
from . import views

app_name = 'productos'

urlpatterns = [
    path('', views.ProductoListView.as_view(), name='producto-list'),
    path('nuevo/', views.ProductoCreateView.as_view(), name='producto-create'),
    path('<int:pk>/', views.ProductoDetailView.as_view(), name='producto-detail'),
    path('<int:pk>/editar/', views.ProductoUpdateView.as_view(), name='producto-update'),
    path('<int:pk>/eliminar/', views.ProductoDeleteView.as_view(), name='producto-delete'),
]