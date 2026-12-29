import logging
import os
import sys

import httpx2
from dotenv import load_dotenv
from mcp.server import MCPServer

load_dotenv()
API_URL = os.getenv("COUNTRIES_API_URL", "https://countries.dev")

logging.basicConfig(
    level=logging.INFO,
    stream=sys.stderr,
    format="%(asctime)s %(levelname)s %(name)s: %(message)s",
)
logger = logging.getLogger("countries")
mcp = MCPServer("countries")


@mcp.tool()
def buscar_pais(codigo: str) -> str:
    """Busca un país por su código ISO de dos letras (por ejemplo, ES para España).

    Devuelve su nombre, capital, región, población, moneda e idiomas.
    """
    codigo = codigo.strip().upper()
    if len(codigo) != 2 or not codigo.isalpha():
        logger.warning("Código no válido: %r", codigo)
        return (
            "El código no es válido. Usa el código ISO de dos letras, por ejemplo ES."
        )

    try:
        logger.info(f"Código ISO solicitado: {codigo}")
        respuesta = httpx2.get(
            f"{API_URL}/alpha/{codigo}",
            params={"fields": "name,capital,region,population,currencies,languages"},
            timeout=10,
        )
        if respuesta.status_code == 404:
            logger.warning(f"Pais no encontrado: {codigo}")
            return f"No se ha encontrado ningún país con el código {codigo}."
        respuesta.raise_for_status()  # lanza error si hubo alguno
    except httpx2.HTTPError:
        logger.exception("Error al consultar el pais en countries.dev")
        return "No se ha podido consultar countries.dev. Inténtalo de nuevo más tarde."
    datos = respuesta.json()
    monedas = ", ".join([currency["name"] for currency in datos.get("currencies", [])])
    idiomas = ", ".join([language["name"] for language in datos.get("languages", [])])
    return (
        f"Nombre: {datos.get('name', 'No disponible')}\n"
        f"Capital: {datos.get('capital', 'No disponible')}\n"
        f"Región: {datos.get('region', 'No disponible')}\n"
        f"Población: {datos.get('population', 'No disponible')}\n"
        f"Monedas: {monedas or 'No disponible'}\n"
        f"Idiomas: {idiomas or 'No disponible'}"
    )


if __name__ == "__main__":
    logger.info("Servidor countries iniciado")
    mcp.run(transport="stdio")
