# mercado/models.py
from django.db import models
from django.core.validators import MinValueValidator
from decimal import Decimal

class Categoria(models.Model):
    nome = models.CharField(max_length=100)
    descricao = models.TextField(blank=True)
    
    class Meta:
        db_table = 'categorias'
        verbose_name_plural = 'Categorias'
    
    def __str__(self):
        return self.nome

class Fornecedor(models.Model):
    nome = models.CharField(max_length=200)
    cnpj = models.CharField(max_length=18, unique=True)
    telefone = models.CharField(max_length=15)
    email = models.EmailField()
    endereco = models.TextField()
    
    class Meta:
        db_table = 'fornecedores'
        verbose_name_plural = 'Fornecedores'
    
    def __str__(self):
        return self.nome

class Produto(models.Model):
    UNIDADE_CHOICES = [
        ('UN', 'Unidade'),
        ('KG', 'Quilograma'),
        ('LT', 'Litro'),
        ('PC', 'Pacote'),
        ('CX', 'Caixa'),
    ]
    
    nome = models.CharField(max_length=200)
    descricao = models.TextField(blank=True)
    preco = models.DecimalField(max_digits=10, decimal_places=2)
    estoque = models.IntegerField(default=0)
    unidade_medida = models.CharField(max_length=2, choices=UNIDADE_CHOICES)
    categoria = models.ForeignKey(Categoria, on_delete=models.CASCADE)
    fornecedor = models.ForeignKey(Fornecedor, on_delete=models.CASCADE)
    data_cadastro = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        db_table = 'produtos'
        verbose_name_plural = 'Produtos'
    
    def __str__(self):
        return f"{self.nome} - R$ {self.preco}"

class Cliente(models.Model):
    nome = models.CharField(max_length=200)
    cpf = models.CharField(max_length=14, unique=True)
    telefone = models.CharField(max_length=15)
    email = models.EmailField()
    data_cadastro = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        db_table = 'clientes'
        verbose_name_plural = 'Clientes'
    
    def __str__(self):
        return self.nome

class Venda(models.Model):
    FORMA_PAGAMENTO_CHOICES = [
        ('DI', 'Dinheiro'),
        ('CC', 'Cartão de Crédito'),
        ('CD', 'Cartão de Débito'),
        ('PX', 'Pix'),
    ]
    
    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE)
    data_venda = models.DateTimeField(auto_now_add=True)
    forma_pagamento = models.CharField(max_length=2, choices=FORMA_PAGAMENTO_CHOICES)
    total = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    
    class Meta:
        db_table = 'vendas'
        verbose_name_plural = 'Vendas'
    
    def __str__(self):
        return f"Venda #{self.id} - {self.cliente.nome}"

class ItemVenda(models.Model):
    venda = models.ForeignKey(Venda, on_delete=models.CASCADE, related_name='itens')
    produto = models.ForeignKey(Produto, on_delete=models.CASCADE)
    quantidade = models.DecimalField(max_digits=10, decimal_places=3)
    preco_unitario = models.DecimalField(max_digits=10, decimal_places=2)
    subtotal = models.DecimalField(max_digits=10, decimal_places=2)
    
    class Meta:
        db_table = 'itens_venda'
        verbose_name_plural = 'Itens de Venda'
    
    def save(self, *args, **kwargs):
        self.subtotal = self.quantidade * self.preco_unitario
        super().save(*args, **kwargs)
    
    def __str__(self):
        return f"{self.quantidade} x {self.produto.nome}"
    

class Funcionario(models.Model):
        nome = models.CharField(max_length=200)
        email = models.CharField(max_length=200)
        nota = models.IntegerField(default=10)

        class Meta:
            db_table = 'Funcionario'
            verbose_name_plural = 'Funcionarios da empresa'
        def __str__(self):
            return self.nome