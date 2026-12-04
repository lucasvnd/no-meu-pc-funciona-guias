# screenshoteer (vladocar/screenshoteer)

Repositório oficial: https://github.com/vladocar/screenshoteer

## O que é

Promete tirar uma foto (captura de tela) de uma página web pela linha de comando, usando um navegador embutido (Puppeteer).

## Para quem serve

A ideia seria para quem quer automatizar capturas de páginas. **No nosso teste, não funcionou.**

## O que testamos

- **Sistema:** Linux Debian ARM64 dentro de um container (caixa isolada). Windows e Mac: não testados.
- **Data:** 2026 (Teste #22 do canal).
- **Veredito:** NÃO funciona (no nosso teste).
- **Detalhe:** O pacote instala (screenshoteer 1.1.1, com Puppeteer 4.0.1 embutido), mas não gerou nenhuma imagem. Foi testado com Chromium 156 do `apt`.
- **Causa:** o projeto chama o navegador sem nenhuma opção (`puppeteer.launch()`) e não oferece `--no-sandbox`. Num container, rodando como administrador (root) e sem user namespaces, o navegador recusa abrir. Isso é limite do projeto neste ambiente. **Não testamos fora do container**, então não sabemos se funciona num computador comum.
- **Tempo de instalação:** cerca de 66 s no total (Chromium pelo `apt` 16,8 s e `npm` global cerca de 3 s).
- **Nota:** Em resumo: instala, mas não tira foto no nosso ambiente. Se você conseguir rodar, conte numa issue.

## Instalação

### Linux ✅ testado por nós

Testado em Debian (container ARM64, imagem `node:22-bookworm`). A instalação funciona, a captura não.

```bash
apt-get install -y chromium fonts-liberation
PUPPETEER_SKIP_DOWNLOAD=1 npm install -g screenshoteer
screenshoteer --url https://example.com --file /tmp/foto.png
```

O último comando **não funcionou** (veja os erros abaixo).

### Windows ⚠️ Não testado por nós (instrução da documentação oficial: https://github.com/vladocar/screenshoteer)

1. Instale o Node.js: https://nodejs.org/
2. No PowerShell:

```
npm install -g screenshoteer
screenshoteer --url https://example.com --file foto.png
```

Não sabemos se funciona fora do nosso container.

### Mac ⚠️ Não testado por nós (instrução da documentação oficial: https://github.com/vladocar/screenshoteer)

1. Instale o Node.js: https://nodejs.org/
2. No Terminal:

```
npm install -g screenshoteer
screenshoteer --url https://example.com --file foto.png
```

Não sabemos se funciona fora do nosso container.

## Erros comuns

### Vistos por nós (Linux, nos testes)

- **`spawn /usr/bin/chromium-browser ENOENT`.** Com a variável `PUPPETEER_EXECUTABLE_PATH` apontando para esse caminho, o programa não achou o navegador (no Debian o executável se chama `chromium`).
- **`Running as root without --no-sandbox is not supported`.** Depois de criarmos um atalho `chromium-browser` nosso, o navegador recusou rodar como root.
- **`No usable sandbox`.** Como usuário comum, o navegador também não abriu.
- **Aviso na instalação:** `puppeteer@4.0.1: < 24.15.0 is no longer supported` (versão antiga).
- **Nossa primeira instalação falhou** por disco cheio na máquina de testes: erro do ambiente, repetimos e instalou.

### Outros possíveis, não vistos por nós ⚠️

- Se funciona em Windows, Mac ou num Linux fora de container (rodando como usuário comum): não testamos.

## Como saber que deu certo

1. Neste teste isto **não** foi alcançado: nenhum arquivo de imagem foi criado.
