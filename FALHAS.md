# FALHAS

| data | o que quebrou | menor correção | prompt \| infra |
|---|---|---|---|
| 23/12/2026 | `ler` dizia "sem fala" nas conversas novas do Codex: as falas passaram para `item_completed` | ler os dois formatos, com reserva pela mensagem crua; teste com o formato real | infra |
| 23/12/2026 | cópia sem checar espaço, numa máquina com 180 GB de conversas | conta o tamanho antes, para se não couber, `--dias` e `--simular` | prompt |
| 23/12/2026 | conferência: filtro de TOML deixava valor curto ou com espaço; raiz que é atalho era seguida sem aviso | ocultar o valor inteiro por campo; mostrar o destino da raiz antes de copiar (pular deixava de copiar as conversas de quem usa duas contas) + testes | prompt |
| 23/12/2026 | revisor: chave dentro de JSON (`"API_KEY":"…"`) passava pelo filtro e ia na cópia do `settings.json` | mascarar o JSON pela estrutura (env, headers, nome de chave) + teste | prompt |
| 23/12/2026 | revisor: atalho podia levar arquivo privado de outra pasta; falha de cópia não reprovava a conferência; `passar` não lia da cópia | pular atalho para fora, contar falhas, opção `--copia` + testes | prompt |
| 23/12/2026 | três conferências seguidas acharam um formato novo de chave que o filtro de ajustes deixava passar | parar de remendar: ajustes fora da cópia, código de máscara removido | prompt |
