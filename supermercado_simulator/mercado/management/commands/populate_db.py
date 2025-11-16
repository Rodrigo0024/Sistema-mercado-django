# mercado/management/commands/populate_db.py
from django.core.management.base import BaseCommand
from mercado.models import Categoria, Fornecedor, Produto, Cliente, Venda, ItemVenda
from decimal import Decimal
import random
from datetime import datetime, timedelta

class Command(BaseCommand):
    help = 'Popula o banco de dados com dados de exemplo'
    
    def handle(self, *args, **options):
        # Limpar dados existentes
        ItemVenda.objects.all().delete()
        Venda.objects.all().delete()
        Produto.objects.all().delete()
        Cliente.objects.all().delete()
        Categoria.objects.all().delete()
        Fornecedor.objects.all().delete()
        
        # Criar categorias
        categorias = [
            'Hortifruti', 'Padaria', 'Açougue', 'Laticínios', 
            'Bebidas', 'Limpeza', 'Higiene', 'Mercearia'
        ]
        
        categorias_obj = []
        for nome in categorias:
            cat = Categoria.objects.create(nome=nome, descricao=f"Produtos de {nome}")
            categorias_obj.append(cat)
        
        # Criar fornecedores
        fornecedores = []
        for i in range(10):
            fornecedor = Fornecedor.objects.create(
                nome=f"Fornecedor {i+1}",
                cnpj=f"{i:014d}",
                telefone=f"(11) 9{i:08d}",
                email=f"fornecedor{i+1}@email.com",
                endereco=f"Rua dos Fornecedores, {i+1}00 - São Paulo/SP"
            )
            fornecedores.append(fornecedor)
        
        # Criar produtos
        produtos = []
        nomes_produtos = [
            'Arroz', 'Feijão', 'Açúcar', 'Sal', 'Óleo', 'Café', 'Leite', 'Pão',
            'Carne Bovina', 'Frango', 'Peixe', 'Queijo', 'Iogurte', 'Manteiga',
            'Refrigerante', 'Suco', 'Água', 'Cerveja', 'Sabão', 'Detergente'
        ]
        
        for i, nome in enumerate(nomes_produtos):
            produto = Produto.objects.create(
                nome=nome,
                descricao=f"Descrição do {nome}",
                preco=Decimal(random.uniform(1, 50)),
                estoque=random.randint(10, 100),
                unidade_medida=random.choice(['UN', 'KG', 'LT', 'PC', 'CX']),
                categoria=random.choice(categorias_obj),
                fornecedor=random.choice(fornecedores)
            )
            produtos.append(produto)
        
        # Criar clientes
        clientes = []
        for i in range(20):
            cliente = Cliente.objects.create(
                nome=f"Cliente {i+1}",
                cpf=f"{i:011d}",
                telefone=f"(11) 9{i:08d}",
                email=f"cliente{i+1}@email.com"
            )
            clientes.append(cliente)
        
        # Criar vendas
        for i in range(50):
            cliente = random.choice(clientes)
            venda = Venda.objects.create(
                cliente=cliente,
                forma_pagamento=random.choice(['DI', 'CC', 'CD', 'PX']),
                data_venda=datetime.now() - timedelta(days=random.randint(0, 365))
            )
            
            # Adicionar itens à venda
            total_venda = 0
            for j in range(random.randint(1, 5)):
                produto = random.choice(produtos)
                quantidade = Decimal(random.uniform(1, 5))
                preco_unitario = produto.preco
                subtotal = quantidade * preco_unitario
                total_venda += subtotal
                
                ItemVenda.objects.create(
                    venda=venda,
                    produto=produto,
                    quantidade=quantidade,
                    preco_unitario=preco_unitario,
                    subtotal=subtotal
                )
            
            # Atualizar total da venda
            venda.total = total_venda
            venda.save()
        
        self.stdout.write(
            self.style.SUCCESS('Banco de dados populado com sucesso!')
        )