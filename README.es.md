# Plan B de la IA

[![Plan B de la IA: si bloquean tu cuenta, tu trabajo continúa](guia/assets/banner-es.jpg)](https://inematds.github.io/plano-b-da-ia/guia/es/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## Qué es

El 16 de diciembre de 2026, una persona del equipo de Claude Code reconoció que se bloquearon cuentas legítimas junto con las que se usaban de forma abusiva. Si mañana le pasa a tu cuenta, ¿qué queda de tu trabajo? Plan B de la IA es un kit gratuito para quienes usan Claude Code o Codex a diario. Te muestra qué está en riesgo en tu computadora, guarda una copia verificada de las conversaciones, las skills y las instrucciones, y deja por escrito lo necesario para que otra IA retome el trabajo donde se quedó la primera. Requiere Python 3.9 o una versión posterior.

## 📖 Guía de uso

Guía completa: **https://inematds.github.io/plano-b-da-ia/guia/es/** · Para construirlo desde cero: **[PLAYBOOK.md](PLAYBOOK.es.md)** · Para completar: **[FICHA-PLANO-B.md](FICHA-PLANO-B.es.md)**

## Pídele a tu IA que lo haga contigo

```
Lee el repositorio https://github.com/inematds/plano-b-da-ia (README y planob.py).
Explícame en palabras sencillas qué guarda y a qué no tiene acceso. Todavía no cambies nada.
Cuando te dé el visto bueno:
1. Descarga el kit en una de mis carpetas y ejecuta las pruebas.
2. Ejecuta el diagnóstico y dime qué está en riesgo, sin mostrar el contenido de las conversaciones.
3. Pregúntame en qué disco guardar la copia. Muéstrame primero cuánto espacio ocupa (--simular) y haz la copia solo si te doy el visto bueno.
4. Verifica la copia, ejecuta el simulacro y dime qué faltó.
5. Ayúdame a completar FICHA-PLANO-B.md: cuál será la segunda IA, dónde está cada cosa y qué está solo en la nube.
Nunca envíes la copia a internet ni a un repositorio público.
```

---

## Instalación técnica

El kit consta de un solo archivo, `planob.py`, y usa la biblioteca estándar de Python 3.9 o posterior. No accede a internet, no llama a ninguna IA y no borra nada tuyo. Se probó en Linux con Python 3.12 (23/12/2026). macOS usa las mismas carpetas, aunque las pruebas en macOS y Windows siguen pendientes.

```bash
git clone https://github.com/inematds/plano-b-da-ia
cd plano-b-da-ia
python3 -m unittest discover -s testes -p 'teste_*.py'
```

| Comando | Qué hace | ¿Cambia algo? |
|---|---|---|
| `python3 planob.py raio-x` | cuenta las conversaciones, las skills y las instrucciones, e indica qué conversaciones borrará Claude Code | no |
| `python3 planob.py guardar <disco>` | crea una copia con fecha y verifica su integridad. `--dias 30` copia solo las conversaciones recientes y `--simular` solo muestra el tamaño | solo crea la copia |
| `python3 planob.py conferir <cópia>` | compara la huella digital de cada archivo con la que se guardó | no |
| `python3 planob.py ler <cópia> <saída>` | convierte las conversaciones en texto que puedes abrir en cualquier editor | solo crea el texto |
| `python3 planob.py passar <projeto>` | escribe `PASSAGEM.md` a partir de la última conversación de esa carpeta | crea un archivo |
| `python3 planob.py ensaio <cópia>` | simula el bloqueo e indica qué se recuperó y qué falta | no |

**Dónde busca:** `~/.claude` (o `CLAUDE_CONFIG_DIR`), `~/.codex` (o `CODEX_HOME`) y `~/.agents/skills`.

**Qué se excluye a propósito:** los archivos de inicio de sesión y de claves (`.credentials.json`, `auth.json`, `.env`, `*.pem`…). Los archivos de configuración (`settings.json`, `config.toml`) se copian con las claves ocultas. **Las conversaciones se copian completas**. Si escribiste una contraseña en alguna, estará en la copia. Por eso, solo tu usuario puede abrir la carpeta. Usa un disco propio, de preferencia cifrado.

**A qué no tiene acceso:** los chats del sitio web y los proyectos que están solo en la nube. Para esos datos, solicita una exportación desde tu cuenta.

### El plazo de 30 días

De forma predeterminada, Claude Code borra de la computadora las conversaciones de hace más de 30 días ([documentación](https://code.claude.com/docs/en/claude-directory)). Para conservarlas durante un año, agrega lo siguiente a `~/.claude/settings.json`:

```json
{ "cleanupPeriodDays": 365 }
```

El mínimo es 1. El valor 0 genera un error.

## El proceso, de principio a fin

1. 🧠 **Tú** ejecutas el diagnóstico con `python3 planob.py raio-x`.
2. 🧠 **Tú** eliges el disco y ⚙️ el programa hace la copia con `python3 planob.py guardar /media/meu-disco --dias 90`.
3. ⚙️ Verifica la copia con `python3 planob.py conferir <cópia>`.
4. ⚙️ Simula el bloqueo con `python3 planob.py ensaio <cópia>`.
5. ⚙️ Prepara el traspaso con `python3 planob.py passar ~/projetos/loja`.
6. 🤖 **Otra IA** continúa. Abre la misma carpeta en esa IA y pídele «Lee PASSAGEM.md y continúa el trabajo hasta terminarlo».

Los comandos del 1 al 5 no usan IA. El paso 6 consume parte de la cuota del plan de la segunda IA.

## Qué se midió

El 23/12/2026, en un ejemplo de una tienda ficticia, Claude Code completó la mitad de un programa de caja y se detuvo. El kit redactó el documento de traspaso y Codex, de otra empresa, terminó el programa. Se cumplieron las 6 comprobaciones definidas de antemano y el archivo de prueba quedó intacto. Se hizo una sola prueba con una tarea pequeña. En esa computadora, Codex también leyó las instrucciones generales del propietario. Los archivos están en [`exemplo/`](exemplo/).

De una muestra de 240 conversaciones reales, 231 se convirtieron en texto legible. Las otras 9 correspondían exclusivamente a subagentes. Se superaron las 19 pruebas automatizadas.

## Si ya bloquearon tu cuenta

Entra en tu cuenta y presenta una apelación. Anthropic te pide que **no crees otra cuenta**, porque también bloquea las cuentas que se crean para eludir un bloqueo. En esa misma pantalla puedes exportar tus datos, con posibles restricciones según el motivo del bloqueo. Este kit no evita, revierte ni elude los bloqueos. ([Página oficial](https://support.claude.com/en/articles/8241253-safeguards-warnings-and-appeals))

Evita también usar tu suscripción de Claude en aplicaciones de terceros. Ese método de inicio de sesión está reservado para Claude Code y las aplicaciones de Anthropic. En otros programas, usa una clave de API. ([Términos](https://code.claude.com/docs/en/legal-and-compliance))

## Se complementa con

- Prepara las instrucciones y las skills para las dos IA con [agente-claude-codex](https://github.com/inematds/agente-claude-codex).
- Instala un programa de agente de código abierto con [opencode-distri](https://github.com/inematds/opencode-distri).
- Usa agentes que se ejecutan en tu computadora con [seu-time-no-openbot](https://github.com/inematds/seu-time-no-openbot).
- Aplica la misma idea a GitHub con [protegendo-seus-repos](https://github.com/inematds/protegendo-seus-repos).

Proyecto educativo y gratuito de [INEMA.CLUB](https://inema.club). La licencia está en el archivo `LICENSE`.
