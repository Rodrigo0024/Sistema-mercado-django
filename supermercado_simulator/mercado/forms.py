from django import forms 
from  .models import Funcionario


class FuncionarioForm(forms.ModelForm):
    class Meta:
        model = Funcionario
        fields = ['nome', 'email', 'nota']
        widgets ={

            'nome': forms.TextInput(attrs={
                'class': 'form-control', 
                'placeholder ': 'Digite o nome completo'
        }),
        'nota': forms.NumberInput(attrs={
            'class': 'form-control',
            'min':'0',
            'max': '10',
            'placeholder': 'Nota de 0 a 10'
        })}
        labels ={
            'nome': 'Nome Completo',
            'email': 'E-mail',
            'nota': 'nOTA (0-10)'     
                  }
      
