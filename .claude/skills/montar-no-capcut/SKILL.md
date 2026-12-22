---
name: montar-no-capcut
description: Monta o episódio no CapCut, na tela do autor, para ele acompanhar a edição ao vivo. Use quando ele quiser ver a montagem acontecendo ou mexer no vídeo pelo CapCut. Opcional.
---
O caminho garantido continua sendo o do `montador`, que cria `final.mp4`. O CapCut é um extra, para o autor ver e mexer. Quem faz é o Orquestrador, neste chat.

1. **Tenha o `final.mp4` pronto antes.** Se algo falhar no CapCut, o episódio já existe.
2. **Explique e espere o "sim":** "Vou abrir o CapCut e montar o episódio na sua frente, usando o mouse do seu computador. Demora mais e gasta mais do seu limite do Claude. Enquanto isso, é melhor não mexer no mouse. Quer que eu faça?"
3. **Verifique o CapCut.** Se faltar, diga para que serve e, com o "sim", instale: `winget install --id ByteDance.CapCut -e --source winget`. Conta, senha e termos de uso são sempre com ele. Não assine o plano Pro nem use recurso marcado como **Pro**.
4. **Prepare a pasta** `capcut/` do episódio com cópias, sem mexer nos originais: clipes de `aprovados/` em ordem (`01.mp4`, `02.mp4`...), `legenda.srt` e `trilha.mp3`, se houver.
5. **Monte na tela** com o controle do computador (ferramentas `computer-use`), pedindo acesso só ao CapCut. Se elas não estiverem disponíveis, guie o autor clique por clique. Conte cada passo em uma frase: "Agora estou colocando a primeira cena."
   - Projeto novo em 16:9, com o nome do episódio
   - Importar os clipes e colocar na ordem
   - Importar a legenda e a trilha, com a música baixa
   - Assistir do começo ao fim com ele
6. **Pergunte se quer mudar algo.** Ele pode pedir por aqui ou mexer ele mesmo.
7. **Exportar:** só com a aprovação dele. Salve como `final-capcut.mp4` na pasta do episódio e confira duração, som e legenda.

Se travar duas vezes no mesmo ponto, pare, tranquilize e siga com o `final.mp4`.

Não crie nem altere os arquivos internos de projeto do CapCut: o formato não é oficial e quebra quando o programa atualiza.
