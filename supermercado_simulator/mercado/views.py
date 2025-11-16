# mercado/views.py
from django.shortcuts import render
from django.http import HttpResponse
from .models import Produto, Venda, Cliente, Categoria, ItemVenda
from django.shortcuts import render, redirect, get_object_or_404
from .models import Funcionario
from django.db.models import Count, Sum, Avg
from .forms import FuncionarioForm
from django.contrib import messages

def home(request):
    """Página inicial do sistema"""
    try:
        # Tentar buscar dados do banco
        total_produtos = Produto.objects.count()
        total_clientes = Cliente.objects.count()
        total_vendas = Venda.objects.count()
        total_funcionarios = Funcionario.objects.count()
        
        context = {
            'total_produtos': total_produtos,
            'total_clientes': total_clientes,
            'total_vendas': total_vendas,
            'total_funcionarios': total_funcionarios
        }
    except Exception as e:
        # Se houver erro no banco (tabelas não existem, etc.)
        context = {
            'total_produtos': 0,
            'total_clientes': 0,
            'total_vendas': 0,
             'total_funcionarios': 0,  
        }
    
    return render(request, 'mercado/home.html', context)
def dashboard(request):
    """Dashboard do sistema"""
    try:
        # Dados básicos para o dashboard
        total_produtos = Produto.objects.count()
        total_clientes = Cliente.objects.count()
        total_vendas = Venda.objects.count()
        total_vendas_valor = Venda.objects.aggregate(total=Sum('total'))
        
        context = {
            'total_produtos': total_produtos,
            'total_clientes': total_clientes,
            'total_vendas': total_vendas,
            'total_vendas_valor': total_vendas_valor['total'] or 0,
        }
        return render(request, 'mercado/dashboard.html', context)
    except Exception as e:
        # Fallback se houver erro
        return render(request, 'mercado/dashboard.html', {
            'total_produtos': 0,
            'total_clientes': 0,
            'total_vendas': 0,
            'total_vendas_valor': 0,
        })

def consulta_produtos(request):
    """Consulta de produtos"""
    try:
        produtos = Produto.objects.all()[:10]  # Limitar a 10 produtos
        categorias = Categoria.objects.all()
        
        context = {
            'produtos': produtos,
            'categorias': categorias,
        }
        return render(request, 'mercado/consulta_produtos.html', context)
    except Exception as e:
        return render(request, 'mercado/consulta_produtos.html', {
            'produtos': [],
            'categorias': [],
        })

def relatorio_vendas(request):
    """Relatórios de vendas"""
    return render(request, 'mercado/relatorio_vendas.html', {})

def lista_funcionarios(request):
    """Lista todos os funcionários"""
    funcionarios = Funcionario.objects.all().order_by('nome')
    total_funcionarios = funcionarios.count()
    
    # Corrigir o cálculo da média - usar get() com valor padrão
    resultado_media = funcionarios.aggregate(media_notas=Avg('nota'))
    media_notas = resultado_media.get('media_notas', 0) or 0  # Usar get() com fallback
    
    context = {
        'funcionarios': funcionarios,
        'total_funcionarios': total_funcionarios,
        'media_notas': round(media_notas, 1),
    }
    return render(request, 'mercado/lista_funcionarios.html', context)

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .forms import FuncionarioForm
from .models import Funcionario
from django.db.models import Avg

def cadastrar_funcionario(request):
    """Cadastra um novo funcionário"""
    if request.method == 'POST':
        form = FuncionarioForm(request.POST)
        if form.is_valid():
            funcionario = form.save()
            messages.success(request, f'Funcionário {funcionario.nome} cadastrado com sucesso!')
            return redirect('lista_funcionarios')
        else:
            # Se o formulário não for válido, mostra os erros
            messages.error(request, 'Por favor, corrija os erros abaixo.')
    else:
        form = FuncionarioForm()
    
    # SEMPRE retornar uma resposta
    context = {
        'form': form,
        'titulo': 'Cadastrar Novo Funcionário'
    }
    return render(request, 'mercado/form_funcionario.html', context)

def editar_funcionario(request, funcionario_id):
    """Edita um funcionário existente"""
    funcionario = get_object_or_404(Funcionario, id=funcionario_id)
    
    if request.method == 'POST':
        form = FuncionarioForm(request.POST, instance=funcionario)
        if form.is_valid():
            funcionario = form.save()
            messages.success(request, f'Funcionário {funcionario.nome} atualizado com sucesso!')
            return redirect('lista_funcionarios')
        else:
            messages.error(request, 'Por favor, corrija os erros abaixo.')
    else:
        form = FuncionarioForm(instance=funcionario)
    
    # SEMPRE retornar uma resposta
    context = {
        'form': form,
        'titulo': f'Editar Funcionário: {funcionario.nome}',
        'funcionario': funcionario
    }
    return render(request, 'mercado/form_funcionario.html', context)

def excluir_funcionario(request, funcionario_id):
    """Exclui um funcionário"""
    funcionario = get_object_or_404(Funcionario, id=funcionario_id)
    
    if request.method == 'POST':
        nome = funcionario.nome
        funcionario.delete()
        messages.success(request, f'Funcionário {nome} excluído com sucesso!')
        return redirect('lista_funcionarios')
    
    # SEMPRE retornar uma resposta
    context = {
        'funcionario': funcionario
    }
    return render(request, 'mercado/confirmar_exclusao.html', context)