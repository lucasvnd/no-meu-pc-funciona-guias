# anydoc (firecrawl/anydoc)

Repositório oficial: https://github.com/firecrawl/anydoc

## O que é

Um programa que lê documentos de escritório e devolve o conteúdo como texto simples no formato **Markdown** (um jeito de escrever texto com símbolos simples, como `#` para título e `|` para tabela). Lê Word, PowerPoint, Excel, OpenDocument, RTF, EPUB, CSV e PDF. É escrito em Rust e funciona pela linha de comando (o "terminal", a tela preta onde se digita comandos). Licença MIT, o que permite usar de graça, inclusive em trabalho.

## Para quem serve

Para quem precisa tirar o texto de muitos documentos e quer um resultado limpo, por exemplo para guardar em anotações ou entregar para uma IA ler. Serve menos para PDF escaneado (uma foto de página): nesses casos o programa não consegue ler sozinho, como mostramos abaixo.

## O que testamos

- **Sistema:** Linux Debian ARM64 dentro de um container (caixa isolada). Windows e Mac: não testados.
- **Data:** novembro de 2026 (evidências de 14 a 16/11/2026, versão 0.2.4, commit `e56a49b`).
- **Resultado:** funcionou. Convertemos Word, Excel, PowerPoint, PDF e CSV, com acento, lista, tabela e nota do apresentador. Os erros que o README descreve apareceram como descrito. Instalamos pelo `npx`, pelo `npm install -g`, pelo `pip` e compilando do código-fonte.
- **O que não ficou perfeito:** num PDF, linhas separadas viraram um parágrafo só. Uma fórmula de Excel ficou inconclusiva no nosso teste. PDF escaneado depende de um serviço externo da Firecrawl (veja "Erros comuns").
- **Nota do canal:** 8,8 de 10. Veredito: Excelente.
- **Episódio:** https://youtu.be/Mo-uW7EQPbE

## Instalação

Em todos os sistemas você precisa antes do **Node.js versão 20 ou mais nova** (é o programa que roda o comando `npx` e o `npm`). Para saber se já tem, abra o terminal e digite `node -v`.

### Linux ✅ testado por nós

Testado em Debian 12 ARM64, num container, em novembro de 2026. O Debian puro **não** traz Node 20 ou mais novo: nós instalamos o Node 22 a partir do site oficial (nodejs.org) antes de começar.

Jeito rápido, sem instalar nada permanente (o `npx` baixa o programa na primeira vez):

```bash
npx -y @firecrawl/anydoc --help
```

Isso funcionou e levou cerca de 6 segundos.

Jeito permanente (cria o comando `anydoc`):

```bash
npm install -g @firecrawl/anydoc
anydoc --version
```

Na nossa máquina, o segundo comando mostrou `0.2.4`.

Para converter um arquivo:

```bash
anydoc relatorio.docx             # mostra o texto na tela
anydoc relatorio.docx -o saida.md # grava num arquivo
```

Também funcionou instalar a versão para Python com `pip install firecrawl-anydoc` (dentro de um ambiente virtual do Python).

### Windows ⚠️ Não testado por nós (instrução copiada da documentação oficial: https://github.com/firecrawl/anydoc)

1. Instale o Node.js (versão 20 ou mais nova): https://nodejs.org/
2. Abra o Terminal ou o PowerShell e rode:

```
npx @firecrawl/anydoc relatorio.docx
```

Segundo o README oficial, o `npx` baixa o programa pronto para a sua plataforma na primeira execução. Para ter o comando `anydoc` fixo: `npm install -g @firecrawl/anydoc`.

### Mac ⚠️ Não testado por nós (instrução copiada da documentação oficial: https://github.com/firecrawl/anydoc)

1. Instale o Node.js (versão 20 ou mais nova): https://nodejs.org/
2. Abra o Terminal e rode:

```
npx @firecrawl/anydoc relatorio.docx
```

Para ter o comando `anydoc` fixo: `npm install -g @firecrawl/anydoc`.

## Erros comuns

### Vistos por nós (Linux, nos testes)

- **PDF escaneado.** Mensagem: `anydoc: page 1 of 1 needs OCR` e o programa termina com código de saída 3. OCR é o recurso que "lê" texto em imagem. O anydoc sozinho não faz isso. O README oficial diz que a opção `--ocr hosted` manda o documento para o serviço da Firecrawl. Isso significa enviar o arquivo para fora do seu computador, então pense antes de usar com documento pessoal. Nós não usamos essa opção nos testes.
- **Arquivo quebrado ou vazio.** Exemplo de mensagem: `anydoc: malformed document: not a readable zip archive`. O programa para com código 1 e uma mensagem clara.
- **Documento com senha.** Mensagem: `anydoc: document is encrypted`. Código 1.
- **Arquivo montado para enganar o programa (limites de tamanho).** Exemplo: `anydoc: resource limit exceeded (max_xml_depth)`. Recusado em cerca de 40 milissegundos. Isso é o programa se recusando a processar, não um defeito.
- **Node antigo ou ausente.** O Debian que usamos não vinha com Node 20+, e foi preciso instalar o Node antes. Sem ele, o `npx` não existe.

### Outros possíveis, não vistos por nós ⚠️

- Qualquer erro específico do Windows ou do Mac (permissão, antivírus, caminho com espaço ou acento). Não testamos nesses sistemas.
- Erro de download na primeira execução do `npx` por falta de internet ou bloqueio de rede. Não vimos.

## Como saber que deu certo

1. `anydoc --version` mostra um número (nós vimos `0.2.4`).
2. `anydoc seu-arquivo.docx` escreve o texto do documento na tela, com títulos marcados por `#` e tabelas com `|`.
3. Se aparecer `needs OCR`, a instalação está certa: aquele PDF é uma imagem.
