---
name: ver-escritorio
description: Instala e abre o Habblaud, um escritório em desenho onde cada chat da equipe vira um bonequinho trabalhando. Use quando o autor quiser ver a equipe trabalhando ao vivo ou falar em Habblaud ou escritório. Opcional.
---
O **Habblaud** é um programa gratuito, feito por Márcio Junior: https://github.com/marmottajr/habblaud (instruções em português: https://github.com/marmottajr/habblaud/blob/main/README.pt-BR.md). Ele só mostra o que os chats estão fazendo. A novela não depende dele.

## Instalar (uma vez)

1. Explique: "Existe um programa gratuito que mostra a equipe como bonequinhos em um escritório, trabalhando na hora. É só para ver, e é opcional. Ele é feito por outra pessoa, não pela empresa do Claude. Quer instalar?" Espere o "sim".
2. Se faltar o **Node.js** (22.12 ou mais novo), explique que o escritório precisa dele e, com o "sim": `winget install --id OpenJS.NodeJS.LTS -e --source winget --accept-source-agreements --accept-package-agreements`. Pode ser preciso fechar e abrir o Claude.
3. No PowerShell, instale na pasta de usuário, fora do projeto:

   ```powershell
   git clone https://github.com/marmottajr/habblaud.git "$HOME\habblaud"
   Set-Location "$HOME\habblaud"; npm.cmd install; npm.cmd run build
   ```

Não instale os complementos (`mod:install`): eles servem para responder e aprovar pelo escritório, e aqui tudo é feito no chat com a estrela.

## Abrir

1. Veja se já está ligado em http://localhost:4747. Se não estiver, ligue em segundo plano:

   ```powershell
   Set-Location "$HOME\habblaud"; $env:HABBLAUD_WORLD = '0'; npm.cmd start
   ```

   `HABBLAUD_WORLD = '0'` desliga a cidade online: nada sai do computador por ela.
2. Abra http://localhost:4747 no navegador e explique: cada bonequinho é um chat da equipe; o nome do chat aparece na lista à esquerda; quem levanta a mão está esperando uma resposta.
3. Lembre: é só para olhar. Para falar com a equipe, é sempre no chat com a estrela.

Não abra o acesso para a rede ou o celular. O Habblaud é testado pelo autor dele em Mac; no Windows funciona, mas, se falhar duas vezes, tranquilize e siga sem ele.
