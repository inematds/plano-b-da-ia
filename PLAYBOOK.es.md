# Playbook: arma tu Plan B de la IA, desde una carpeta vacía hasta el simulacro

## 1. Qué vas a construir

Una copia verificada de tu trabajo con IA, en tu propio disco, y un procedimiento probado para que otra IA pueda continuar si tu cuenta deja de funcionar.

```mermaid
flowchart LR
  A[Claude Code y Codex en tu computadora] --> B[diagnóstico]
  B --> C[guardar en tu disco]
  C --> D[verificar]
  D --> E[simulacro de bloqueo]
  A --> F[preparar el traspaso: PASSAGEM.md]
  F --> G[otra IA continúa]
```

## 2. Antes de empezar

- Python 3.9 o posterior y git. Probado en Linux con Python 3.12 el 23/12/2026.
- Claude Code o Codex que ya hayas usado en esta computadora. Para el paso 7, una segunda IA con la sesión iniciada.
- Costo del kit: cero. El paso 7 consume parte de la cuota del plan de la segunda IA.
- Sustituye lo que está entre `<` y `>` por tu propia ruta. Por ejemplo, `<TU_DISCO>` se convierte en `/media/backup` y `<COPIA>` en `/media/backup/planob-2026-12-23_212015`.
- Un disco con espacio disponible. Si usas IA todo el día, tus conversaciones pueden ocupar muchos GB. El paso 3 te muestra cuánto ocupan antes de copiarlas.

## 3. La estructura final

```
plano-b-da-ia/
├── planob.py            el programa completo
├── testes/teste_planob.py
├── FICHA-PLANO-B.es.md     la ficha que debes completar
├── exemplo/             la tienda ficticia que se usa en la prueba
└── guia/                la página del proyecto
<tu disco>/
└── planob-AAAA-MM-DD_HHMMSS/
    ├── MANIFESTO.json   la huella digital (SHA-256) de cada archivo
    ├── claude/          sesiones, habilidades, instrucciones, configuración
    └── codex/           sesiones, habilidades, instrucciones, configuración
```

## 4. Pasos

### Paso 1 · Descargar y probar — 🧠 tú
```bash
git clone https://github.com/inematds/plano-b-da-ia && cd plano-b-da-ia
python3 -m unittest discover -s testes -p 'teste_*.py'
```
Comprueba que la última línea diga `OK` (las pruebas se completaron correctamente).

### Paso 2 · Diagnóstico — ⚙️ programa
```bash
python3 planob.py raio-x
```
Comprueba que aparezca `CLAUDE` o `CODEX` con el recuento. Si aparece `ATENÇÃO` (atención), hay conversaciones que Claude Code está por borrar porque se acerca el fin del plazo de conservación.

### Paso 3 · Copiar — 🧠 tú eliges el disco, ⚙️ el programa copia
```bash
python3 planob.py guardar <TU_DISCO> --dias 90 --simular
python3 planob.py guardar <TU_DISCO> --dias 90
```
Comprueba que aparezca `Guardado: <TU_DISCO>/planob-…` (indica dónde quedó guardada la copia). Si no hay espacio suficiente, el programa se detiene antes de copiar.

### Paso 4 · Verificar — ⚙️ programa
```bash
python3 planob.py conferir <COPIA>
```
Comprueba que aparezca `N de N arquivos íntegros` (N de N archivos íntegros). Si algún archivo quedó sin copiar, aparece en la lista y el comando termina con un error.

### Paso 5 · Simular el bloqueo — ⚙️ programa
```bash
python3 planob.py ensaio <COPIA>
```
Comprueba que aparezcan cinco líneas con `[ok]` (verificación correcta). Cada `[FALTA]` (elemento pendiente) es una tarea para tu ficha.

### Paso 6 · Escribir el documento de traspaso — ⚙️ programa
```bash
python3 planob.py passar <TU_PROYECTO>
# Si la conversación ya no aparece en la aplicación, usa la copia:
python3 planob.py passar <TU_PROYECTO> --copia <COPIA>
```
Comprueba que exista `<TU_PROYECTO>/PASSAGEM.md`. Léelo antes de usarlo, porque la segunda IA recibirá ese texto.

### Paso 7 · Continuar en otra IA — 🤖 Codex u otra
Abre la misma carpeta en la segunda IA y pega lo siguiente:
```
Lee PASSAGEM.md y continúa el trabajo hasta terminarlo. Luego ejecuta las pruebas del proyecto y muestra la salida.
```
Para verificarlo, ejecuta tú mismo las pruebas del proyecto. En el ejemplo del kit:
```bash
cd exemplo && python3 testar.py
```
Debería aparecer `6 de 6 conferências passaram` (las seis verificaciones se completaron correctamente).

### Construir el programa con tu IA (opcional) — 🤖 Claude Code o Codex
```
Crea planob.py en un solo archivo, con Python 3.9 o posterior. Usa solo la biblioteca estándar, sin internet y sin borrar nada.
Comandos: raio-x (cuenta las sesiones, habilidades e instrucciones de Claude Code y Codex y avisa qué sesiones
superan el plazo de cleanupPeriodDays, que por defecto es de 30 días), guardar (crea una copia con fecha y un MANIFESTO.json con SHA-256,
excluye los archivos de inicio de sesión, oculta las claves en la configuración y se detiene si no hay espacio en el disco), conferir,
ler (convierte las sesiones .jsonl de ambas IA a Markdown y oculta las claves), passar (genera PASSAGEM.md a partir de la última
conversación de la carpeta) y ensaio (indica qué se puede recuperar de la copia). Escribe pruebas para cada regla, incluidas
«excluye los datos de inicio de sesión» y «no modifica ningún dato del usuario». Primero, lee una sesión real de cada IA para conocer su formato.
```

## 5. Programar y revisar las copias

Para hacer una copia todos los lunes a las 9 h, agrega esta línea con `crontab -e`:
```
0 9 * * 1 cd <CARPETA_DEL_KIT> && python3 planob.py guardar <TU_DISCO> --dias 90 >> <TU_DISCO>/planob.log 2>&1
```
Revisa si se ejecutó con `tail <TU_DISCO>/planob.log`. Para detener las copias programadas, borra la línea. El kit conserva las copias antiguas. Revisa el disco de vez en cuando. La programación es opcional y las pruebas del kit no la cubren.

## 6. Qué hacer si algo falla

| Qué aparece | Qué hacer |
|---|---|
| `não cabe` (espacio insuficiente) | usa otro disco o reduce el valor de `--dias` |
| `não achei conversa com fala feita nesta pasta` (no se encontró ninguna conversación con mensajes en esta carpeta) | ejecuta el comando con la ruta de la carpeta donde abriste la IA |
| conversaciones de Codex `sem fala` (sin mensajes) | Codex cambió el formato de sus registros en 2026. La versión actual lee ambos formatos. Si vuelve a ocurrir, abre un issue |
| `mudou` (el archivo cambió) al ejecutar `conferir` | alguien modificó la copia. Haz una nueva |

## 7. Próximos pasos

- Para agregar otra herramienta, incluye su carpeta en las funciones `casas` y `partes`, y su formato en `conversa`.
- Completa la [ficha](FICHA-PLANO-B.es.md) y repite el simulacro cada tres meses.
