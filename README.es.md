# Plan B de la IA

[![Plan B de la IA: si bloquean tu cuenta, tu trabajo continúa](guia/assets/banner-es.jpg)](https://inematds.github.io/plano-b-da-ia/guia/es/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## Qué es

El 16 de diciembre de 2026, una persona del equipo de Claude Code admitió que se habían bloqueado cuentas legítimas junto con las que habían incurrido en abusos. Si eso le pasa mañana a tu cuenta, ¿cuánto de tu trabajo podrías recuperar? Plan B de la IA es un kit gratuito para quienes usan Claude Code o Codex todos los días. Muestra qué está en riesgo en tu computadora, guarda una copia verificada de las conversaciones, las skills y las instrucciones, y prepara un documento de traspaso para que otra IA retome el trabajo donde lo dejó la primera. Requiere Python 3.9 o una versión posterior. Los archivos de tus proyectos (código y documentos) requieren una copia aparte.

## 📖 Guía de uso

Guía completa: **https://inematds.github.io/plano-b-da-ia/guia/es/** · Para construir el kit desde cero: **[PLAYBOOK.es.md](PLAYBOOK.es.md)** · Para completar: **[FICHA-PLANO-B.es.md](FICHA-PLANO-B.es.md)**

🎬 Video (en portugués): https://www.youtube.com/watch?v=oVATZb45Fgc

## Pídele a tu IA que lo haga contigo

```
Lee el repositorio https://github.com/inematds/plano-b-da-ia (README y planob.py).
Explícame en palabras simples qué guarda y a qué no tiene acceso. No cambies nada todavía.
Cuando te dé el visto bueno:
1. Descarga el kit en una carpeta mía y ejecuta las pruebas.
2. Ejecuta el diagnóstico y dime qué está en riesgo, sin mostrar el contenido de las conversaciones.
3. Pregúntame en qué disco guardar la copia. Muéstrame primero el tamaño (--simular) y haz la copia solo cuando te dé el visto bueno.
4. Verifica la copia, ejecuta el simulacro y dime qué faltó.
5. Ayúdame a completar FICHA-PLANO-B.es.md: cuál es la segunda IA, dónde está cada cosa y qué está solo en la nube.
6. Pregúntame con qué proyecto hacer la prueba, escribe el documento de traspaso y muéstrame el texto para que pueda quitar la información privada.
   Luego dime cómo abrir la misma carpeta en mi segunda IA y qué debo pegar allí.
Nunca envíes la copia a Internet ni a un repositorio público.
```

## Cuánto cuesta

La guía y el kit son gratuitos, y el programa no cobra por uso. Necesitas una computadora con Claude Code o Codex, espacio en disco y, para continuar el trabajo, una segunda IA, que usa la cuota de su propio plan. Precio del plan: consúltalo en el sitio oficial.

- **🧠 IA:** Si se lo pides, tu IA instala el kit y te ayuda con la ficha. Si te bloquean, la segunda IA lee el traspaso y continúa el trabajo. Eso gasta el límite del plan de cada una.
- **⚙️ Programa, sin IA:** El diagnóstico, la copia, la verificación, la lectura de las conversaciones, el traspaso y la prueba funcionan en tu computadora, sin llamar a ninguna IA y sin usar internet.

## Qué incluye el kit

Este kit te ayuda a seguir trabajando si bloquean tu cuenta de IA. Para eso, recibes lo siguiente:

**Un programa (`planob.py`) que hace 6 cosas:**

| Componente | Para qué sirve | Comando |
|---|---|---|
| Diagnóstico | Te muestra qué hay en tu computadora y cuántas conversaciones de Claude Code podrían desaparecer en los próximos 7 días | `raio-x` |
| Copia | Guarda conversaciones, habilidades (skills) e instrucciones en tu disco | `guardar` |
| Verificación | Comprueba que la copia esté completa | `conferir` |
| Lector de conversaciones | Convierte las conversaciones copiadas en texto que puedes abrir sin acceder a tu cuenta | `ler` |
| Traspaso | Escribe un resumen para que otra IA pueda continuar el trabajo | `passar` |
| Simulacro | Simula el bloqueo de la cuenta y te muestra qué te faltaría | `ensaio` |

**Y también incluye:**

- **[Ficha del Plan B](FICHA-PLANO-B.es.md)**: una hoja para anotar qué usas, dónde está y quién tomaría el relevo.
- **[Playbook](PLAYBOOK.es.md)**: el paso a paso para armar todo desde cero.
- **[Ejemplo completo](exemplo/)**: el caso de una tienda ficticia, con el traspaso que una IA le dejó a otra.
- **[23 pruebas](testes/)**: comprueban que el programa funcione en tu computadora.

---

## Instalación técnica

Un solo archivo, `planob.py`, que usa la biblioteca estándar de Python 3.9 o posterior. No accede a Internet, no consulta a ninguna IA y no borra nada tuyo. La segunda IA recibe el documento de traspaso y puede leer los archivos de la carpeta. Si hay datos de clientes, revisa primero el contrato. Se probó en Linux con Python 3.12 (23/12/2026). macOS usa las mismas carpetas. Las pruebas están pendientes en macOS y Windows.

```bash
git clone https://github.com/inematds/plano-b-da-ia
cd plano-b-da-ia
python3 -m unittest discover -s testes -p 'teste_*.py'
```

| Comando | Qué hace | ¿Cambia algo? |
|---|---|---|
| `python3 planob.py raio-x` | cuenta las conversaciones, las skills y las instrucciones, e indica a qué proyectos pertenecen las conversaciones que Claude Code va a borrar | no |
| `python3 planob.py guardar <disco>` | crea una copia fechada y la verifica. `--dias 30` incluye solo las conversaciones recientes y `--simular` solo muestra el tamaño | solo crea la copia |
| `python3 planob.py conferir <copia>` | compara cada archivo con su huella digital registrada e indica cuáles quedaron sin copiar | no |
| `python3 planob.py ler <copia> <salida>` | convierte las conversaciones en texto que puedes abrir en cualquier editor | solo crea el texto |
| `python3 planob.py passar <proyecto>` | escribe `PASSAGEM.md` a partir de la última conversación de esa carpeta. Con `--copia <copia>`, lee la conversación de la copia | crea un archivo |
| `python3 planob.py ensaio <copia>` | simula el bloqueo e indica qué se recuperó y qué falta | no |

**Dónde busca**. Revisa `~/.claude` (o `CLAUDE_CONFIG_DIR`), `~/.codex` (o `CODEX_HOME`) y `~/.agents/skills`.

**Qué excluye de la copia**. Omite los archivos de inicio de sesión y las claves (`.credentials.json`, `auth.json`, `.env`, `*.pem`…). También omite los archivos de configuración (`settings.json`, `config.toml`), porque suelen contener claves de conectores. Anota por separado los cambios que hayas hecho en esos archivos. Si un elemento principal (como `~/.claude/skills` o `CLAUDE.md`) es un enlace simbólico, el programa muestra adónde apunta y copia desde allí. Dentro de los elementos principales, solo sigue los enlaces que apuntan fuera si llevan a una skill completa. Omite los demás y los incluye en una lista. **Las conversaciones se copian completas**. Si escribiste una contraseña en alguna de ellas, también quedará en la copia. Por eso, solo se puede acceder a la carpeta con tu usuario. Usa un disco propio, de preferencia cifrado.

**Qué está fuera de su alcance**. Los chats del sitio web y los proyectos que solo están en la nube (solicita una exportación desde tu cuenta), así como los archivos de tus proyectos (usa git o tu copia de respaldo).

### El plazo de 30 días

De forma predeterminada, Claude Code borra de la computadora las conversaciones de más de 30 días ([documentación](https://code.claude.com/docs/en/claude-directory)). Para conservarlas durante un año, agrega lo siguiente a `~/.claude/settings.json`:

```json
{ "cleanupPeriodDays": 365 }
```

El mínimo es 1. El valor 0 da error.

## El proceso, de principio a fin

1. 🧠 **Tú** ejecutas el diagnóstico: `python3 planob.py raio-x`.
2. 🧠 **Tú** eliges el disco y ⚙️ el programa hace la copia: `python3 planob.py guardar /media/meu-disco --dias 90`.
3. ⚙️ Verificación: `python3 planob.py conferir <copia>`.
4. ⚙️ Simulacro de bloqueo: `python3 planob.py ensaio <copia>`.
5. ⚙️ Traspaso: `python3 planob.py passar ~/projetos/loja`.
6. 🤖 **Otra IA** continúa el trabajo. Abre la misma carpeta en esa IA y pídele «Lee PASSAGEM.md y continúa el trabajo hasta terminarlo».

Los comandos del 1 al 5 se ejecutan localmente, sin usar IA. El paso 6 consume parte de la cuota del plan de la segunda IA.

## Qué se midió

El 23/12/2026 se hizo una prueba con una tienda ficticia. Claude Code hizo la mitad de un programa de caja y se detuvo. El kit escribió el documento de traspaso y Codex, de otra empresa, terminó el programa. La verificación que se había preparado de antemano dio 6 de 6 y el archivo de prueba quedó intacto. Se hizo una sola ronda con una tarea pequeña. En esa computadora, Codex también leyó las instrucciones generales del propietario. Los archivos están en [`exemplo/`](exemplo/).

Para probar la lectura, seleccionamos al azar 120 conversaciones de Claude Code y 120 de Codex, de entre 2 KB y 3 MB, en una computadora de uso diario, y las procesamos con la función `conversa`. En 231 se podían leer las intervenciones. Las otras 9 solo contenían intervenciones de subagentes. Por privacidad, esas conversaciones se mantienen fuera del repositorio. Se aprobaron las 23 pruebas automáticas.

## Si ya bloquearon tu cuenta

Inicia sesión y presenta una apelación. Anthropic pide que **evites crear otra cuenta**, porque también bloquea las cuentas creadas para eludir un bloqueo. Desde la misma pantalla puedes exportar tus datos, con posibles restricciones según el motivo del bloqueo ([página oficial](https://support.claude.com/en/articles/8241253-safeguards-warnings-and-appeals)). El alcance del kit se limita al respaldo de tus datos locales y al traspaso del trabajo.

Usa el acceso de tu suscripción de Claude únicamente en Claude Code y en las aplicaciones de Anthropic, tal como establecen los [términos](https://code.claude.com/docs/en/legal-and-compliance). En otros programas, usa una clave de API.

## Se complementa con

- [agente-claude-codex](https://github.com/inematds/agente-claude-codex): prepara las instrucciones y las skills para ambas IA.
- [opencode-distri](https://github.com/inematds/opencode-distri): instala un programa de agente de código abierto.
- [seu-time-no-openbot](https://github.com/inematds/seu-time-no-openbot): agentes que funcionan en tu computadora.
- [protegendo-seus-repos](https://github.com/inematds/protegendo-seus-repos): aplica la misma idea a GitHub.

Proyecto educativo y gratuito de [INEMA.CLUB](https://inema.club). La licencia está en el archivo `LICENSE`.
