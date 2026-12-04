# ChartDB (chartdb/chartdb)

Repositório oficial: https://github.com/chartdb/chartdb

## O que é

Programa que roda no navegador para desenhar e visualizar o esquema de um banco de dados (tabelas e campos) como diagrama.

## Para quem serve

Para quem quer desenhar a estrutura de um banco de dados ou entender uma que já existe.

## O que testamos

- **Sistema:** Linux Debian ARM64 dentro de um container (caixa isolada). Windows e Mac: não testados.
- **Data:** 2026 (Teste #18 do canal).
- **Veredito:** Funciona, com um ajuste de memória.
- **Detalhe:** Rodamos a partir do código-fonte (versão 1.21.0, commit `ee95448d`). O app abriu no navegador e criamos a tabela `alunos` com os campos `matrícula` e `série`, com acentos corretos. O nome de tabela vazio não foi aceito (ficou o anterior, "alunos").
- **Tempo de instalação:** cerca de 3 min 45 s no caminho que deu certo (`npm install` ~1 min, 760 pacotes, mais build de 2 min 40 s).
- **Ajuste:** o `npm run build` do README estoura a memória do Node nesse container. Resolvemos com `NODE_OPTIONS=--max-old-space-size=4096`.
- **Nota:** A tela foi vista num navegador Edge ligado ao container por um túnel SSH.

## Instalação

### Linux ✅ testado por nós

Testado em Debian (container ARM64, imagem `node:22-bookworm`).

```bash
git clone --depth 1 https://github.com/chartdb/chartdb repo
cd repo
npm install
NODE_OPTIONS=--max-old-space-size=4096 npm run build
npx vite preview --host 0.0.0.0 --port 8080
curl -sI http://localhost:8080 | head -1
```

O `curl` respondeu `HTTP/1.1 200 OK`, e a página tem o título "ChartDB - Create & Visualize Database Schema Diagrams". Na tela do navegador: PostgreSQL > Empty database > Add Table, e renomeamos para `alunos`.

### Windows ⚠️ Não testado por nós (instrução da documentação oficial: https://github.com/chartdb/chartdb)

1. Instale o Node.js e o Git.
2. No PowerShell, os mesmos comandos de clonar e rodar. Na variável de memória, o PowerShell usa outra sintaxe (`$env:NODE_OPTIONS="--max-old-space-size=4096"`, depois `npm run build`). Nós só testamos a sintaxe do Linux.

### Mac ⚠️ Não testado por nós (instrução da documentação oficial: https://github.com/chartdb/chartdb)

1. Instale o Node.js e o Git.
2. No Terminal, os mesmos comandos do Linux (a sintaxe `NODE_OPTIONS=... npm run build` é a mesma).

## Erros comuns

### Vistos por nós (Linux, nos testes)

- **`JavaScript heap out of memory` no `npm run build`** (memória padrão do Node, cerca de 2 GB). Solução: `NODE_OPTIONS=--max-old-space-size=4096`.
- **`ENOSPC` (sem espaço)** numa tentativa: era o disco da nossa máquina de testes cheio, problema do ambiente.
- **Aviso `%VITE_DISABLE_ANALYTICS% is not defined`** no build. O README fala dessa variável para desligar a análise de uso no Docker. Não testamos o efeito dela.

### Outros possíveis, não vistos por nós ⚠️

- Qualquer problema específico de Windows ou Mac.

## Como saber que deu certo

1. `curl -sI http://localhost:8080` mostra `200 OK` e a página abre no navegador.
