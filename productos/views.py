from django.urls import reverse_lazy
from django.views import generic
from .models import Producto

class ProductoListView(generic.ListView):
    model = Producto
    template_name = 'productos/producto_list.html'
    context_object_name = 'productos'

class ProductoDetailView(generic.DetailView):
    model = Producto
    template_name = 'productos/producto_detail.html'
    context_object_name = 'producto'

class ProductoCreateView(generic.CreateView):
    model = Producto
    fields = ['nombre', 'descripcion', 'precio', 'stock']
    template_name = 'productos/producto_form.html'
    success_url = reverse_lazy('productos:producto-list')

class ProductoUpdateView(generic.UpdateView):
    model = Producto
    fields = ['nombre', 'descripcion', 'precio', 'stock']
    template_name = 'productos/producto_form.html'
    success_url = reverse_lazy('productos:producto-list')

class ProductoDeleteView(generic.DeleteView):
    model = Producto
    template_name = 'productos/producto_confirm_delete.html'
    success_url = reverse_lazy('productos:producto-list')