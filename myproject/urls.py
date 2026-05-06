from django.contrib import admin
from django.urls import include, path
from django.http import JsonResponse


def home(request):
    return JsonResponse({
        'mensagem': 'API da Oficina Mecânica',
        'endpoints': {
            'clientes': '/api/clientes/',
            'veiculos': '/api/veiculos/',
            'ordens_servico': '/api/ordensservico/',
            'funcionarios': '/api/funcionarios/',
            'pagamentos': '/api/pagamentos/',
            'despesas': '/api/despesas/',
        }
    })


urlpatterns = [
    path('', home, name='home'),
    path('admin/', admin.site.urls),
    path('api/', include('myapp.urls')),
]
