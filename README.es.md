# Plan B de la IA

[![Plan B de la IA: si bloquean tu cuenta, tu trabajo continúa](guia/assets/banner-es.jpg)](https://inematds.github.io/plano-b-da-ia/guia/es/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## Qué es

El 16 de diciembre de 2026, una persona del equipo de Claude Code admitió que se bloquearon cuentas legítimas junto con cuentas que hacían un uso indebido del servicio. Si mañana le pasa a tu cuenta, ¿qué te queda de tu trabajo? El Plan B de la IA es un kit gratuito para quienes usan Claude Code o Codex a diario. Te muestra qué está en riesgo en tu computadora, guarda una copia verificada de tus conversaciones, skills e instrucciones y redacta un documento de traspaso para que otra IA continúe desde donde se quedó la primera. Requiere Python 3.9 o posterior. Los archivos de tus proyectos, como el código y los documentos, necesitan una copia aparte.

## 📖 Guía de uso

Guía completa **https://inematds.github.io/plano-b-da-ia/guia/es/** · Para construir desde cero **[PLAYBOOK.es.md](PLAYBOOK.es.md)** · Para completar **[FICHA-PLANO-B.es.md](FICHA-PLANO-B.es.md)**

## Pídele a tu IA que lo haga contigo

```
Lee el repositorio https://github.com/inematds/plano-b-da-ia (README y planob.py).
Explícame en palabras sencillas qué guarda y a qué no tiene acceso. Todavía no cambies nada.
Cuando te diga que sí:
1. Descarga el kit en una carpeta mía y ejecuta las pruebas.
2. Ejecuta el diagnóstico y dime qué está en riesgo, sin mostrar el contenido de las conversaciones.
3. Pregúntame en qué disco guardar la copia. Muéstrame primero el tamaño (--simular) y haz la copia solo cuando te diga que sí.
4. Verifica la copia, ejecuta la simulación y dime qué faltó.
5. Ayúdame a completar FICHA-PLANO-B.es.md con la segunda IA, dónde está cada cosa y qué está solo en la nube.
6. Pregúntame con qué proyecto hacer la prueba, redacta el documento de traspaso y muéstrame el texto para que pueda quitar la información privada.
   Después dime cómo abrir la misma carpeta en mi segunda IA y qué texto pegar allí.
Nunca envíes la copia a internet ni a un repositorio público.
```

---

## Instalación técnica

El kit consta de un solo archivo, `planob.py`, y usa la biblioteca estándar de Python 3.9 o posterior. No accede a internet, no usa IA y no borra tus archivos. La segunda IA recibe el documento de traspaso y puede leer el contenido de la carpeta. Si hay datos de clientes, revisa primero el contrato. Se probó en Linux con Python 3.12 (23/12/2026). macOS usa las mismas carpetas. Queda por probar en macOS y Windows.

```bash
git clone https://github.com/inematds/plano-b-da-ia
cd plano-b-da-ia
python3 -m unittest discover -s testes -p 'teste_*.py'
```

| Comando | Qué hace | ¿Cambia algo? |
|---|---|---|
| `python3 planob.py raio-x` | cuenta conversaciones, skills e instrucciones e indica a qué proyectos pertenecen las conversaciones que Claude Code va a borrar | no |
| `python3 planob.py guardar <disco>` | crea una copia fechada y verificada. `--dias 30` incluye solo las conversaciones recientes y `--simular` solo muestra el tamaño | solo crea la copia |
| `python3 planob.py conferir <copia>` | compara cada archivo con la huella digital registrada e indica qué archivos faltan en la copia | no |
| `python3 planob.py ler <copia> <salida>` | convierte las conversaciones en texto que puedes abrir en cualquier editor | solo crea el texto |
| `python3 planob.py passar <proyecto>` | escribe `PASSAGEM.md` a partir de la última conversación de esa carpeta. Con `--copia <copia>`, usa la copia | crea un archivo |
| `python3 planob.py ensaio <copia>` | simula el bloqueo e indica qué se recuperó y qué falta | no |

**Dónde busca** — `~/.claude` (o `CLAUDE_CONFIG_DIR`), `~/.codex` (o `CODEX_HOME`) y `~/.agents/skills`.

**Qué se excluye deliberadamente** — Los archivos de inicio de sesión y las claves (`.credentials.json`, `auth.json`, `.env`, `*.pem`…). Los archivos de configuración (`settings.json`, `config.toml`) se copian con los campos de claves ocultos. En JSON se oculta todo lo que está en `env` y `headers`. En TOML también se ocultan los campos cuyos nombres indican que contienen una clave, una contraseña o un token. Si un elemento principal (como `~/.claude/skills` o `settings.json`) es un enlace simbólico, el programa muestra adónde apunta y copia el contenido desde allí. Dentro de esas carpetas, solo sigue los enlaces a ubicaciones externas si apuntan a una skill completa. Omite los demás y los enumera. **Las conversaciones se copian completas**. Si escribiste una contraseña en alguna, quedará en la copia. Por eso, solo tu usuario tiene acceso a la carpeta. Usa un disco propio, de preferencia cifrado.

**A qué no tiene acceso** — Los chats del sitio web y los proyectos que solo están en la nube (solicita una exportación desde tu cuenta), así como los archivos de tus proyectos (usa git o tu copia de seguridad).

### El plazo de 30 días

De forma predeterminada, Claude Code borra de la computadora las conversaciones con más de 30 días ([documentación](https://code.claude.com/docs/en/claude-directory)). Para conservarlas durante un año, agrega lo siguiente a `~/.claude/settings.json`.

```json
{ "cleanupPeriodDays": 365 }
```

El mínimo es 1. El valor 0 genera un error.

## El proceso de principio a fin

1. 🧠 **Tú** ejecutas el diagnóstico con `python3 planob.py raio-x`.
2. 🧠 **Tú** eliges el disco y ⚙️ el programa hace la copia con `python3 planob.py guardar /media/meu-disco --dias 90`.
3. ⚙️ Verifica la copia con `python3 planob.py conferir <copia>`.
4. ⚙️ Simula el bloqueo con `python3 planob.py ensaio <copia>`.
5. ⚙️ Genera el documento de traspaso con `python3 planob.py passar ~/projetos/loja`.
6. 🤖 **Otra IA** continúa. Abre la misma carpeta en esa IA y pídele «Lee PASSAGEM.md y continúa el trabajo hasta terminarlo».

Los comandos del 1 al 5 funcionan sin IA. El paso 6 consume parte de la cuota del plan de la segunda IA.

## Qué se midió

El 23/12/2026, en un ejemplo ficticio de una tienda, Claude Code hizo la mitad de un programa de caja y se detuvo. El kit redactó el documento de traspaso y Codex, de otra empresa, terminó el programa. La verificación que se había preparado de antemano pasó 6 de 6 comprobaciones y el archivo de prueba quedó intacto. Se hizo una sola ronda con una tarea pequeña. En esa computadora, Codex también leyó las instrucciones generales del propietario. Los archivos están en [`exemplo/`](exemplo/).

Para evaluar la lectura, elegimos al azar 120 conversaciones de Claude Code y 120 de Codex, de entre 2 KB y 3 MB, en una computadora de uso diario. Las procesamos con la función `conversa`. De ellas, 231 tenían intervenciones legibles y las otras 9 eran solo de subagentes. Las conversaciones son privadas y quedan fuera del repositorio. Pasaron las 25 pruebas automáticas.

## Si ya bloquearon tu cuenta

Inicia sesión y presenta una apelación. Anthropic te pide que **no crees otra cuenta**, porque también bloquea las cuentas creadas para eludir un bloqueo. En la misma pantalla puedes exportar tus datos, con posibles restricciones según el motivo del bloqueo ([página oficial](https://support.claude.com/en/articles/8241253-safeguards-warnings-and-appeals)). Este kit no evita, revierte ni elude el bloqueo.

Tampoco conectes tu suscripción de Claude a una aplicación de terceros. Los [términos](https://code.claude.com/docs/en/legal-and-compliance) reservan ese inicio de sesión para Claude Code y las aplicaciones de Anthropic. En otros programas, usa una clave de API.

## Se complementa con

- [agente-claude-codex](https://github.com/inematds/agente-claude-codex) para dejar listas las instrucciones y las skills para ambas IA.
- [opencode-distri](https://github.com/inematds/opencode-distri) para instalar un programa de agente de código abierto.
- [seu-time-no-openbot](https://github.com/inematds/seu-time-no-openbot) para tener agentes que funcionan en tu computadora.
- [protegendo-seus-repos](https://github.com/inematds/protegendo-seus-repos) para aplicar la misma idea en GitHub.

Proyecto educativo y gratuito de [INEMA.CLUB](https://inema.club). La licencia está en el archivo `LICENSE`.
