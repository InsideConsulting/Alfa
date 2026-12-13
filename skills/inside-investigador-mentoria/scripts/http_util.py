"""GET con reintento exponencial ante 429/5xx. Falla con RuntimeError, nunca devuelve vacío en silencio."""
import time
import requests

UA = {"User-Agent": "research-client/1.0 (academic literature review)"}


def get_json(url, params=None, intentos=4, espera=2.0):
    ultimo = None
    for i in range(intentos):
        try:
            r = requests.get(url, params=params, headers=UA, timeout=30)
        except requests.RequestException as e:
            ultimo = str(e)
        else:
            if r.status_code == 200:
                return r.json()
            if r.status_code == 404:
                return None
            ultimo = f"HTTP {r.status_code}"
            if r.status_code not in (429, 500, 502, 503, 504):
                break
        time.sleep(espera * (2 ** i))
    raise RuntimeError(f"Fallo consultando {url}: {ultimo}")
