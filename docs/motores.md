# Motores de IA

Consulta feita no Runway em 22/12/2026. Preços mudam: confirme antes de cada episódio. Nenhum motor foi testado neste projeto ainda.

| Uso | Motor | Id no Runway | Créditos | Observação |
|---|---|---|---|---|
| Vídeo, escolha inicial | Seedance 2.6 Flash | `seedance-2.6-flash` | 13/s em 720p, 26/s em 1080p | 4 a 30 s, até 10 imagens e 5 áudios de referência |
| Vídeo, alternativa | Kling 4.0 | `kling-4` | 15,7/s em 720p, 23,5/s em 1080p | 3 a 30 s, até 10 imagens, sem áudio de referência pelo Runway |
| Vídeo, rascunho | MiniMax H3 Highspeed | `minimax-h3-highspeed` | 6/s em 768p | 4 a 15 s, até 9 imagens (5 grátis) e 3 áudios |
| Imagem | Nano Banana 3 | `nano-banana-3` | 4 em 1K, 6 em 2K | até 14 imagens de referência |

- Vídeo e voz exigem plano pago do Runway. Planos e preços: `docs/custos.md`.
- No Seedance e no MiniMax, o áudio de referência **não** funciona junto com quadro inicial ou final. Para manter a voz, use imagens de referência em vez de quadro inicial.
- Áudios de referência no Seedance: até 30 s somados. No MiniMax: até 15 s somados.
- O sotaque brasileiro não está confirmado em nenhum deles. Verificar no teste.

## Voz por personagem

Os motores aceitam áudio? Consulta de 22/12/2026:

| Motor | Aceita áudio | Limite por clipe |
|---|---|---|
| Seedance 2.6 Flash | sim | 5 áudios, 30 s somados |
| MiniMax H3 Highspeed | sim | 3 áudios, 15 s somados |
| Kling 4.0 pelo Runway | não | o site da própria Kling permite ligar uma voz a um personagem |

Nenhum guarda a voz de um clipe para o outro. Quem guarda é o projeto, pelo `voiceId`.

**Como fazer (ainda não testado):**
1. Cada personagem fixo tem uma voz da biblioteca, escolhida com `search_voices` (`language: pt`, `accent: brazilian`) e anotada na ficha.
2. Para cada fala do clipe, gerar o áudio com `generate_speech`, modelo `eleven_v4`, o `voiceId` da ficha e `languageCode: pt`. Salvar em `falas/`. Custa 5 créditos por 1.000 letras, mínimo de 1 por áudio.
3. Conferir as falas antes de gerar o vídeo: corrigir áudio é muito mais barato que refazer cena.
4. Gerar o clipe com as imagens e os áudios de referência, dizendo no pedido quem é quem. Exemplo: "Célia, a mulher da imagem 1, fala exatamente o áudio 1. Depois João, o homem da imagem 2, responde com o áudio 2. Um fala de cada vez."
5. Conferir se cada voz saiu na boca certa. Se trocar, separar em um clipe por personagem.

Clipe com mais de 5 falas ou mais de 30 s de áudio deve ser dividido. Personagem de participação pode usar a voz criada pelo próprio motor.

## Conta rápida
`segundos x créditos por segundo x 2,5` (margem suposta para repetições; ajustar com os números reais de `05-producao.md`).
Exemplo: 60 s no Seedance 2.6 Flash em 720p = 780 créditos sem repetição, cerca de 1.950 com margem.

## Teste para escolher o motor
Mesma cena de 10 s, dois personagens, uma fala de cada, nos três motores. Cerca de 350 créditos.

| Motor | Rosto igual à ficha | Boca e fala | Sotaque | Movimento | Nota |
|---|---|---|---|---|---|
