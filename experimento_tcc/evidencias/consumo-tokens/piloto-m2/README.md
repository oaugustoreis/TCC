# Estudo complementar: consumo de tokens do agente em M2

Estudo separado do experimento principal (seções 5.11 e 6.8 do TCC). Pergunta exploratória, formulada depois de observar que o
agente de M2 na condição modular da série original registrou 152 chamadas e 1.210.382 tokens (17 chamadas e 35.998 tokens na
condição independente). Não altera H1 a H3.

## Procedimento (28/11/2026)
- Tarefa M2 (currency: "BRL" em POST /orders), condições independente (`tradicional/`) e modular (`modular/`), 3 repetições por condição.
- Cada execução em cópia limpa do estado E4 (`/tmp/m2/runs/M2-<suite>-r<N>/`, com `api/` da tarefa M2, `shared/` e a suíte), por um
  subagente em sessão nova, sem histórico das demais. Ordem embaralhada com semente 20261128 (`runs.json`), tentativa única.
- Prompt: o de `docs/PROTOCOLO_M1-M3_PROMPT_IDENTICO.md` (idêntico nas duas condições, sem indicar arquivos), com leitura e edição
  restritas à cópia e sem execução de comandos. Desvio: o ambiente não oferecia ferramenta de listagem de diretórios (a primeira
  tentativa de piloto, descartada, não conseguiu listar a pasta); por isso o prompt incluiu a lista completa de arquivos da cópia
  (`lista-tradicional.txt`, 22 arquivos; `lista-modular.txt`, 64 arquivos), igual para as duas condições e sem destacar nenhum.
- Validação: `scripts/validacao/validar-manutencao.mjs --tarefa M2` (15 jornadas contra a API correta; API mutante).

## Medidas
O retorno do subagente informa o total de tokens, as chamadas de ferramenta e a duração; não separa entrada, saída e cache.
Arquivos e linhas alterados vêm do diff contra o estado E4 (`diffs/`). `resultado.json` reúne tudo por execução.

## Limites
Uma tarefa, 3 repetições por célula (sem inferência estatística; o protocolo exige ao menos 5), modelo e versão dos subagentes não
verificados nem registrados, total de tokens não comparável em valor absoluto com `evidencias/metricas/*/RELATORIO_METRICAS.md`,
e lista de arquivos no prompt reduz a exploração em relação à série original.
