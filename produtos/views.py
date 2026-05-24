# produtos/views.py
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from .models import Produto

# 1. LISTAR PRODUTOS
class ProdutoListView(ListView):
    model = Produto
    template_name = 'produtos/produto_list.html'
    context_object_name = 'produtos'

# 2. CRIAR PRODUTO
class ProdutoCreateView(CreateView):
    model = Produto
    fields = ['nome', 'preco', 'quantidade', 'categoria']
    template_name = 'produtos/produto_form.html'
    success_url = reverse_lazy('produto_list')

# 3. EDITAR PRODUTO
class ProdutoUpdateView(UpdateView):
    model = Produto
    fields = ['nome', 'preco', 'quantidade', 'categoria']
    template_name = 'produtos/produto_form.html'
    success_url = reverse_lazy('produto_list')

# 4. DELETAR PRODUTO
class ProdutoDeleteView(DeleteView):
    model = Produto
    template_name = 'produtos/produto_confirm_delete.html'
    success_url = reverse_lazy('produto_list')