# Projeto Back-End: Oficina Mecânica

Projeto Django REST Framework para gestão de uma oficina mecânica, com módulos de clientes, veículos, ordens de serviço, funcionários, pagamentos e despesas.

Este projeto foi organizado a partir do material de aula sobre **Projeto de Back-End para uma oficina mecânica**, que propõe APIs RESTful com operações CRUD, organização modular e práticas de DevOps/CI-CD.

## Estrutura

```text
oficina_mecanica_backend/
├── manage.py
├── requirements.txt
├── requirements-mongodb.txt
├── README.md
├── myproject/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
├── myapp/
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   ├── urls.py
│   ├── admin.py
│   └── tests.py
└── .github/
    └── workflows/
        └── django-tests.yml
```

## Módulos implementados

- Clientes
- Veículos
- Ordens de serviço
- Funcionários
- Pagamentos
- Despesas

## Como baixar

1. Baixe o arquivo `.zip` enviado no ChatGPT.
2. Extraia o arquivo em uma pasta do seu computador.
3. Abra a pasta extraída no VS Code ou no terminal.

## Como executar no Windows

Entre na pasta do projeto:

```bash
cd oficina_mecanica_backend
```

Crie o ambiente virtual:

```bash
python -m venv venv
```

Ative o ambiente virtual:

```bash
venv\Scripts\activate
```

Instale as dependências:

```bash
pip install -r requirements.txt
```

Crie as migrações:

```bash
python manage.py makemigrations
```

Aplique as migrações:

```bash
python manage.py migrate
```

Execute o servidor:

```bash
python manage.py runserver
```

Acesse no navegador:

```text
http://127.0.0.1:8000/
```

ou diretamente a API:

```text
http://127.0.0.1:8000/api/clientes/
```

## Como executar no Linux/macOS

```bash
cd oficina_mecanica_backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python manage.py makemigrations
python manage.py migrate
python manage.py runserver
```

## Endpoints principais

| Recurso | URL | Operações |
|---|---|---|
| Clientes | `/api/clientes/` | GET, POST |
| Cliente por ID | `/api/clientes/<id>/` | GET, PUT, PATCH, DELETE |
| Veículos | `/api/veiculos/` | GET, POST |
| Veículo por ID | `/api/veiculos/<id>/` | GET, PUT, PATCH, DELETE |
| Ordens de serviço | `/api/ordensservico/` | GET, POST |
| Ordem por ID | `/api/ordensservico/<id>/` | GET, PUT, PATCH, DELETE |
| Funcionários | `/api/funcionarios/` | GET, POST |
| Funcionário por ID | `/api/funcionarios/<id>/` | GET, PUT, PATCH, DELETE |
| Pagamentos | `/api/pagamentos/` | GET, POST |
| Pagamento por ID | `/api/pagamentos/<id>/` | GET, PUT, PATCH, DELETE |
| Despesas | `/api/despesas/` | GET, POST |
| Despesa por ID | `/api/despesas/<id>/` | GET, PUT, PATCH, DELETE |

## Exemplos de cadastro pela API navegável

Depois de rodar o servidor, acesse:

```text
http://127.0.0.1:8000/api/clientes/
```

No formulário do Django REST Framework, envie:

```json
{
  "nome": "Maria Oliveira",
  "email": "maria@example.com",
  "telefone": "24999999999",
  "endereco": "Rua das Flores, 100"
}
```

Depois, cadastre um veículo usando o ID do cliente criado:

```json
{
  "cliente": 1,
  "marca": "Toyota",
  "modelo": "Corolla",
  "ano": 2020,
  "placa": "ABC1234"
}
```

## Testes

Para executar os testes automatizados:

```bash
python manage.py test
```

## Observação sobre MongoDB

O material original menciona MongoDB com Djongo. Para facilitar a execução local e evitar problemas de compatibilidade, este pacote está configurado com SQLite por padrão.

Se desejar usar MongoDB, instale as dependências opcionais:

```bash
pip install -r requirements-mongodb.txt
```

Depois, altere o bloco `DATABASES` em `myproject/settings.py` para:

```python
DATABASES = {
    'default': {
        'ENGINE': 'djongo',
        'NAME': 'oficina_mecanica',
    }
}
```

Também é necessário ter o MongoDB instalado e em execução na máquina.

## Problemas corrigidos em relação ao rascunho original

- Os modelos foram centralizados corretamente em `myapp/models.py`.
- O relacionamento entre `Veiculo` e `Cliente` foi corrigido.
- O relacionamento entre `OrdemServico` e `Veiculo` foi corrigido.
- O serializer de `Funcionario` foi corrigido para usar `Funcionario`, e não `Funcionari`.
- As rotas foram integradas em `/api/`.
- Foram adicionados testes automatizados e workflow de CI com GitHub Actions.
