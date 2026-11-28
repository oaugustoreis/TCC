# Estudo complementar: consumo de tokens do agente nas manutenções M1 a M3

Estudo separado do experimento principal (seções 5.11 e 6.8 do TCC). Não altera H1 a H3. Substitui, como medida de consumo
de tokens, a leitura isolada dos registros originais (Tabela 12), cujas instruções eram assimétricas entre as condições e cujo
modelo não foi registrado.

## Desenho (28 a 29/11/2026)
- Tarefas M1 (expiresIn no login), M2 (currency "BRL" em POST /orders) e M3 (createdAt em GET /orders/:id).
- Condições: independente (`tradicional/`, 22 arquivos listados), intermediária (39) e modular (64).
- 5 repetições por tarefa e condição: 45 execuções, ordem embaralhada (semente 20261129, `runs.json`), tentativa única, em lotes de 9
  subagentes em paralelo. Cada execução em cópia limpa do estado E4 com a `api/` da tarefa.
- Modelo dos subagentes: Claude Sonnet 5.5 (informado pelo autor; não registrado nos arquivos das execuções).
- Prompt: o de `docs/PROTOCOLO_M1-M3_PROMPT_IDENTICO.md`, idêntico nas condições, mais a lista de arquivos da cópia (os
  subagentes não tinham ferramenta de listagem). O enunciado ficou em `prompts/<id>.txt`; cada subagente o lia de um arquivo.
- Validação: `scripts/validacao/validar-manutencao.mjs` (15 jornadas contra a API correta; API mutante). Resultado em `validacao/`.
  As 45 cópias passam as 15 jornadas e detectam o mutante (M1 15, M2 8, M3 7 jornadas). Três cópias falharam uma jornada na
  primeira validação por instabilidade sob carga paralela e passaram ao repetir.

## Medidas
O retorno do subagente informa total de tokens, chamadas de ferramenta e duração; não separa entrada, saída e cache. Arquivos e
linhas alterados vêm do diff contra o estado E4 (`diffs/`). `runs.json` reúne tudo; `testes.json` traz razões e p-valores
(Mann-Whitney exato bicaudal, 5 contra 5); `analisar.py` reproduz.

## Desvios e limites
- Durações não são comparáveis (lotes paralelos).
- Execuções em que o subagente usou ou tentou usar Bash contra a instrução (uso.json, campo `nota`): M3-modular-r4 (grep), M1-modular-r2 (grep),
  M2-intermediaria-r2 (edição por script Python), M3-modular-r3 (grep), M3-intermediaria-r4 (grep), M2-intermediaria-r1 (echo),
  M3-modular-r5 (grep); M3-modular-r2 e M2-modular-r1 tentaram grep e foram negadas. Mantidas.
- Total de tokens inclui contexto fixo do agente; não é comparável em valor absoluto com as métricas da série original.
- Lista de arquivos no prompt reduz a exploração em relação à série original. Um único agente por execução, uma API de domínio.
- `piloto-m2/`: piloto anterior de 6 execuções (M2, tradicional e modular, 3 repetições), sem Sonnet registrado e com outro
  procedimento. Não entra nas medianas.
