# No Meu PC Funciona: guias de instalação

Este repositório é o ponto de encontro de quem veio do canal **No Meu PC Funciona**.
O canal pega programas gratuitos de código aberto, instala de verdade numa máquina isolada, testa e conta o que aconteceu. Aqui ficam os guias escritos: o que cada programa é, para quem serve, como instalar passo a passo e quais erros a gente realmente viu.

Se você chegou aqui pelo link da bio ou por um comentário "REPO", é só escolher o guia na lista abaixo.

## A regra deste repositório: testado x não testado

Só afirmamos o que foi testado de verdade. Cada passo dos guias vem com uma de duas marcas:

- ✅ **Testado por nós**: rodamos esse comando e vimos o resultado. O guia diz em qual sistema, quando e o que apareceu.
- ⚠️ **Não testado por nós**: a instrução foi copiada da documentação oficial do programa, com o link da fonte. Pode funcionar, pode não funcionar no seu computador. Não prometemos nada sobre ela.

Também não usamos palavras como "seguro" ou "não rouba dados". Testar um programa algumas vezes não prova isso. O que o guia traz é o que vimos acontecer, e só isso.

### Aviso importante sobre Windows e Mac

Hoje o canal testa os programas num **Linux Debian ARM64 dentro de um container** (uma "caixa" isolada dentro do computador). Isso quer dizer que:

- **Linux**: é onde está a maior parte dos testes. Mesmo assim, é um Debian específico, e o seu Linux pode ser diferente.
- **Windows e Mac**: o canal **ainda não testou** na maioria dos guias. Nesses casos, os passos são da documentação oficial e vêm marcados com ⚠️. A única exceção até agora é o guia do Remotion, que também rodou em máquinas virtuais do GitHub (Windows e macOS). Isso está explicado no próprio guia, e não é o mesmo que testar no computador de uma pessoa comum.

## Guias disponíveis

| Programa | Para que serve (em uma frase) | Episódio | Guia |
| --- | --- | --- | --- |
| anydoc (Firecrawl) | Transforma Word, Excel, PowerPoint, PDF e outros em texto simples (Markdown) | EP1 | [guias/firecrawl-anydoc.md](guias/firecrawl-anydoc.md) |
| Puck | Editor visual para montar páginas arrastando blocos, para quem usa React | EP2 | [guias/puckeditor-puck.md](guias/puckeditor-puck.md) |
| Remotion | Cria vídeos escrevendo código | EP3 | [guias/remotion-dev-remotion.md](guias/remotion-dev-remotion.md) |

## Em breve (Teste #13 em diante)

Os próximos guias entram a partir do Teste #13. Quando um deles for publicado, aparece na tabela acima.

## Como comentar REPO

Viu um vídeo ou reel do canal e quer o guia do programa? Comente **REPO** no vídeo. A resposta traz o link deste repositório. Se o programa já tiver guia, ele estará na tabela acima.

## Achou um erro ou algo diferente do que está escrito?

Abra uma issue: https://github.com/lucasvnd/no-meu-pc-funciona-guias/issues

Ajuda muito se você contar:

1. Qual guia e qual passo.
2. Seu sistema (Windows, Mac ou Linux) e a versão, se souber.
3. O comando que você rodou e a mensagem que apareceu, copiada na íntegra.
4. O que você esperava que acontecesse.

Se você testou um passo marcado com ⚠️ e funcionou (ou não funcionou), conte também. É assim que um passo "não testado" pode virar "testado" com evidência.

Não coloque na issue senhas, chaves de acesso, e-mail ou outros dados pessoais.

## Onde achar o canal

- YouTube: https://www.youtube.com/@nomeupcfunc_br
- Perfil nas redes: **@nomeupcfunc_br**

Episódios com link direto estão dentro de cada guia.
