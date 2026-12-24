# Playbook: arma tu Plan B de la IA, desde una carpeta vacía hasta el simulacro

## 1. Qué vas a construir

Una copia verificada de tu trabajo con IA, guardada en tu propio disco, y un procedimiento probado para que otra IA pueda continuar si tu cuenta deja de funcionar.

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
- Debes haber usado Claude Code o Codex en esta computadora. Para el paso 7, necesitas una segunda IA con la sesión iniciada.
- Costo del kit: cero. El paso 7 consume parte de la cuota del plan de la segunda IA.
- Reemplaza lo que está entre `<` y `>` por tu propia ruta. Por ejemplo, `<TU_DISCO>` se convierte en `/media/backup` y `<COPIA>` en `/media/backup/planob-2026-12-23_212015`.
- Un disco con espacio suficiente. Si usas IA todo el día, podrías tener varios GB de conversaciones. El paso 3 muestra el tamaño antes de copiar.

## 3. El árbol final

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
    ├── claude/          sesiones, skills e instrucciones
    └── codex/           sesiones, skills e instrucciones
```

## 4. Pasos

### Paso 1 · Descargar y probar — 🧠 tú
```bash
git clone https://github.com/inematds/plano-b-da-ia && cd plano-b-da-ia
python3 -m unittest discover -s testes -p 'teste_*.py'
```
Verificación: la última línea dice `OK` (las pruebas pasaron).

### Paso 2 · Diagnóstico — ⚙️ programa
```bash
python3 planob.py raio-x
```
Verificación: aparece `CLAUDE` o `CODEX` (la etiqueta de cada herramienta) junto con el recuento. Si aparece `ATENÇÃO` (advertencia), hay conversaciones que Claude Code está por eliminar.

### Paso 3 · Copiar — 🧠 tú eliges el disco, ⚙️ el programa copia
```bash
python3 planob.py guardar <TU_DISCO> --dias 90 --simular
python3 planob.py guardar <TU_DISCO> --dias 90
```
Verificación: `Guardado: <TU_DISCO>/planob-…` (indica dónde se guardó la copia). Si no hay suficiente espacio, el programa se detiene antes de copiar.

### Paso 4 · Verificar — ⚙️ programa
```bash
python3 planob.py conferir <COPIA>
```
Verificación: `N de N arquivos íntegros` (N de N archivos íntegros). Si algún archivo no se copió, aparece en la lista y el comando termina con un error.

### Paso 5 · Simular el bloqueo — ⚙️ programa
```bash
python3 planob.py ensaio <COPIA>
```
Verificación: cinco líneas con `[ok]` (verificación superada). Cada `[FALTA]` (elemento faltante) es una tarea para tu ficha.

### Paso 6 · Escribir el documento de traspaso — ⚙️ programa
```bash
python3 planob.py passar <TU_PROYECTO>
# si la conversación ya no aparece en la aplicación, usa la copia:
python3 planob.py passar <TU_PROYECTO> --copia <COPIA>
```
Verificación: existe `<TU_PROYECTO>/PASSAGEM.md`. Léelo antes de usarlo, porque la segunda IA recibirá ese texto.

### Paso 7 · Continuar con otra IA — 🤖 Codex u otra IA
Abre la misma carpeta en la segunda IA y pega lo siguiente:
```
Lee PASSAGEM.md y continúa el trabajo hasta terminarlo. Después ejecuta las pruebas del proyecto y muestra la salida.
```
Verificación: ejecuta tú mismo las pruebas del proyecto. En el ejemplo del kit:
```bash
cd exemplo && python3 testar.py
```
Salida esperada: `6 de 6 conferências passaram` (se superaron 6 de 6 verificaciones).

### Construir el programa con tu IA (opcional) — 🤖 Claude Code o Codex
```
Crea planob.py en un solo archivo, con Python 3.9 o posterior y solo la biblioteca estándar, sin acceso a Internet y sin borrar nada.
Comandos: raio-x (cuenta las sesiones, skills e instrucciones de Claude Code y Codex, y avisa qué sesiones
superan el plazo cleanupPeriodDays, que por defecto es de 30 días), guardar (crea una copia con fecha y un MANIFESTO.json con SHA-256,
excluye los archivos de inicio de sesión y de configuración, y se detiene antes de copiar si no hay espacio en el disco), conferir,
ler (convierte las sesiones .jsonl de ambas IA a Markdown y oculta las claves), passar (crea PASSAGEM.md a partir de la última
conversación de la carpeta) y ensaio (indica qué se puede recuperar de la copia). Escribe pruebas para cada regla, incluidas
«no copia los datos de inicio de sesión» y «no modifica nada del usuario». Antes, lee una sesión real de cada IA para ver el formato.
```

## 5. Programar y dar seguimiento

Para hacer una copia todos los lunes a las 9:00, agrega esta línea en `crontab -e`:
```
0 9 * * 1 cd <CARPETA_DEL_KIT> && python3 planob.py guardar <TU_DISCO> --dias 90 >> <TU_DISCO>/planob.log 2>&1
```
Comprueba si se ejecutó con `tail <TU_DISCO>/planob.log`. Para detener las copias programadas, borra la línea. El kit conserva las copias antiguas, así que revisa el disco de vez en cuando. La programación es una sugerencia y no se incluyó en las pruebas del kit.

## 6. Si algo falla

| Qué aparece | Qué hacer |
|---|---|
| `não cabe` (no hay espacio suficiente) | Usa otro disco o un valor menor de `--dias` |
| `não achei conversa com fala feita nesta pasta` (no se encontró ninguna conversación con intervenciones en esta carpeta) | Ejecuta el comando con la ruta de la carpeta donde abriste la IA |
| Conversaciones de Codex `sem fala` (sin intervenciones) | Codex cambió el formato de sus registros en 2026. La versión actual lee ambos formatos. Si vuelve a ocurrir, abre una issue |
| `mudou` (cambió) al verificar | Alguien editó la copia. Haz otra |

## 7. Próximos pasos

- Agrega otra herramienta. Incluye su carpeta en las funciones `casas` y `partes`, y su formato en `conversa`.
- Completa la [ficha](FICHA-PLANO-B.es.md) y repite el simulacro cada tres meses.
