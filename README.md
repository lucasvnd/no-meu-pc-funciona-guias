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
- **Windows e Mac**: o canal **ainda não testou** na maioria dos guias. Nesses casos, os passos são da documentação oficial e vêm marcados com ⚠️. As exceções até agora são o guia do Remotion, que também rodou em máquinas virtuais do GitHub (Windows e macOS), e o do revelar.py, testado no Windows 11. Cada guia explica o que foi testado.

## Guias disponíveis

| Programa | Para que serve (em uma frase) | Episódio | Guia |
| --- | --- | --- | --- |
| anydoc (Firecrawl) | Transforma Word, Excel, PowerPoint, PDF e outros em texto simples (Markdown) | EP1 | [guias/firecrawl-anydoc.md](guias/firecrawl-anydoc.md) |
| Puck | Editor visual para montar páginas arrastando blocos, para quem usa React | EP2 | [guias/puckeditor-puck.md](guias/puckeditor-puck.md) |
| Remotion | Cria vídeos escrevendo código | EP3 | [guias/remotion-dev-remotion.md](guias/remotion-dev-remotion.md) |
| catj | Mostra um arquivo JSON como uma lista de linhas, cada uma com o caminho até o valor (por exemplo `.itens[0].produto = "pão"`). | Teste #1 | [guias/soheilpro-catj.md](guias/soheilpro-catj.md) |
| bat | Mostra o conteúdo de um arquivo no terminal como o `cat`, mas com cores, número de linha e o nome do arquivo no topo. | Teste #2 | [guias/sharkdp-bat.md](guias/sharkdp-bat.md) |
| pandoc | Converte documentos entre formatos, por exemplo de Markdown para HTML ou para Word (.docx). | Teste #3 | [guias/jgm-pandoc.md](guias/jgm-pandoc.md) |
| fkill-cli | Encerra processos (programas rodando) pelo nome ou pelo número (PID), pela linha de comando. | Teste #4 | [guias/sindresorhus-fkill-cli.md](guias/sindresorhus-fkill-cli.md) |
| ripgrep (rg) | Procura um texto dentro de todos os arquivos de uma pasta, muito rápido. | Teste #5 | [guias/burntsushi-ripgrep.md](guias/burntsushi-ripgrep.md) |
| ChartDB | Programa que roda no navegador para desenhar e visualizar o esquema de um banco de dados (tabelas e campos) como diagrama. | Teste #6 | [guias/chartdb-chartdb.md](guias/chartdb-chartdb.md) |
| HTTPie | Cliente de linha de comando para fazer pedidos HTTP (acessar APIs e sites) com comandos fáceis de ler e resposta colorida. | Teste #7 | [guias/httpie-cli.md](guias/httpie-cli.md) |
| jq | Filtra e transforma dados JSON pela linha de comando: escolhe campos, filtra por condição, faz contas. | Teste #8 | [guias/jqlang-jq.md](guias/jqlang-jq.md) |
| unfluff | Extrai o texto principal de uma página web em HTML, tirando menus, propagandas e o resto. | Teste #9 | [guias/ageitgey-node-unfluff.md](guias/ageitgey-node-unfluff.md) |
| screenshoteer | Promete tirar uma foto (captura de tela) de uma página web pela linha de comando, usando um navegador embutido (Puppeteer). | Teste rápido | [guias/vladocar-screenshoteer.md](guias/vladocar-screenshoteer.md) |
| JSON Crack | Editor no navegador que transforma um JSON em um grafo (caixinhas ligadas) para enxergar a estrutura. | Teste #10 | [guias/aykutsarac-jsoncrack-com.md](guias/aykutsarac-jsoncrack-com.md) |
| OSV-Scanner | Procura em um projeto as bibliotecas que têm falhas de segurança conhecidas, consultando a base pública osv.dev. | Teste #11 | [guias/google-osv-scanner.md](guias/google-osv-scanner.md) |
| zizmor | Analisa arquivos de workflow do GitHub Actions (os `.yml` em `.github/workflows`) e aponta brechas de segurança. | Teste #12 | [guias/zizmorcore-zizmor.md](guias/zizmorcore-zizmor.md) |
| glow | Mostra arquivos Markdown no terminal já formatados: títulos, listas, citações e tabelas. | Teste #13 | [guias/charmbracelet-glow.md](guias/charmbracelet-glow.md) |
| Terminalizer | Grava o que você faz no terminal e promete gerar um GIF animado (ou vídeo) dessa gravação. | Teste #14 | [guias/faressoft-terminalizer.md](guias/faressoft-terminalizer.md) |
| revelar.py (do canal) | Mostra texto escondido em um arquivo com caracteres invisíveis (bloco Unicode Tags). | Teste rápido | [guias/revelar-texto-escondido.md](guias/revelar-texto-escondido.md) |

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
