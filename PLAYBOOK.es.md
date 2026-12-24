# Playbook: arma tu Plan B de la IA, desde una carpeta vacía hasta el simulacro

## 1. Qué vas a construir

Una copia verificada de tu trabajo con IA en tu propio disco y un procedimiento probado para que otra IA pueda continuar si pierdes el acceso a tu cuenta.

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
- Haber usado Claude Code o Codex en esta computadora. Para el paso 7, una segunda IA con la sesión iniciada.
- El kit es gratis. El paso 7 consume parte de la cuota del plan de la segunda IA.
- Un disco con espacio disponible. Si usas IA todo el día, puedes acumular muchos GB de conversaciones. El paso 3 te muestra el tamaño de antemano.

## 3. Estructura final de carpetas

```
plano-b-da-ia/
├── planob.py            el programa completo
├── testes/teste_planob.py
├── FICHA-PLANO-B.md     la ficha que llenas
├── exemplo/             la tienda ficticia que se usa en la prueba
└── guia/                la página del proyecto
<seu disco>/
└── planob-AAAA-MM-DD_HHMMSS/
    ├── MANIFESTO.json   la huella digital (SHA-256) de cada archivo
    ├── claude/          sessoes, skills, instrucoes, config
    └── codex/           sessoes, skills, instrucoes, config
```

## 4. Pasos

### Paso 1 · Descargar y probar — 🧠 tú
```bash
git clone https://github.com/inematds/plano-b-da-ia && cd plano-b-da-ia
python3 -m unittest discover -s testes -p 'teste_*.py'
```
La última línea debe decir `OK` (todas las pruebas pasaron).

### Paso 2 · Hacer un diagnóstico — ⚙️ el programa
```bash
python3 planob.py raio-x
```
Aparece `CLAUDE` o `CODEX` (identificadores de cada herramienta) junto con el conteo. Si aparece `ATENÇÃO` (atención), hay conversaciones que Claude Code borrará pronto.

### Paso 3 · Copiar — 🧠 tú eliges el disco, ⚙️ el programa copia
```bash
python3 planob.py guardar <SEU_DISCO> --dias 90 --simular
python3 planob.py guardar <SEU_DISCO> --dias 90
```
El programa muestra `Guardado: <SEU_DISCO>/planob-…` (la ruta donde se guardó la copia). Si falta espacio, se detiene antes de copiar.

### Paso 4 · Verificar — ⚙️ el programa
```bash
python3 planob.py conferir <CÓPIA>
```
El programa debe mostrar `N de N arquivos íntegros` (N de N archivos íntegros).

### Paso 5 · Simular el bloqueo — ⚙️ el programa
```bash
python3 planob.py ensaio <CÓPIA>
```
Deben aparecer cinco líneas con `[ok]` (verificación superada). Cada `[FALTA]` (elemento faltante) es una tarea para tu ficha.

### Paso 6 · Escribir las notas de traspaso — ⚙️ el programa
```bash
python3 planob.py passar <SEU_PROJETO>
```
Comprueba que exista `<SEU_PROJETO>/PASSAGEM.md`. Léelo antes de usarlo.

### Paso 7 · Continuar con otra IA — 🤖 Codex u otra IA
Abre la misma carpeta en la segunda IA y pega lo siguiente.
```
Lee PASSAGEM.md y continúa el trabajo hasta terminarlo. Después ejecuta las pruebas del proyecto y muestra la salida.
```
Ejecuta tú mismo las pruebas del proyecto para verificar el resultado. Para el ejemplo del kit, usa este comando.
```bash
cd exemplo && python3 testar.py
```
La salida esperada es `6 de 6 conferências passaram` (6 de 6 verificaciones superadas).

### Construir el programa con tu IA (opcional) — 🤖 Claude Code o Codex
```
Crea planob.py en un solo archivo, con Python 3.9+, usando solo la biblioteca estándar, sin acceso a internet y sin borrar nada.
Implementa estos comandos: raio-x (cuenta las sesiones, las skills y las instrucciones de Claude Code y Codex e indica qué sesiones
superan el plazo de cleanupPeriodDays, que por defecto es de 30 días), guardar (crea una copia con fecha y un MANIFESTO.json con SHA-256,
excluye los archivos de inicio de sesión, enmascara las claves de la configuración y se detiene antes de copiar si falta espacio en el disco), conferir,
ler (convierte las sesiones .jsonl de ambas IA a Markdown y oculta las claves), passar (genera PASSAGEM.md a partir de la última
conversación de la carpeta) y ensaio (indica qué se puede recuperar de la copia). Escribe pruebas para cada regla, incluidas
«no copia los datos de inicio de sesión» y «no modifica nada del usuario». Antes, lee una sesión real de cada IA para ver su formato.
```

## 5. Programar y supervisar

Para hacer una copia todos los lunes a las 9 h, agrega esta línea con `crontab -e`.
```
0 9 * * 1 cd <PASTA_DO_KIT> && python3 planob.py guardar <SEU_DISCO> --dias 90 >> <SEU_DISCO>/planob.log 2>&1
```
Comprueba si se ejecutó con `tail <SEU_DISCO>/planob.log`. Para detener las copias programadas, borra la línea. El kit conserva las copias antiguas, así que revisa el disco de vez en cuando. La programación es una sugerencia y quedó fuera de las pruebas del kit.

## 6. Qué hacer si algo falla

| Qué aparece | Qué hacer |
|---|---|
| `não cabe` (espacio insuficiente) | usa otro disco o un valor menor para `--dias` |
| `não achei conversa com fala feita nesta pasta` (no se encontró una conversación con mensajes en esta carpeta) | ejecuta el comando con la ruta de la carpeta donde abriste la IA |
| conversaciones de Codex `sem fala` (sin mensajes) | Codex cambió el formato de los registros en 2026. La versión 1.0.0 lee ambos formatos. Si vuelve a ocurrir, abre un issue |
| `mudou` (cambió) al ejecutar `conferir` | alguien editó la copia. Haz otra |

## 7. Próximos pasos

- Para agregar otra herramienta, incluye su carpeta en las funciones `casas` y `partes` y su formato en `conversa`.
- Llena la [ficha](FICHA-PLANO-B.es.md) y repite el simulacro cada tres meses.
