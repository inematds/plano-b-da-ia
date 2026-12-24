# Playbook: arma tu Plan B de la IA, desde una carpeta vacía hasta el simulacro

## 1. Lo que vas a construir

Una copia verificada de tu trabajo con IA, guardada en tu propio disco, y un procedimiento probado para que otra IA continúe si pierdes el acceso a tu cuenta.

```mermaid
flowchart LR
  A[Claude Code y Codex en tu computadora] --> B[diagnóstico]
  B --> C[guardar en tu disco]
  C --> D[verificar]
  D --> E[simular la pérdida de acceso]
  A --> F[traspaso: PASSAGEM.md]
  F --> G[otra IA continúa]
```

## 2. Antes de empezar

- Python 3.9 o posterior y git. Probado en Linux con Python 3.12 el 23/12/2026.
- Claude Code o Codex que ya hayas usado en esta computadora. Para el paso 7, necesitas una segunda IA con la sesión iniciada.
- Costo del kit: cero. El paso 7 consume parte de la cuota del plan de la segunda IA.
- Sustituye lo que está entre `<` y `>` por tu propia ruta. Por ejemplo, `<SEU_DISCO>` se convierte en `/media/backup` y `<CÓPIA>` en `/media/backup/planob-2026-12-23_212015`.
- Un disco con espacio disponible. Si usas IA todo el día, tus conversaciones pueden ocupar varios GB. El paso 3 te muestra el tamaño antes de copiar.

## 3. El árbol final

```
plano-b-da-ia/
├── planob.py            o programa inteiro
├── testes/teste_planob.py
├── FICHA-PLANO-B.md     o que você preenche
├── exemplo/             a loja fictícia usada na prova
└── guia/                a página do projeto
<seu disco>/
└── planob-AAAA-MM-DD_HHMMSS/
    ├── MANIFESTO.json   a impressão digital (SHA-256) de cada arquivo
    ├── claude/          sessoes, skills, instrucoes, config
    └── codex/           sessoes, skills, instrucoes, config
```

## 4. Pasos

### Paso 1 · Descargar y probar — 🧠 tú
```bash
git clone https://github.com/inematds/plano-b-da-ia && cd plano-b-da-ia
python3 -m unittest discover -s testes -p 'teste_*.py'
```
Verifica que la última línea diga `OK` (todas las pruebas pasaron).

### Paso 2 · Diagnóstico — ⚙️ programa
```bash
python3 planob.py raio-x
```
Verifica que aparezca `CLAUDE` o `CODEX` (la herramienta detectada) con el recuento. Si aparece `ATENÇÃO` (atención), hay conversaciones próximas a la fecha en que Claude Code las elimina.

### Paso 3 · Copiar — 🧠 tú eliges el disco, ⚙️ el programa copia
```bash
python3 planob.py guardar <SEU_DISCO> --dias 90 --simular
python3 planob.py guardar <SEU_DISCO> --dias 90
```
Verifica que aparezca `Guardado: <SEU_DISCO>/planob-…` (la ruta donde se guardó la copia). Si no hay espacio suficiente, el programa se detiene antes de copiar.

### Paso 4 · Verificar — ⚙️ programa
```bash
python3 planob.py conferir <CÓPIA>
```
Verifica que aparezca `N de N arquivos íntegros` (N de N archivos íntegros). Si algún archivo no se copió, aparecerá en la lista y el comando terminará con un error.

### Paso 5 · Simular la pérdida de acceso — ⚙️ programa
```bash
python3 planob.py ensaio <CÓPIA>
```
Verifica que aparezcan cinco líneas `[ok]` (comprobación superada). Cada `[FALTA]` (elemento faltante) indica una tarea para tu ficha.

### Paso 6 · Escribir el traspaso — ⚙️ programa
```bash
python3 planob.py passar <SEU_PROJETO>
# se a conversa já sumiu do app, use a cópia:
python3 planob.py passar <SEU_PROJETO> --copia <CÓPIA>
```
Verifica que exista `<SEU_PROJETO>/PASSAGEM.md`. Léelo antes de usarlo, porque la segunda IA recibirá ese texto.

### Paso 7 · Continuar con otra IA — 🤖 Codex u otra
Abre la misma carpeta en la segunda IA y pega lo siguiente.
```
Lee PASSAGEM.md y continúa el trabajo hasta terminarlo. Luego ejecuta las pruebas del proyecto y muestra la salida.
```
Para verificarlo, ejecuta tú mismo las pruebas del proyecto. En el ejemplo del kit, usa este comando.
```bash
cd exemplo && python3 testar.py
```
La salida esperada es `6 de 6 conferências passaram` (pasaron las seis comprobaciones).

### Construir el programa con tu IA (opcional) — 🤖 Claude Code o Codex
```
Crea planob.py en un solo archivo, con Python 3.9 o posterior y solo la biblioteca estándar. No uses internet ni borres nada.
Incluye estos comandos: raio-x (cuenta las sesiones, skills e instrucciones de Claude Code y Codex, y avisa qué
sesiones superan el plazo cleanupPeriodDays, de 30 días por defecto), guardar (crea una copia con fecha y un
MANIFESTO.json con SHA-256, excluye los archivos de inicio de sesión, oculta las claves de la configuración
y se detiene antes de copiar si falta espacio en el disco), conferir, ler (convierte las sesiones .jsonl
de las dos IA a Markdown y oculta las claves), passar (genera PASSAGEM.md a partir de la última conversación
de la carpeta) y ensaio (indica qué se puede recuperar de la copia). Escribe pruebas para cada regla, incluidas
«no copia las credenciales de inicio de sesión» y «no modifica nada del usuario». Antes de empezar, lee una sesión
real de cada IA para ver su formato.
```

## 5. Programar y revisar

Para hacer una copia todos los lunes a las 9 h, agrega esta línea en `crontab -e`.
```
0 9 * * 1 cd <PASTA_DO_KIT> && python3 planob.py guardar <SEU_DISCO> --dias 90 >> <SEU_DISCO>/planob.log 2>&1
```
Usa `tail <SEU_DISCO>/planob.log` para comprobar si se ejecutó. Para detener las copias programadas, borra la línea. Revisa el disco de vez en cuando, porque el kit conserva las copias anteriores. La programación es opcional y quedó fuera de las pruebas del kit.

## 6. Si algo falla

| Lo que aparece | Qué hacer |
|---|---|
| `não cabe` (no hay espacio suficiente) | usa otro disco o un valor menor para `--dias` |
| `não achei conversa com fala feita nesta pasta` (no se encontró ninguna conversación con mensajes en esta carpeta) | ejecuta el comando con la ruta de la carpeta en la que abriste la IA |
| conversaciones de Codex `sem fala` (sin mensajes) | Codex cambió el formato de sus registros en 2026 y la versión actual admite ambos formatos. Si vuelve a ocurrir, abre un issue |
| `mudou` (se modificó) al ejecutar `conferir` | alguien editó la copia. Haz otra |

## 7. Próximos pasos

- Para agregar otra herramienta, incluye su carpeta en las funciones `casas` y `partes`, y su formato en `conversa`.
- Completa la [ficha](FICHA-PLANO-B.es.md) y repite el simulacro cada tres meses.
