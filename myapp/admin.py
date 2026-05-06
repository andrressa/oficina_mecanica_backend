from django.contrib import admin
from .models import Cliente, Despesa, Funcionario, OrdemServico, Pagamento, Veiculo

admin.site.register(Cliente)
admin.site.register(Veiculo)
admin.site.register(OrdemServico)
admin.site.register(Funcionario)
admin.site.register(Pagamento)
admin.site.register(Despesa)
