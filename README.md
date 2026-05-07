# Teste de API Sophos Central

[English version](README.en.md)

Script em Python para validar credenciais da API Sophos Central, identificar o tenant e consultar eventos de endpoint. Ele serve como base para integrações com SIEMs, automações internas ou pipelines de coleta.

## Recursos

- Autenticação OAuth2 `client_credentials`.
- Descoberta automática do `tenant_id` e da região de dados.
- Consulta ao endpoint `/endpoint/v1/events`.
- Saída segura por padrão, sem imprimir tokens nem segredos.

## Requisitos

- Python 3.10 ou superior.
- Credenciais de API criadas no Sophos Central.

## Instalação

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Configuração

Defina as variáveis de ambiente:

```powershell
$env:SOPHOS_CLIENT_ID = "00000000-0000-0000-0000-000000000000"
$env:SOPHOS_CLIENT_SECRET = "seu_client_secret"
$env:SOPHOS_PRINT_EVENTS = "false"
```

Não publique credenciais reais. Caso um segredo tenha sido exposto, revogue-o no Sophos Central e gere outro.

## Uso

```powershell
python testar_conexao_sophos.py
```

Para imprimir o JSON retornado pela API durante testes locais:

```powershell
$env:SOPHOS_PRINT_EVENTS = "true"
python testar_conexao_sophos.py
```
