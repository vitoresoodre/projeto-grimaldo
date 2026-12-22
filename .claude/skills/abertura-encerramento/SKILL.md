---
name: abertura-encerramento
description: Cria ou muda a abertura e o encerramento fixos da novela, usados em todos os episódios, com o autor como narrador se ele quiser. Use depois do episódio de teste ou quando ele falar em abertura, encerramento, vinheta ou narrador.
---
A abertura e o encerramento são feitos **uma vez só** e entram sozinhos em todo episódio. A ficha fica em `serie/vinhetas/ficha.md`.

## Criar

1. Explique: "Toda novela tem a sua abertura e o seu encerramento. A gente faz uma vez, e eles entram em todos os episódios, sem gastar de novo."
2. Pergunte, uma coisa por vez: o que ele imagina ver, o que o narrador fala e que tipo de música. Se ele não souber, dê duas ideias.
3. **Narrador:** a ideia é que seja ele. Pergunte se quer gravar a própria voz agora; pode ser pelo celular, em lugar silencioso. A gravação dele é usada como está e não gasta saldo. Se ainda não quiser, use uma voz da biblioteca que nenhum personagem use, ou só música.
   Não crie uma cópia da voz dele por IA sem ele pedir e autorizar claramente.
4. O texto precisa servir para qualquer episódio: nome da novela na abertura; no encerramento, algo como convite para o próximo e para se inscrever.
5. Anote na ficha e leia para ele aprovar.
6. **Regra suprema:** mostre o que será gerado e o custo, e espere o "sim". Anote a autorização na ficha.
7. `diretor-de-arte` escreve o pedido no estilo da série; `producao` gera; `montador` junta imagem, voz e música em `serie/vinhetas/abertura.mp4` e `encerramento.mp4`, em 16:9. O nome da novela entra como texto na montagem, não gerado dentro da imagem.
8. Mostre os dois. Com a aprovação, anote a data.

Faça isso **depois** do episódio de teste, para não gastar antes de ver o resultado. A ideia e o texto podem ser combinados antes.

## Mudar

Se já estiverem aprovados, pare antes de mexer:

> A gente já tem uma abertura pronta, olha ela aqui. Se mudar, vamos precisar fazer de novo, e isso gasta saldo do Runway. Os episódios já prontos continuam com a antiga. Quer mudar mesmo assim?

- Mostre a atual e diga o custo. Trocar só a gravação do narrador ou o texto na tela costuma não gastar.
- Com o "sim", copie a ficha e os vídeos para `serie/vinhetas/versoes/v1/` (depois `v2`, `v3`), gere e mostre a antiga e a nova. A nova só vale depois da aprovação.
