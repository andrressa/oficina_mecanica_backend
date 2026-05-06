from django.db import models


class Cliente(models.Model):
    """Modelo para armazenar informações dos clientes."""
    nome = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    telefone = models.CharField(max_length=15)
    endereco = models.TextField()

    def __str__(self):
        return self.nome


class Veiculo(models.Model):
    """Modelo para armazenar informações dos veículos."""
    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE, related_name='veiculos')
    marca = models.CharField(max_length=50)
    modelo = models.CharField(max_length=50)
    ano = models.IntegerField()
    placa = models.CharField(max_length=10, unique=True)

    def __str__(self):
        return f'{self.marca} {self.modelo} - {self.placa}'


class OrdemServico(models.Model):
    """Modelo para armazenar informações das ordens de serviço."""
    STATUS_CHOICES = [
        ('pendente', 'Pendente'),
        ('em andamento', 'Em Andamento'),
        ('concluido', 'Concluído'),
    ]

    veiculo = models.ForeignKey(Veiculo, on_delete=models.CASCADE, related_name='ordens_servico')
    descricao = models.TextField()
    data_entrada = models.DateField()
    data_saida = models.DateField(null=True, blank=True)
    valor_estimado = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pendente')

    def __str__(self):
        return f'Ordem de Serviço {self.id} - {self.veiculo.placa}'


class Funcionario(models.Model):
    """Modelo para armazenar informações dos funcionários."""
    nome = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    telefone = models.CharField(max_length=15)
    cargo = models.CharField(max_length=50)
    salario = models.DecimalField(max_digits=10, decimal_places=2)
    data_contratacao = models.DateField()

    def __str__(self):
        return self.nome


class Pagamento(models.Model):
    """Modelo para armazenar informações dos pagamentos."""
    descricao = models.TextField()
    valor = models.DecimalField(max_digits=10, decimal_places=2)
    data_pagamento = models.DateField()

    def __str__(self):
        return f'Pagamento {self.id} - {self.valor}'


class Despesa(models.Model):
    """Modelo para armazenar informações das despesas."""
    descricao = models.TextField()
    valor = models.DecimalField(max_digits=10, decimal_places=2)
    data_despesa = models.DateField()

    def __str__(self):
        return f'Despesa {self.id} - {self.valor}'
