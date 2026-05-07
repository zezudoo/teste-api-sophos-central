import json
import os
from typing import Any

import requests


AUTH_URL = os.getenv("SOPHOS_AUTH_URL", "https://id.sophos.com/api/v2/oauth2/token")
WHOAMI_URL = os.getenv("SOPHOS_WHOAMI_URL", "https://api.central.sophos.com/whoami/v1")
EVENTS_PATH = os.getenv("SOPHOS_EVENTS_PATH", "/endpoint/v1/events")
REQUEST_TIMEOUT = int(os.getenv("SOPHOS_TIMEOUT", "30"))
PRINT_EVENTS = os.getenv("SOPHOS_PRINT_EVENTS", "false").strip().lower() in {
    "1",
    "true",
    "yes",
    "sim",
}


def required_env(name: str) -> str:
    value = os.getenv(name)
    if not value:
        raise SystemExit(f"Defina a variavel de ambiente {name} antes de executar.")
    return value


def mask(value: str, visible: int = 6) -> str:
    if len(value) <= visible:
        return "*" * len(value)
    return f"{value[:visible]}...{value[-4:]}"


def request_json(
    method: str,
    url: str,
    *,
    headers: dict[str, str] | None = None,
    data: dict[str, str] | None = None,
) -> dict[str, Any]:
    try:
        response = requests.request(
            method,
            url,
            headers=headers,
            data=data,
            timeout=REQUEST_TIMEOUT,
        )
        response.raise_for_status()
        return response.json()
    except requests.RequestException as exc:
        raise SystemExit(f"Erro HTTP ao chamar {url}: {exc}") from exc
    except ValueError as exc:
        raise SystemExit(f"A resposta de {url} nao esta em JSON valido.") from exc


def get_access_token(client_id: str, client_secret: str) -> str:
    payload = {
        "grant_type": "client_credentials",
        "client_id": client_id,
        "client_secret": client_secret,
        "scope": "token",
    }
    headers = {"Content-Type": "application/x-www-form-urlencoded"}
    token_data = request_json("POST", AUTH_URL, headers=headers, data=payload)

    access_token = token_data.get("access_token")
    if not access_token:
        raise SystemExit("A resposta de autenticacao nao trouxe access_token.")

    return str(access_token)


def get_whoami(access_token: str) -> dict[str, Any]:
    return request_json(
        "GET",
        WHOAMI_URL,
        headers={"Authorization": f"Bearer {access_token}"},
    )


def get_events(access_token: str, tenant_id: str, data_region: str) -> dict[str, Any]:
    events_url = f"{data_region.rstrip('/')}{EVENTS_PATH}"
    headers = {
        "Authorization": f"Bearer {access_token}",
        "X-Tenant-ID": tenant_id,
        "Accept": "application/json",
    }
    return request_json("GET", events_url, headers=headers)


def count_events(events_data: dict[str, Any]) -> int:
    items = events_data.get("items")
    if isinstance(items, list):
        return len(items)
    if isinstance(events_data, list):
        return len(events_data)
    return 0


def main() -> None:
    client_id = required_env("SOPHOS_CLIENT_ID")
    client_secret = required_env("SOPHOS_CLIENT_SECRET")

    print(f"Autenticando client_id {mask(client_id)}...")
    access_token = get_access_token(client_id, client_secret)

    whoami_data = get_whoami(access_token)
    tenant_id = str(whoami_data.get("id", ""))
    data_region = str(whoami_data.get("apiHosts", {}).get("dataRegion", ""))

    if not tenant_id or not data_region:
        raise SystemExit("Nao foi possivel identificar tenant_id ou dataRegion.")

    print(f"Tenant identificado: {mask(tenant_id)}")
    print(f"Data region: {data_region}")

    events_data = get_events(access_token, tenant_id, data_region)
    print(f"Eventos recebidos: {count_events(events_data)}")

    if PRINT_EVENTS:
        print(json.dumps(events_data, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
