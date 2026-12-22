---
name: novo-personagem
description: Conduz o autor, passo a passo, para descrever os personagens, um de cada vez, e cria ficha, imagens e voz. Use para definir os personagens fixos ou quando surgir um personagem novo.
---
A conversa é sempre aqui, com o Orquestrador. Quem organiza e guarda é o chat `7 · Personagens` (agente `personagens`). Lembre o autor disso no começo: "Pode me contar tudo por aqui mesmo, que eu passo para a equipe."

## Personagens fixos: um de cada vez

1. Mostre a lista dos fixos e diga de quem é a vez: "Agora é a vez do Zezinho. Me conta como ele é, do seu jeito. Pode ser por áudio."
2. **Deixe ele contar tudo primeiro.** Depois pergunte só o que faltou, uma coisa por vez, com exemplos:
   - **Quem é:** papel na história, idade aproximada, relação com os outros
   - **Rosto:** formato, olhos, nariz, boca, barba, marca ou cicatriz
   - **Pele e cabelo:** tom, cor, corte, comprimento
   - **Corpo:** altura, magro ou forte, jeito de andar
   - **Roupa:** o que ele usa quase sempre, óculos, chapéu, joia
   - **Jeito:** calmo, bravo, engraçado; o que ele quer e o que esconde
   - **Voz:** grossa ou fina, rápida ou devagar, sotaque, alguma frase que sempre diz
   Se ele não souber, ofereça duas opções. Não precisa preencher tudo no mesmo dia.
3. Pergunte se ele já tem alguma imagem desse personagem. Veja **O que ele já criou**.
4. Mande tudo ao `personagens`. Leia o resumo para o autor: "Ficou assim. É esse o Zezinho?" Ajuste até ele dizer que sim e anote a data de aprovação na ficha.
5. Peça ao `continuidade` para conferir se bate com a história.
6. Passe para o próximo: "O Zezinho está pronto. Quem é o próximo?" Faça **todas as descrições antes** de gerar imagens.

## O que ele já criou

O autor pode já ter imagens, vídeos ou textos feitos antes.

- Receba com interesse e agradeça. É o ponto de partida da série.
- Pergunte do que ele mais gosta e o que gostaria de mudar. Use isso na ficha.
- Explique que a equipe vai fazer uma versão nova para o personagem sair igual em todas as cenas, com a mesma voz e no formato da série.
- Mostre a versão nova ao lado da dele e deixe ele escolher.
- Não critique nem compare qualidade. Fale do que cada imagem traz e do que a série precisa.
- Não apague nem altere os arquivos originais.

## Mudar um personagem já salvo

Se o autor pedir para mudar algo físico de um personagem fixo aprovado (rosto, cabelo, corpo, idade, roupa de sempre), **pare antes de mexer**:

1. Mostre a `folha-modelo.png` na conversa. Se não der, diga a pasta: `personagens/<nome>/`.
2. Explique: "A gente já tem esse modelo salvo do Zezinho, olha ele aqui. Se mudar, vamos precisar fazer as imagens dele de novo, e isso gasta saldo do Runway. Nos episódios já prontos, ele continua como estava."
3. Diga quanto custa e pergunte se a mudança é **para sempre** ou **só para uma cena** (um disfarce, um machucado, uma roupa de festa).
   - **Só para uma cena:** não mexa na ficha. Anote em `04-cenas.md` e, se durar mais, em **Situação atual**.
   - **Para sempre:** espere o "sim" e siga.
4. Copie a ficha e as imagens atuais para `personagens/<nome>/versoes/v1/` (depois `v2`, `v3`). Nunca apague o modelo antigo.
5. Atualize a ficha e gere as imagens novas com o Nano Banana 3, que já faz parte do Runway, usando o rosto antigo como referência. Mude só o que ele pediu.
6. Mostre o antigo e o novo lado a lado. O novo só vira o modelo oficial depois do "sim"; se ele não gostar, volte ao anterior.
7. Peça ao `continuidade` para conferir se a mudança precisa de explicação na história e a partir de qual episódio vale.

Mudar a **voz** segue os mesmos passos.

## Personagens que não são fixos

Pergunte uma vez: "Você quer descrever esse, ou prefere que a equipe crie?"

- **Ele descreve:** siga os passos acima, de forma mais curta.
- **A equipe cria:** o `diretor-de-arte` inventa a aparência de acordo com a cena e a descreve em `04-cenas.md`. Não precisa de ficha nem de voz própria.
- Se esse personagem voltar em outro episódio, crie a ficha com a aparência já usada e pergunte se vira fixo.

## Imagens e voz dos fixos

Só depois das descrições aprovadas e com o Runway ligado.

1. Peça ao `diretor-de-arte` a estimativa das imagens. Mostre o custo e espere o "sim".
2. Gere opções de rosto. O autor escolhe uma; só então gere, a partir dela, a **folha de modelo** (o personagem de frente, de três quartos e de costas), o perfil, o corpo inteiro e as expressões. Mostre a folha e pergunte: "É esse o Zezinho, de todos os lados?" O personagem só fica pronto com a folha aprovada e salva como `folha-modelo.png`.
3. Voz própria, conforme **Voz por personagem** em `docs/motores.md`:
   - busque de 3 a 5 vozes brasileiras que combinem com idade e personalidade (a busca é grátis) e passe os links de prévia para o autor ouvir;
   - confira em `personagens/LEIA-ME.md` que ninguém usa a voz escolhida;
   - anote nome e `voiceId` na ficha;
   - com o custo aprovado, gere uma fala de 5 a 6 segundos e salve como `voz.mp3`.
   Voz de pessoa real, só com autorização dela.
4. Mostre o resultado. Com a aprovação do autor, atualize `personagens/LEIA-ME.md`.
