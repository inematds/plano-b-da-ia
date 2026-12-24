# Plan B de la IA

[![Plan B de la IA: si bloquean tu cuenta, tu trabajo continúa](guia/assets/banner-es.jpg)](https://inematds.github.io/plano-b-da-ia/guia/es/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## Qué es

El 16 de diciembre de 2026, una persona del equipo de Claude Code admitió que se bloquearon cuentas legítimas junto con cuentas que se usaban de forma abusiva. Si mañana le pasa a tu cuenta, ¿qué queda de tu trabajo? Plan B de la IA es un kit gratuito para quienes usan Claude Code o Codex a diario. Te muestra qué está en riesgo en tu computadora, guarda una copia verificada de tus conversaciones, skills e instrucciones, y prepara un documento para que otra IA retome el trabajo donde lo dejó la primera. Requiere Python 3.9 o posterior. Los archivos de tus proyectos (código, documentos) necesitan una copia aparte.

## 📖 Guía de uso

Guía completa: **https://inematds.github.io/plano-b-da-ia/guia/es/** · Para construirlo desde cero: **[PLAYBOOK.md](PLAYBOOK.es.md)** · Para completar: **[FICHA-PLANO-B.md](FICHA-PLANO-B.es.md)**

## Pídele a tu IA que lo haga contigo

```
Lee el repositorio https://github.com/inematds/plano-b-da-ia (README y planob.py).
Explícame en palabras sencillas qué guarda y a qué no tiene acceso. Todavía no cambies nada.
Cuando te dé el visto bueno:
1. Descarga el kit en una carpeta mía y ejecuta las pruebas.
2. Ejecuta el diagnóstico y dime qué está en riesgo, sin mostrar el contenido de las conversaciones.
3. Pregúntame en qué disco guardar la copia. Muéstrame el tamaño antes (--simular) y haz la copia solo con mi autorización.
4. Verifica la copia, ejecuta el simulacro y dime qué faltó.
5. Ayúdame a completar FICHA-PLANO-B.md: cuál es la segunda IA, dónde está cada cosa y qué está solo en la nube.
6. Pregúntame con qué proyecto hacer la prueba, escribe el documento para retomar el trabajo y muéstrame el texto para que pueda quitar cualquier información privada.
   Después dime cómo abrir la misma carpeta en mi segunda IA y qué texto pegar en ella.
Nunca envíes la copia a internet ni a un repositorio público.
```

---

## Instalación técnica

Un solo archivo, `planob.py`, que usa la biblioteca estándar de Python 3.9 o posterior. No accede a internet, no recurre a ninguna IA y no borra nada tuyo. La segunda IA recibe el documento para retomar el trabajo y puede leer los archivos de la carpeta. Si hay datos de clientes, revisa el contrato antes. Se probó en Linux con Python 3.12 (23/12/2026). macOS usa las mismas carpetas. No se hicieron pruebas en macOS ni en Windows.

```bash
git clone https://github.com/inematds/plano-b-da-ia
cd plano-b-da-ia
python3 -m unittest discover -s testes -p 'teste_*.py'
```

| Comando | Qué hace | ¿Cambia algo? |
|---|---|---|
| `python3 planob.py raio-x` | cuenta las conversaciones, skills e instrucciones e indica a qué proyectos pertenecen las conversaciones que Claude Code va a borrar | no |
| `python3 planob.py guardar <disco>` | crea una copia con fecha y verificación. `--dias 30` copia solo las conversaciones recientes y `--simular` solo muestra el tamaño | solo crea la copia |
| `python3 planob.py conferir <cópia>` | compara cada archivo con la huella digital registrada e indica cuáles no se copiaron | no |
| `python3 planob.py ler <cópia> <saída>` | convierte las conversaciones en texto que puedes abrir en cualquier editor | solo crea el texto |
| `python3 planob.py passar <projeto>` | escribe `PASSAGEM.md` a partir de la última conversación de esa carpeta. Con `--copia <cópia>` usa la copia | crea un archivo |
| `python3 planob.py ensaio <cópia>` | simula el bloqueo e indica qué se recuperó y qué falta | no |

**Dónde busca:** `~/.claude` (o `CLAUDE_CONFIG_DIR`), `~/.codex` (o `CODEX_HOME`) y `~/.agents/skills`.

**Qué se excluye a propósito:** los archivos de inicio de sesión y de claves (`.credentials.json`, `auth.json`, `.env`, `*.pem`…). Los archivos de configuración (`settings.json`, `config.toml`) se copian con los campos de claves ocultos. En JSON se oculta todo lo que está en `env` y `headers`. En TOML se ocultan los campos cuyo nombre hace referencia a una clave, contraseña o token. Los enlaces que apuntan fuera de las carpetas se siguen únicamente cuando la skill completa es un enlace. **Las conversaciones se copian completas**. Si escribiste una contraseña en alguna, quedará en la copia. Por eso solo tu usuario tiene acceso a la carpeta. Usa un disco propio, de preferencia cifrado.

**A qué no tiene acceso:** a los chats del sitio web y a los proyectos que solo están en la nube (solicita la exportación desde tu cuenta), ni a los archivos de tus proyectos (usa git o tu copia de seguridad).

### El plazo de 30 días

Por defecto, Claude Code borra de la computadora las conversaciones de más de 30 días ([documentación](https://code.claude.com/docs/en/claude-directory)). Para conservarlas durante un año, agrega lo siguiente en `~/.claude/settings.json`:

```json
{ "cleanupPeriodDays": 365 }
```

El mínimo es 1. El valor 0 genera un error.

## El proceso, de principio a fin

1. 🧠 **Tú** ejecutas el diagnóstico: `python3 planob.py raio-x`.
2. 🧠 **Tú** eliges el disco y ⚙️ el programa hace la copia: `python3 planob.py guardar /media/meu-disco --dias 90`.
3. ⚙️ Verificación: `python3 planob.py conferir <cópia>`.
4. ⚙️ Simulacro de bloqueo: `python3 planob.py ensaio <cópia>`.
5. ⚙️ Documento para retomar el trabajo: `python3 planob.py passar ~/projetos/loja`.
6. 🤖 **Otra IA** continúa. Abre la misma carpeta en esa IA y pídele «Lee PASSAGEM.md y continúa el trabajo hasta terminarlo».

Los comandos del 1 al 5 no usan IA. El paso 6 consume parte de la cuota del plan de la segunda IA.

## Qué se midió

El 23/12/2026 se hizo una prueba con una tienda ficticia. Claude Code desarrolló la mitad de un programa de caja y se detuvo. El kit escribió el documento para retomar el trabajo y Codex, de otra empresa, terminó el programa. La verificación preparada de antemano dio un resultado de 6 de 6 y el archivo de prueba quedó intacto. Fue una sola ronda con una tarea pequeña. En esa computadora, Codex también leyó las instrucciones generales del dueño. Los archivos están en [`exemplo/`](exemplo/).

Lectura: seleccionamos al azar 120 conversaciones de Claude Code y 120 de Codex, de 2 KB a 3 MB, en una computadora de uso diario, y las procesamos con la función `conversa`. De ellas, 231 tenían intervenciones legibles y las otras 9 solo contenían intervenciones de subagentes. Las conversaciones son privadas y no se incluyen aquí. Pruebas automatizadas: 23 de 23 aprobadas.

## Si tu cuenta ya fue bloqueada

Inicia sesión y presenta una apelación. Anthropic te pide que **no crees otra cuenta**, porque también bloquea las cuentas creadas para eludir un bloqueo. Desde la misma pantalla puedes exportar tus datos, con posibles restricciones según el motivo del bloqueo ([página oficial](https://support.claude.com/en/articles/8241253-safeguards-warnings-and-appeals)). Este kit no evita, revierte ni elude un bloqueo.

Tampoco vincules tu suscripción de Claude a una aplicación de terceros. Los [términos](https://code.claude.com/docs/en/legal-and-compliance) reservan ese inicio de sesión para Claude Code y las aplicaciones de Anthropic. En otros programas, usa una clave de API.

## Se complementa con

- [agente-claude-codex](https://github.com/inematds/agente-claude-codex): prepara las instrucciones y skills para ambas IA.
- [opencode-distri](https://github.com/inematds/opencode-distri): instala un programa de agente de código abierto.
- [seu-time-no-openbot](https://github.com/inematds/seu-time-no-openbot): usa agentes que se ejecutan en tu computadora.
- [protegendo-seus-repos](https://github.com/inematds/protegendo-seus-repos): aplica la misma idea a GitHub.

Proyecto educativo y gratuito de [INEMA.CLUB](https://inema.club). La licencia está en el archivo `LICENSE`.
