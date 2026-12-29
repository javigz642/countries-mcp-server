import httpx2

from server import buscar_pais


def test_codigo_no_valido():
    assert "no es válido" in buscar_pais("ESP")


class RespuestaFalsa:
    status_code = 200

    def raise_for_status(self):
        pass

    def json(self):
        return {
            "name": "España",
            "capital": "Capital prueba",
            "region": "Europe",
            "population": 48000000,
            "currencies": [{"name": "Euro"}],
            "languages": [{"name": "Spanish"}],
        }


def test_pais_correcto(monkeypatch):
    def get_falso(*args, **kwargs):
        return RespuestaFalsa()

    monkeypatch.setattr(httpx2, "get", get_falso)

    resultado = buscar_pais("ESP")

    assert "Nombre: España" in resultado
    assert "Capital: Capital prueba" in resultado
