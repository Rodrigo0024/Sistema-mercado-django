# mercado/admin.py
from django.contrib import admin
from .models import Categoria, Fornecedor, Produto, Cliente, Venda, ItemVenda, Funcionario


@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ['nome', 'descricao']
    search_fields = ['nome']

@admin.register(Fornecedor)
class FornecedorAdmin(admin.ModelAdmin):
    list_display = ['nome', 'cnpj', 'telefone', 'email']
    search_fields = ['nome', 'cnpj']

@admin.register(Produto)
class ProdutoAdmin(admin.ModelAdmin):
    list_display = ['nome', 'preco', 'estoque', 'categoria', 'fornecedor']
    list_filter = ['categoria', 'fornecedor']
    search_fields = ['nome']
    list_editable = ['preco', 'estoque']

@admin.register(Cliente)
class ClienteAdmin(admin.ModelAdmin):
    list_display = ['nome', 'cpf', 'telefone', 'email', 'data_cadastro']
    search_fields = ['nome', 'cpf']

class ItemVendaInline(admin.TabularInline):
    model = ItemVenda
    extra = 1

@admin.register(Venda)
class VendaAdmin(admin.ModelAdmin):
    list_display = ['id', 'cliente', 'data_venda', 'forma_pagamento', 'total']
    list_filter = ['data_venda', 'forma_pagamento']
    inlines = [ItemVendaInline]


    
@admin.register(Funcionario)
class FuncionarioAdmin(admin.ModelAdmin):
    list_display = ['nome', 'email', 'nota']
    list_editable = ['nota']  # Permite editar a nota diretamente na lista
    search_fields = ['nome', 'email']
    list_filter = ['nota']