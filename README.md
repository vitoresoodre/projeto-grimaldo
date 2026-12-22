# Projeto Grimaldo

Você conta a história em áudio. O Claude organiza uma equipe de agentes que escreve o roteiro, cuida dos personagens, gera as cenas com falas e monta o episódio.

## Primeira vez

1. Instale o [Claude Desktop](https://claude.com/download) e entre na sua conta (a aba **Code** exige plano pago).
2. Abra o PowerShell e instale o Git, que baixa o projeto. Se o Windows perguntar se você permite, clique em **Sim**:

```powershell
winget install --id Git.Git -e --source winget
```

3. Feche e abra o PowerShell e baixe o projeto:

```powershell
git clone https://github.com/vitoresoodre/projeto-grimaldo.git "$HOME\projeto-grimaldo"
```

4. No Claude, abra a aba **Code** e escolha a pasta `projeto-grimaldo`.
5. O **Runway**, que gera imagens, vozes e vídeos, é pago e só será preciso depois do roteiro. Preços, links e como ligar: [docs/custos.md](docs/custos.md).

Os outros programas (Python, FFmpeg e o transcritor) o próprio Claude verifica e instala com você, um por vez, na primeira conversa.

## Uso

Para começar, escreva **oi**. O Claude se apresenta, pergunta como você quer ser chamado e cria os chats da equipe na barra ao lado. **Tudo o que você quiser mandar, mande no chat com a estrela, o Orquestrador.** Os outros são engrenagens: trabalham sozinhos quando ele manda. O que cada um faz está em [docs/equipe.md](docs/equipe.md).

O caminho completo, em ordem, está em [docs/passo-a-passo.md](docs/passo-a-passo.md).

- **Verificar os programas do computador:** `/preparar-computador`
- **Ver ou recriar os chats da equipe:** `/montar-equipe`
- **Definir a história, o nome e os personagens fixos:** `/comecar-serie`
- **Criar personagem:** `/novo-personagem`
- **Ver a montagem acontecendo no CapCut (opcional):** `/montar-no-capcut`
- **Ver o mapa da série, com os episódios e os personagens:** `/mapa`
- **Guardar uma cópia no Google Drive:** `/guardar-no-drive`
- **Começar episódio:** `/novo-episodio` e informe onde está o áudio
- **Continuar outro dia:** "continue o episódio de onde parou"

O Claude para e pede sua aprovação em três momentos: roteiro, custo e vídeo final. Nada é cobrado sem o seu "sim".

## Novidades e cópia de segurança

Para receber melhorias, peça ao Claude: "baixe as novidades do projeto".

A sua história, os personagens e os vídeos **ficam só no seu computador**. O projeto na internet é aberto, então nada seu é enviado para lá. Para ter uma cópia no seu Google Drive, use `/guardar-no-drive`.
