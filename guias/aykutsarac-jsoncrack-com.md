# JSON Crack (AykutSarac/jsoncrack.com)

Repositório oficial: https://github.com/AykutSarac/jsoncrack.com

## O que é

Editor no navegador que transforma um JSON em um grafo (caixinhas ligadas) para enxergar a estrutura.

## Para quem serve

Para quem quer entender visualmente um JSON grande ou complexo.

## O que testamos

- **Sistema:** Linux Debian ARM64 dentro de um container (caixa isolada). Windows e Mac: não testados.
- **Data:** 2026 (Teste #23 do canal).
- **Veredito:** Funciona.
- **Detalhe:** Rodamos o caminho do README (`pnpm dev:www`) a partir do código-fonte (commit `c30e379`) e a tela respondeu no navegador. Colamos um JSON em português (`{"nome":"Colégio São José","série":"1º ano","alunos":["Ana","Beto","Cíntia"]}`) e virou grafo, com os acentos certos.
- **Tempo de instalação:** 55,8 s (`pnpm install`, pnpm 10.20). O servidor ficou pronto em 388 ms, mas a primeira página demora cerca de 18 s para compilar.
- **Exige** Node 24 ou mais novo e pnpm 10 ou mais novo.
- **Nota:** A tela foi vista num navegador Edge ligado ao container por um túnel SSH.

## Instalação

### Linux ✅ testado por nós

Testado em Debian (container ARM64, imagem `node:24-bookworm`).

```bash
git clone --depth 1 https://github.com/AykutSarac/jsoncrack.com repo && cd repo
corepack enable && pnpm install
pnpm dev:www
```

O app abre em http://localhost:3000 e o editor em `/editor`. Para deixar rodando sem prender o terminal usamos `setsid nohup pnpm dev:www &`.

### Windows ⚠️ Não testado por nós (instrução da documentação oficial: https://github.com/AykutSarac/jsoncrack.com)

1. Instale Node 24 ou mais novo (https://nodejs.org/) e o Git.
2. No PowerShell:

```
git clone --depth 1 https://github.com/AykutSarac/jsoncrack.com repo
cd repo
corepack enable
pnpm install
pnpm dev:www
```

### Mac ⚠️ Não testado por nós (instrução da documentação oficial: https://github.com/AykutSarac/jsoncrack.com)

1. Instale Node 24 ou mais novo (https://nodejs.org/) e o Git.
2. No Terminal, os mesmos comandos do Linux.

## Erros comuns

### Vistos por nós (Linux, nos testes)

- **Versão do Node.** O projeto exige Node 24 ou mais novo e pnpm 10 ou mais novo (campo `engines`). Com Node mais antigo não serve.
- **Servidor preso ao terminal.** Na primeira tentativa, o servidor de desenvolvimento ficou preso ao comando e morreu por tempo (código 137). Desacoplado com `setsid nohup`, ficou de pé e respondeu 200 em `/editor`.
- **Dois avisos ao abrir `/editor`:** um popup "Stay in JSON Crack" e um modal. Feche os dois e use o editor normalmente.
- **Disco da máquina de testes a 97%** durante o teste. Problema do ambiente.

### Outros possíveis, não vistos por nós ⚠️

- Qualquer problema específico de Windows ou Mac.

## Como saber que deu certo

1. `http://localhost:3000/editor` abre o editor, e um JSON colado vira um grafo.
