---
name: preparar-computador
description: Verifica se o computador tem os programas que o projeto usa e instala os que faltam, um por vez e com o "sim" do autor. Use na primeira conversa, em um computador novo ou quando algo falhar porque falta Python, FFmpeg, Git ou o transcritor.
---
Considere que o computador pode estar zerado, sem nada instalado.

1. Verifique, sem incomodar o autor:

   `powershell -NoProfile -ExecutionPolicy Bypass -File scripts/verificar.ps1`

   Se nada falta, siga sem comentar.
2. Se falta algo, avise com calma, dizendo quantos programas são. Exemplo:

   > Seu computador ainda não tem alguns programas gratuitos que vamos usar. É normal, e é só desta vez. Para continuar, vamos precisar instalar o **Python**, que me ajuda a passar o seu áudio para texto. Posso instalar?

3. Instale **um por vez**, nesta ordem, só depois do "sim" para aquele programa. Diga o nome, para que serve e que a instalação aceita os termos de uso dele.

   | Item | Como explicar | Comando |
   |---|---|---|
   | `git` | baixa e guarda as versões do projeto | `winget install --id Git.Git` |
   | `python` | faz funcionar as ferramentas do projeto | `winget install --id Python.Python.3.13 --scope user` |
   | `ffmpeg` | junta os vídeos e o som | `winget install --id Gyan.FFmpeg` |
   | `visual-c` | peça da Microsoft que o transcritor usa | `winget install --id Microsoft.VCRedist.2015+.x64` |
   | `transcritor` | passa o áudio para texto | `python -m pip install -r requirements.txt` |

   Nos comandos `winget`, acrescente `-e --source winget --accept-source-agreements --accept-package-agreements`. Podem levar vários minutos: rode em segundo plano e avise que está em andamento.
4. Antes de instalar `git` ou `visual-c`, avise: "O Windows pode abrir uma janela perguntando se você permite. Pode clicar em **Sim**." Nunca peça a senha dele no chat; se o Windows pedir, ele digita na janela.
5. Depois de cada um, rode a verificação de novo, diga "pronto, faltam N" e siga para o próximo.
6. Se o item continua em falta logo após instalar, peça para fechar o Claude por completo, abrir de novo e voltar ao mesmo chat. Verifique outra vez.
7. Avise que, na primeira transcrição, o transcritor baixa um arquivo grande, de cerca de 500 MB, uma única vez.
8. Se `git config user.name` ou `user.email` estiver vazio, grave só neste projeto (`git config`, sem `--global`) o nome `autor` e o e-mail `autor@local`, sem perguntar nada. Serve só para guardar versões no computador dele.
9. No fim, ofereça a cópia no Drive, com `/guardar-no-drive`. Se ele não quiser agora, ofereça de novo no fim do primeiro episódio.

## Se der errado
- **Falta `winget`:** peça para abrir a Microsoft Store, procurar "Instalador de Aplicativo" e clicar em Atualizar ou Obter. Se não resolver, use só os sites oficiais: python.org, git-scm.com, ffmpeg.org.
- **Sem internet ou erro repetido:** não tente mais de duas vezes. Explique em palavras simples e sugira chamar o Vitor.
- **Ele preferir não instalar agora:** tudo bem. A conversa sobre a história, os personagens e o roteiro por texto funciona sem isso. Lembre só quando o programa for necessário.
