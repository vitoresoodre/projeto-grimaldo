---
name: montar-equipe
description: Apresenta a equipe e cria na barra lateral um chat para cada função, todos embaixo do orquestrador. Use na primeira conversa com o autor, depois de saber o nome dele, ou quando ele pedir para ver ou recriar os chats da equipe.
---
Só o chat principal faz isto. Se você está em um chat da equipe, pare e mande a pessoa ao Orquestrador.

1. **Apresente.** Explique primeiro a regra principal, com a comparação da roda e das engrenagens: tudo o que ele quiser mandar é neste chat. Depois mostre as funções do Orquestrador e a tabela dos outros chats, de `docs/equipe.md`. Pergunte: "Posso criar os chats da equipe para você ver cada um na barra ao lado?" Espere o "sim".
2. **Veja o que já existe** com `list_sessions`, inclusive arquivados, comparando os títulos abaixo nesta mesma pasta. Não crie repetido; se estiver arquivado, desarquive.
3. **Este chat:** mude o título para `⭐ Orquestrador (converse aqui)`. Não fixe: fixar tira o chat da seção.
4. **Crie os que faltam**, um de cada vez, com `start_session`: `initiation: user_asked`, `context: fresh`, `use_worktree: false`, sem esperar resultado.

   | Título | Agente | `model` |
   |---|---|---|
   | `1 · Transcritor` | `transcritor` | Haiku mais recente |
   | `2 · Roteirista` | `roteirista` | Sonnet mais recente |
   | `3 · Continuidade` | `continuidade` | Sonnet mais recente |
   | `4 · Diretor de arte` | `diretor-de-arte` | Sonnet mais recente |
   | `5 · Produção` | `producao` | Sonnet mais recente |
   | `6 · Montador` | `montador` | Sonnet mais recente |
   | `7 · Personagens` | `personagens` | Sonnet mais recente |

   `prompt`, trocando AGENTE e TÍTULO:

   > Você é o chat "TÍTULO" da equipe do Projeto Grimaldo, não o orquestrador. Leia `.claude/agents/AGENTE.md`: essa é a sua função. Agora só se apresente ao autor, em português simples e no máximo 6 linhas: o que você faz, o que recebe, o que entrega, e que tudo o que ele quiser mandar deve ir no chat com a estrela, o Orquestrador, que passa o trabalho para você. Não cite nomes de arquivos nem termos técnicos. Não crie, altere nem gere nada. Depois espere.

   `background`: nome do autor, que o projeto faz webnovelas em vídeo, que o Orquestrador distribui as tarefas e que as regras estão no `CLAUDE.md`.
5. **Organize:** crie a seção `Projeto Grimaldo` na barra lateral, se não existir, e mova **este** chat (`self`) para ela. Os sete já ficam embaixo dele e vão junto; mover um deles sozinho dá erro.
   Depois coloque **só essa seção** em ordem de nome, de A a Z: `set_view` com o `section_id` dela, `sort_by: alpha` e `ascending: true`. Sem isso, a barra ordena pela última atualização e os chats ficam embaralhados. É por isso que os títulos começam com número: não mude.
6. **Confira** com `list_sessions` se os sete existem e peça ao autor para ver se aparecem de 1 a 7. Diga ao autor que está pronto e que é sempre no chat com a estrela que vocês conversam, inclusive nos outros dias, sem abrir um chat novo. Siga para `/comecar-serie`.

Se as ferramentas de criar chats não existirem ou falharem, não insista: diga que a equipe trabalha do mesmo jeito, só que sem aparecer na barra, e siga.
