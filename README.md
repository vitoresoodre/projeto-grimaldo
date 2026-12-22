# Projeto Grimaldo

Você conta a história em áudio. O Claude organiza uma equipe de agentes que escreve o roteiro, cuida dos personagens, gera as cenas com falas e monta o episódio.

## Primeira vez

**Não precisa de conta no GitHub nem vincular nada ao Claude.** O projeto é aberto: é só baixar.

1. Abra o Claude no computador. Se ainda não tiver, instale o [Claude Desktop](https://claude.com/download). A aba **Code** exige plano pago.
2. Na aba **Code**, comece uma conversa nova e cole esta mensagem:

   > Baixe o projeto https://github.com/vitoresoodre/projeto-grimaldo para a pasta projeto-grimaldo, dentro da minha pasta de usuário. Se faltar o Git, instale com winget. Não faça mais nada: só me diga quando terminar e onde ficou a pasta.

3. Quando ele terminar, comece **outra conversa nova** e escolha a pasta `projeto-grimaldo`. Se perguntar se você confia na pasta, aceite. É essa conversa que vale daqui em diante.
4. Escolha o modelo **Sonnet**, para o limite de uso durar mais.
5. Escreva **oi**. O Claude conduz o resto.

O **Runway**, que gera imagens, vozes e vídeos, é pago e só será preciso depois do roteiro. Preços, links e como ligar: [docs/custos.md](docs/custos.md).

### Se o passo 2 não funcionar

Abra o PowerShell e instale o Git. Se o Windows pedir permissão, clique em **Sim**:

```powershell
winget install --id Git.Git -e --source winget
```

Feche e abra o PowerShell e baixe o projeto. Depois siga do passo 3:

```powershell
git clone https://github.com/vitoresoodre/projeto-grimaldo.git "$HOME\projeto-grimaldo"
```

Os outros programas (Python, FFmpeg e o transcritor) o próprio Claude verifica e instala com você, um por vez, na primeira conversa.

## Uso

Para começar, escreva **oi**. O Claude se apresenta, pergunta como você quer ser chamado e cria os chats da equipe na barra ao lado. **Tudo o que você quiser mandar, mande no chat com a estrela, o Orquestrador.** Os outros são engrenagens: trabalham sozinhos quando ele manda. O que cada um faz está em [docs/equipe.md](docs/equipe.md).

O caminho completo, em ordem, está em [docs/passo-a-passo.md](docs/passo-a-passo.md).

- **Verificar os programas do computador:** `/preparar-computador`
- **Ver ou recriar os chats da equipe:** `/montar-equipe`
- **Ver a equipe trabalhando em um escritório desenhado (opcional):** `/ver-escritorio`, com o [Habblaud](https://github.com/marmottajr/habblaud)
- **Definir a história, o nome e os personagens fixos:** `/comecar-serie`
- **Criar personagem:** `/novo-personagem`
- **Ver a montagem acontecendo no CapCut (opcional):** `/montar-no-capcut`
- **Ver o mapa da série, com os episódios e os personagens:** `/mapa`
- **Guardar uma cópia no Google Drive:** `/guardar-no-drive`
- **Criar ou mudar a abertura e o encerramento:** `/abertura-encerramento`
- **Começar episódio:** `/novo-episodio` e informe onde está o áudio
- **Continuar outro dia:** "continue o episódio de onde parou"

O Claude para e pede sua aprovação em três momentos: roteiro, custo e vídeo final. Nada é cobrado sem o seu "sim".

## Novidades e cópia de segurança

Para receber melhorias, peça ao Claude: "baixe as novidades do projeto".

A sua história, os personagens e os vídeos **ficam só no seu computador**. O projeto na internet é aberto, então nada seu é enviado para lá. Para ter uma cópia no seu Google Drive, use `/guardar-no-drive`.
