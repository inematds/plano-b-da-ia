# Plano B da IA

[![Plano B da IA: se bloquearem a sua conta, o seu trabalho continua](guia/assets/banner.jpg)](https://inematds.github.io/plano-b-da-ia/guia/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## O que é

Em 16 de dezembro de 2026, uma pessoa da equipe do Claude Code admitiu que contas legítimas foram bloqueadas junto com as de abuso. Se isso acontecer com a sua amanhã, o que sobra do seu trabalho? O Plano B da IA é um kit gratuito para quem usa Claude Code ou Codex todo dia. Ele mostra o que está em risco no seu computador, guarda uma cópia conferida das conversas, skills e instruções, e escreve a passagem para outra IA continuar de onde a primeira parou. Precisa de Python 3.9 ou mais novo. Os arquivos dos seus projetos (código, documentos) precisam de uma cópia à parte.

## 📖 Guia de uso

Guia completo: **https://inematds.github.io/plano-b-da-ia/guia/** · Construir do zero: **[PLAYBOOK.md](PLAYBOOK.md)** · Para preencher: **[FICHA-PLANO-B.md](FICHA-PLANO-B.md)**

🎬 Vídeo: https://www.youtube.com/watch?v=oVATZb45Fgc

## Peça para a sua IA fazer com você

```
Leia o repositório https://github.com/inematds/plano-b-da-ia (README e planob.py).
Me explique em linguagem simples o que ele guarda e o que ele não alcança. Não mude nada ainda.
Depois do meu sim:
1. Baixe o kit numa pasta minha e rode os testes.
2. Rode o raio-x e me diga o que está em risco, sem mostrar o conteúdo das conversas.
3. Me pergunte em que disco guardar a cópia. Mostre o tamanho antes (--simular) e só copie com o meu sim.
4. Confira a cópia, rode o ensaio e me diga o que faltou.
5. Me ajude a preencher a FICHA-PLANO-B.md: segunda IA, onde está cada coisa e o que está só na nuvem.
6. Me pergunte qual projeto testar, escreva a passagem e me mostre o texto para eu tirar o que for privado.
   Depois me diga como abrir a mesma pasta na minha segunda IA e o que colar nela.
Nunca mande a cópia para a internet nem para repositório público.
```

## Quanto custa

O guia e o kit são gratuitos, e o programa não cobra por uso. Você precisa ter um computador com Claude Code ou Codex, espaço em disco e, para continuar o trabalho, uma segunda IA, que gasta a cota do plano dela. Preço do plano: confira no site oficial.

- **🧠 IA:** Se você pedir, sua IA instala o kit e ajuda na ficha. No bloqueio, a segunda IA lê a passagem e continua o trabalho. Isso gasta o limite do plano de cada uma.
- **⚙️ Programa, sem IA:** Raio-x, cópia, conferência, leitura das conversas, passagem e ensaio rodam no seu computador, sem chamar IA e sem usar a internet.

## O que vem no kit

Este kit serve para o seu trabalho continuar se a sua conta de IA for bloqueada. Para isso, você recebe:

**Um programa (`planob.py`) que faz 6 coisas:**

| Peça | Para que serve | Comando |
|---|---|---|
| Raio-x | Mostra o que está no seu computador e quantas conversas do Claude Code podem sumir nos próximos 7 dias | `raio-x` |
| Cópia | Guarda conversas, skills e instruções no seu disco | `guardar` |
| Conferência | Verifica se a cópia está inteira | `conferir` |
| Leitor de conversas | Transforma as conversas copiadas em texto que abre sem a conta | `ler` |
| Passagem | Escreve o resumo para outra IA continuar o trabalho | `passar` |
| Ensaio | Simula o bloqueio e mostra o que faltaria | `ensaio` |

**E o que vem junto:**

- **[Ficha do Plano B](FICHA-PLANO-B.md)**: uma folha para preencher com o que você usa, onde está e quem entra no lugar.
- **[Playbook](PLAYBOOK.md)**: o passo a passo para montar tudo do zero.
- **[Exemplo pronto](exemplo/)**: o caso da loja fictícia, com a passagem que uma IA deixou para a outra.
- **[23 testes](testes/)**: conferem se o programa funciona no seu computador.

---

## Instalação técnica

Um arquivo só, `planob.py`, com a biblioteca padrão do Python 3.9+. Não acessa a internet, não chama IA e não apaga nada seu. A segunda IA, sim, recebe a passagem e o que ler na pasta: com dado de cliente, confira o contrato antes. Testado em Linux com Python 3.12 (23/12/2026). macOS usa as mesmas pastas, mas não foi testado; Windows não foi testado.

```bash
git clone https://github.com/inematds/plano-b-da-ia
cd plano-b-da-ia
python3 -m unittest discover -s testes -p 'teste_*.py'
```

| Comando | O que faz | Muda algo? |
|---|---|---|
| `python3 planob.py raio-x` | conta conversas, skills e instruções; avisa de quais projetos são as conversas que o Claude Code vai apagar | não |
| `python3 planob.py guardar <disco>` | cópia com data e conferência; `--dias 30` leva só as conversas recentes; `--simular` só mostra o tamanho | só cria a cópia |
| `python3 planob.py conferir <cópia>` | compara cada arquivo com a impressão digital gravada e acusa o que não foi copiado | não |
| `python3 planob.py ler <cópia> <saída>` | transforma as conversas em texto que abre em qualquer editor | só cria o texto |
| `python3 planob.py passar <projeto>` | escreve `PASSAGEM.md` a partir da última conversa daquela pasta; com `--copia <cópia>`, usa a cópia | cria um arquivo |
| `python3 planob.py ensaio <cópia>` | simula o bloqueio e diz o que voltou e o que falta | não |

**Onde ele procura:** `~/.claude` (ou `CLAUDE_CONFIG_DIR`), `~/.codex` (ou `CODEX_HOME`) e `~/.agents/skills`.

**O que fica de fora de propósito:** arquivos de login e chave (`.credentials.json`, `auth.json`, `.env`, `*.pem`…). Os ajustes (`settings.json`, `config.toml`) também ficam de fora, porque costumam trazer chave de conector: anote à parte o que você mudou neles. Se um item principal (como `~/.claude/skills` ou o `CLAUDE.md`) for um atalho, o programa mostra para onde ela aponta e copia de lá. Dentro delas, atalho para fora só é seguido quando é uma skill inteira; os outros são pulados e listados. **As conversas vão inteiras**: se você digitou uma senha nelas, ela está na cópia. Por isso a pasta só abre para o seu usuário; use disco seu, de preferência criptografado.

**O que ele não alcança:** chats do site e projetos que ficam só na nuvem (peça a exportação na sua conta) e os arquivos dos seus projetos (use git ou o seu backup).

### O prazo de 30 dias

O Claude Code apaga do computador as conversas com mais de 30 dias, por padrão ([documentação](https://code.claude.com/docs/en/claude-directory)). Para guardar por um ano, ponha no `~/.claude/settings.json`:

```json
{ "cleanupPeriodDays": 365 }
```

O mínimo é 1; o valor 0 dá erro.

## O processo, do início ao fim

1. 🧠 **Você** roda o raio-x: `python3 planob.py raio-x`.
2. 🧠 **Você** escolhe o disco e ⚙️ o programa copia: `python3 planob.py guardar /media/meu-disco --dias 90`.
3. ⚙️ Conferência: `python3 planob.py conferir <cópia>`.
4. ⚙️ Ensaio do bloqueio: `python3 planob.py ensaio <cópia>`.
5. ⚙️ Passagem: `python3 planob.py passar ~/projetos/loja`.
6. 🤖 **Outra IA** continua: abra a mesma pasta nela e peça "Leia PASSAGEM.md e continue o trabalho até o fim".

Os comandos 1 a 5 não usam IA. O passo 6 gasta a cota do plano da segunda IA.

## O que foi medido

Em 23/12/2026, num exemplo fictício de loja: o Claude Code fez metade de um programa de caixa e parou; o kit escreveu a passagem; o Codex, de outra empresa, terminou. A conferência escrita antes passou em 6 de 6, com o arquivo de teste intacto. Foi uma rodada, com tarefa pequena; naquela máquina o Codex também leu as instruções gerais do dono. Arquivos em [`exemplo/`](exemplo/).

Leitura: sorteamos 120 conversas do Claude Code e 120 do Codex, de 2 KB a 3 MB, numa máquina de uso diário, e passamos pela função `conversa`. 231 tinham falas legíveis; as outras 9 eram só de subagentes. As conversas são privadas e não estão aqui. Testes automáticos: 23 de 23.

## Se a sua conta já foi bloqueada

Entre nela e recorra: a Anthropic pede que você **não crie outra conta**, porque conta feita para contornar bloqueio também é bloqueada. Na mesma tela dá para exportar os dados, com possíveis restrições conforme o motivo ([página oficial](https://support.claude.com/en/articles/8241253-safeguards-warnings-and-appeals)). Este kit não evita, não desfaz e não contorna bloqueio.

Também não ligue a assinatura do Claude em aplicativo de terceiros: os [termos](https://code.claude.com/docs/en/legal-and-compliance) reservam esse login ao Claude Code e aos aplicativos da Anthropic. Em outros programas, use chave de API.

## Combina com

- [agente-claude-codex](https://github.com/inematds/agente-claude-codex): deixar instruções e skills prontas para as duas IAs.
- [opencode-distri](https://github.com/inematds/opencode-distri): instalar um programa de agente aberto.
- [seu-time-no-openbot](https://github.com/inematds/seu-time-no-openbot): agentes que moram no seu computador.
- [protegendo-seus-repos](https://github.com/inematds/protegendo-seus-repos): a mesma ideia para o GitHub.

Projeto educacional e gratuito do [INEMA.CLUB](https://inema.club). Licença no arquivo `LICENSE`.
