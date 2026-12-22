---
name: mapa
description: Mostra ao autor o fluxo visual da série, com os episódios em ordem, o que já aconteceu e o que cada personagem viveu. Use quando ele perguntar onde parou, o que já aconteceu ou pedir o mapa.
---
1. Rode `python scripts/mapa.py --curto`. Ele refaz `mapa.html` e resume onde a série parou.
2. Mostre `mapa.html` ao autor no painel do aplicativo ou abra com `Start-Process mapa.html`.
3. Diga em uma ou duas frases onde a história está e qual é o próximo passo.

O mapa só mostra o que está escrito nos arquivos da série. Se algo estiver errado, corrija o arquivo de origem com a aprovação do autor e rode de novo. Nunca edite `mapa.html`.

**Verde** é episódio pronto; **laranja**, em andamento. Episódio em andamento ainda não vale como acontecido na história: só entra na memória depois que o autor aprova o vídeo final.
