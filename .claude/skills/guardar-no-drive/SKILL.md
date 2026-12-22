---
name: guardar-no-drive
description: Configura e atualiza a cópia da série no Google Drive do autor, na pasta que ele escolher. Use na preparação, no fim de cada episódio ou quando ele falar em salvar, guardar ou fazer cópia no Drive.
---
O programa **Google Drive para computador** cria uma pasta do Drive no computador. O projeto continua no lugar dele, e a cópia vai para lá. Funciona também com os vídeos, que são arquivos grandes.

## Configurar (uma vez)

1. Explique: "Posso guardar uma cópia da sua novela no seu Google Drive. Se o computador der problema, você não perde nada. Quer?"
2. Veja se o programa já existe. Se faltar, com o "sim": `winget install --id Google.GoogleDrive -e --source winget --accept-source-agreements --accept-package-agreements`.
3. Peça para ele abrir o Google Drive e entrar na conta. A senha é digitada só na janela do Google.
4. Pergunte em qual pasta guardar. Sugira uma pasta nova chamada **Projeto Grimaldo**. O caminho costuma ser `G:\Meu Drive\`; confira qual é neste computador.
5. Anote o caminho completo em `docs/autor.md`, em **Pasta da cópia no Drive**.
6. Faça a primeira cópia e confira com ele, em drive.google.com, se a pasta apareceu.

## Copiar

`powershell -NoProfile -ExecutionPolicy Bypass -File scripts/copiar-drive.ps1 -Destino "<pasta anotada>"`

- Faça quando a história ou um personagem for aprovado e no fim de cada episódio. O "sim" da configuração vale para essas cópias, nessa mesma pasta.
- A cópia só acrescenta e atualiza. Nunca apague nada no Drive.
- Se der erro, veja se o Google Drive está aberto. Nunca diga que guardou sem ver o `OK`.
- `OK` quer dizer que a cópia chegou à pasta; o envio para a internet continua sozinho e pode demorar com vídeos.
- O Drive grátis tem 15 GB, divididos com o Gmail e as fotos. Se faltar espaço, avise e mostre as opções, sem apagar nada.
- Não mude o compartilhamento: a pasta é só dele.

## Conector do Google Drive no Claude (opcional)

Serve para o Claude procurar e ler arquivos do Drive, como um áudio que o autor guardou lá. Liga-se nas configurações do Claude, em **Conectores**. Não use para guardar vídeos: há relatos de falha com arquivos maiores.
