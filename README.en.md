# Sophos Central API Test

[Versão em português](README.md)

Python script to validate Sophos Central API credentials, identify the tenant, and fetch endpoint events. It can be used as a starting point for SIEM integrations, internal automations, or collection pipelines.

## Features

- OAuth2 `client_credentials` authentication.
- Automatic `tenant_id` and data region discovery.
- Query to the `/endpoint/v1/events` endpoint.
- Safe output by default, without printing tokens or secrets.

## Requirements

- Python 3.10 or later.
- API credentials created in Sophos Central.

## Installation

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Configuration

Set the environment variables:

```powershell
$env:SOPHOS_CLIENT_ID = "00000000-0000-0000-0000-000000000000"
$env:SOPHOS_CLIENT_SECRET = "your_client_secret"
$env:SOPHOS_PRINT_EVENTS = "false"
```

Do not publish real credentials. If a secret was exposed, revoke it in Sophos Central and create a new one.

## Usage

```powershell
python testar_conexao_sophos.py
```

To print the JSON returned by the API during local tests:

```powershell
$env:SOPHOS_PRINT_EVENTS = "true"
python testar_conexao_sophos.py
```
