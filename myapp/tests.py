from decimal import Decimal
from django.test import TestCase
from .models import Cliente, Despesa, Funcionario, OrdemServico, Pagamento, Veiculo


class OficinaModelsTest(TestCase):
    def setUp(self):
        self.cliente = Cliente.objects.create(
            nome='John Doe',
            email='john@example.com',
            telefone='123456789',
            endereco='123 Main St'
        )
        self.veiculo = Veiculo.objects.create(
            cliente=self.cliente,
            marca='Toyota',
            modelo='Corolla',
            ano=2020,
            placa='XYZ-1234'
        )
        self.ordem_servico = OrdemServico.objects.create(
            veiculo=self.veiculo,
            descricao='Troca de óleo',
            data_entrada='2023-07-01',
            valor_estimado=Decimal('150.00'),
            status='pendente'
        )
        self.funcionario = Funcionario.objects.create(
            nome='Jane Smith',
            email='jane.smith@example.com',
            telefone='987654321',
            cargo='Mecânico',
            salario=Decimal('3000.00'),
            data_contratacao='2023-01-01'
        )
        self.pagamento = Pagamento.objects.create(
            descricao='Pagamento de serviço',
            valor=Decimal('500.00'),
            data_pagamento='2023-07-01'
        )
        self.despesa = Despesa.objects.create(
            descricao='Compra de peças',
            valor=Decimal('200.00'),
            data_despesa='2023-07-01'
        )

    def test_cliente_creation(self):
        self.assertEqual(self.cliente.nome, 'John Doe')

    def test_veiculo_creation(self):
        self.assertEqual(self.veiculo.cliente.nome, 'John Doe')
        self.assertEqual(self.veiculo.placa, 'XYZ-1234')

    def test_ordem_servico_creation(self):
        self.assertEqual(self.ordem_servico.veiculo.placa, 'XYZ-1234')
        self.assertEqual(self.ordem_servico.status, 'pendente')

    def test_funcionario_creation(self):
        self.assertEqual(self.funcionario.cargo, 'Mecânico')

    def test_pagamento_creation(self):
        self.assertEqual(self.pagamento.valor, Decimal('500.00'))

    def test_despesa_creation(self):
        self.assertEqual(self.despesa.descricao, 'Compra de peças')
