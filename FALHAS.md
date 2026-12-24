# FALHAS

| data | o que quebrou | menor correção | prompt \| infra |
|---|---|---|---|
| 23/12/2026 | `ler` dizia "sem fala" nas conversas novas do Codex: as falas passaram para `item_completed` | ler os dois formatos, com reserva pela mensagem crua; teste com o formato real | infra |
| 23/12/2026 | cópia sem checar espaço, numa máquina com 180 GB de conversas | conta o tamanho antes, para se não couber, `--dias` e `--simular` | prompt |
