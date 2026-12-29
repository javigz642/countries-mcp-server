# Servidor MCP de países

Servidor MCP (Model Context Protocol) en Python que permite a Claude Code consultar información de países. Los datos proceden de la API pública [Countries.dev](https://countries.dev/), que no necesita clave de acceso.

El servidor se comunica con Claude Code mediante el transporte STDIO.

## Requisitos

- [uv](https://docs.astral.sh/uv/)
- Python 3.14 o superior
- [Claude Code](https://claude.com/claude-code)
- Conexión a Internet

## Instalación

Desde la carpeta del proyecto:

```bash
uv sync
```

Este comando crea el entorno virtual e instala las dependencias con las versiones de `uv.lock`.

## Uso con Claude Code

La configuración del servidor está en `.mcp.json`, así que no hay que registrarlo a mano.

1. Abre Claude Code en la carpeta del proyecto:

   ```bash
   claude
   ```

2. Aprueba el servidor `countries` cuando Claude Code lo solicite.
3. Escribe `/mcp` para comprobar que está conectado.
4. Haz una pregunta, por ejemplo:

   ```text
   Usa la herramienta buscar_pais para darme la información de Suiza
   ```

## Herramienta `buscar_pais`

**Parámetro:** `codigo` (texto), el código ISO de dos letras del país. Admite mayúsculas y minúsculas.

**Resultado:** nombre, capital, región, población, monedas e idiomas. Los datos se devuelven en inglés, tal como los ofrece la API.

Ejemplo con `CH`:

```text
Nombre: Switzerland
Capital: Bern
Región: Europe
Población: 8636896
Monedas: Swiss franc
Idiomas: German, French, Italian, Romansh
```

Si algo falla, la herramienta devuelve un mensaje claro:

| Situación | Respuesta |
|---|---|
| El código no tiene dos letras | El código no es válido. Usa el código ISO de dos letras, por ejemplo ES. |
| El país no existe | No se ha encontrado ningún país con el código XX. |
| La API no responde o da error | No se ha podido consultar countries.dev. Inténtalo de nuevo más tarde. |
| Falta un dato del país | Ese dato aparece como `No disponible`. |

## Pruebas con MCP Inspector

Con Node.js instalado, se puede probar el servidor sin Claude Code:

```bash
npx @modelcontextprotocol/inspector uv run server.py
```

## Logging

El servidor registra su actividad en stderr con el módulo `logging`. No usa `print()`, porque STDIO reserva stdout para los mensajes MCP.

## Capturas

Herramienta detectada por Claude Code:

![Detalle de la herramienta buscar_pais en Claude Code](capturas/tool_list.png)

Consulta real con la herramienta:

![Claude Code responde con los datos de Suiza usando el servidor countries](capturas/ejecucion.png)
