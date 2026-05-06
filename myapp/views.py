from rest_framework import generics, status
from rest_framework.response import Response
from .models import Cliente, Despesa, Funcionario, OrdemServico, Pagamento, Veiculo
from .serializers import (
    ClienteSerializer,
    DespesaSerializer,
    FuncionarioSerializer,
    OrdemServicoSerializer,
    PagamentoSerializer,
    VeiculoSerializer,
)


class SafeCreateMixin:
    def create(self, request, *args, **kwargs):
        try:
            return super().create(request, *args, **kwargs)
        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)


class SafeUpdateDestroyMixin:
    def update(self, request, *args, **kwargs):
        try:
            return super().update(request, *args, **kwargs)
        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)

    def destroy(self, request, *args, **kwargs):
        try:
            return super().destroy(request, *args, **kwargs)
        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)


class ClienteListCreate(SafeCreateMixin, generics.ListCreateAPIView):
    queryset = Cliente.objects.all()
    serializer_class = ClienteSerializer


class ClienteDetail(SafeUpdateDestroyMixin, generics.RetrieveUpdateDestroyAPIView):
    queryset = Cliente.objects.all()
    serializer_class = ClienteSerializer


class VeiculoListCreate(SafeCreateMixin, generics.ListCreateAPIView):
    queryset = Veiculo.objects.all()
    serializer_class = VeiculoSerializer


class VeiculoDetail(SafeUpdateDestroyMixin, generics.RetrieveUpdateDestroyAPIView):
    queryset = Veiculo.objects.all()
    serializer_class = VeiculoSerializer


class OrdemServicoListCreate(SafeCreateMixin, generics.ListCreateAPIView):
    queryset = OrdemServico.objects.all()
    serializer_class = OrdemServicoSerializer


class OrdemServicoDetail(SafeUpdateDestroyMixin, generics.RetrieveUpdateDestroyAPIView):
    queryset = OrdemServico.objects.all()
    serializer_class = OrdemServicoSerializer


class FuncionarioListCreate(SafeCreateMixin, generics.ListCreateAPIView):
    queryset = Funcionario.objects.all()
    serializer_class = FuncionarioSerializer


class FuncionarioDetail(SafeUpdateDestroyMixin, generics.RetrieveUpdateDestroyAPIView):
    queryset = Funcionario.objects.all()
    serializer_class = FuncionarioSerializer


class PagamentoListCreate(SafeCreateMixin, generics.ListCreateAPIView):
    queryset = Pagamento.objects.all()
    serializer_class = PagamentoSerializer


class PagamentoDetail(SafeUpdateDestroyMixin, generics.RetrieveUpdateDestroyAPIView):
    queryset = Pagamento.objects.all()
    serializer_class = PagamentoSerializer


class DespesaListCreate(SafeCreateMixin, generics.ListCreateAPIView):
    queryset = Despesa.objects.all()
    serializer_class = DespesaSerializer


class DespesaDetail(SafeUpdateDestroyMixin, generics.RetrieveUpdateDestroyAPIView):
    queryset = Despesa.objects.all()
    serializer_class = DespesaSerializer
