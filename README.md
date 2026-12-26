# Bem Viver: Instituto de Terapias

Aplicação web responsiva para organizar pacientes, atendimentos e o controle financeiro de um consultório de psicologia. A autenticação usa o sistema nativo do Django; não há uma conta personalizada nem integração automática com Pix nesta etapa. O pagamento é registrado manualmente no atendimento como pago ou pendente.

## Desenvolvimento local

```bash
python -m venv .venv
```

Ative o ambiente virtual, instale as dependências e inicie o banco:

```bash
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```
