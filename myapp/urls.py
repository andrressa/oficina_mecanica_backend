from django.urls import path
from .views import (
    ClienteDetail,
    ClienteListCreate,
    DespesaDetail,
    DespesaListCreate,
    FuncionarioDetail,
    FuncionarioListCreate,
    OrdemServicoDetail,
    OrdemServicoListCreate,
    PagamentoDetail,
    PagamentoListCreate,
    VeiculoDetail,
    VeiculoListCreate,
)

urlpatterns = [
    path('clientes/', ClienteListCreate.as_view(), name='cliente-list-create'),
    path('clientes/<int:pk>/', ClienteDetail.as_view(), name='cliente-detail'),
    path('veiculos/', VeiculoListCreate.as_view(), name='veiculo-list-create'),
    path('veiculos/<int:pk>/', VeiculoDetail.as_view(), name='veiculo-detail'),
    path('ordensservico/', OrdemServicoListCreate.as_view(), name='ordemservico-list-create'),
    path('ordensservico/<int:pk>/', OrdemServicoDetail.as_view(), name='ordemservico-detail'),
    path('funcionarios/', FuncionarioListCreate.as_view(), name='funcionario-list-create'),
    path('funcionarios/<int:pk>/', FuncionarioDetail.as_view(), name='funcionario-detail'),
    path('pagamentos/', PagamentoListCreate.as_view(), name='pagamento-list-create'),
    path('pagamentos/<int:pk>/', PagamentoDetail.as_view(), name='pagamento-detail'),
    path('despesas/', DespesaListCreate.as_view(), name='despesa-list-create'),
    path('despesas/<int:pk>/', DespesaDetail.as_view(), name='despesa-detail'),
]
