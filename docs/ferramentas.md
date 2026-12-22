# Skills e agentes que o projeto precisa

Levantamento de 22/12/2026 a partir do perfil do Vitor. O que fica no perfil de uma pessoa **não** vai junto pelo Git: precisa ser copiado para `.claude/` deste projeto ou instalado na conta de quem usa.

Situação: **pronto** (já está no projeto) · **copiar** (trazer do perfil) · **instalar** (na conta do autor) · **opcional**

## Organização (prioridade)

| Nome | Tipo | Para que serve aqui | Situação |
|---|---|---|---|
| Orquestrador (`CLAUDE.md`) | regras | Distribui o trabalho, confere e pede aprovações | pronto |
| `continuidade` | agente | Memória da série e dos personagens | pronto |
| `preparar-computador`, `montar-equipe`, `comecar-serie`, `novo-personagem`, `novo-episodio` | skills | Conduzem o autor passo a passo | pronto |
| `rapido` | agente (Haiku) | Buscar, resumir, renomear, organizar arquivos | pronto |
| `padrao` | agente (Sonnet) | Textos, documentação e ajustes nos scripts | pronto |
| `pesado` | agente (Opus) | Só problema difícil, porque gasta mais | pronto |
| Roteamento de modelos | regras | Usar o modelo mais barato que dê conta | pronto, em versão simples |
| `consolidate-memory` | skill da Anthropic | Limpar memória repetida ou antiga | instalar, opcional |
| `skill-creator` | skill da Anthropic | Criar ou melhorar skills do projeto | instalar, opcional |

## Produção de vídeo

| Nome | Tipo | Para que serve aqui | Situação |
|---|---|---|---|
| `transcritor`, `roteirista`, `diretor-de-arte`, `producao`, `montador`, `personagens` | agentes | Etapas do episódio e elenco | pronto |
| Conector Runway | conector | Imagens, vozes, cenas, música e efeitos | instalar, obrigatório; preços em `docs/custos.md` |
| `image-generation` | plugin (`anthropic-plugin-directory`) | Melhores pedidos de imagem para personagens e cenários | instalar |
| `video-processing` | skill (licença MIT) | Comprimir, cortar e extrair áudio | copiar, opcional: `scripts/montar.py` cobre o básico |

## Não levar

| Nome | Motivo |
|---|---|
| `cortes-live`, `shorts-editor`, `video-clipper`, `reels-scripting`, `viral-instagram-reels` | Feitas para vídeo vertical ou curto; a série é 16:9 |
| Ferramentas de uso pessoal e de outros projetos | Não servem para a série |
| Databricks, `cartographer`, `frontend-design`, `unslop`, `web-quality-skills`, `ui-animation` | Programação e sites |
| `wave-planning`, `grilling`, `llm-council` | Planejam bem, mas gastam mais; `/comecar-serie` já cobre o começo, uma pergunta por vez |
| Modelo local (Nemotron no Ollama) | Depende do PC do Vitor |

## Falta fazer
- [x] Copiar `rapido`, `padrao` e `pesado` para `.claude/agents/`
- [x] Incluir o roteamento de modelos no `CLAUDE.md`
- [ ] Na instalação do autor: Runway e `image-generation`
