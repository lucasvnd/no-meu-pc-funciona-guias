# unfluff (ageitgey/node-unfluff)

Repositório oficial: https://github.com/ageitgey/node-unfluff

## O que é

Extrai o texto principal de uma página web em HTML, tirando menus, propagandas e o resto. Funciona pela linha de comando e devolve JSON (título, texto etc.).

## Para quem serve

Para quem precisa pegar só o texto de uma notícia ou artigo salvo em HTML.

## O que testamos

- **Sistema:** Linux Debian ARM64 dentro de um container (caixa isolada). Windows e Mac: não testados.
- **Data:** 2026 (Teste #21 do canal).
- **Veredito:** Funciona, com um ajuste de idioma.
- **Detalhe:** Sem dizer o idioma, o campo `text` veio vazio na página de teste e, num artigo de 3 parágrafos, trouxe só 1. Com `--lang=pt`, extraiu o texto certo, com acento. O README avisa que o algoritmo depende do idioma.
- **Tempo de instalação:** 4,7 s (`npm install -g unfluff`); 5,9 s contando o clone.

## Instalação

### Linux ✅ testado por nós

Testado em Debian (container ARM64, imagem `node:22-bookworm`).

```bash
npm install -g unfluff
unfluff --lang=pt p.html
```

A saída trouxe `"title":"Notícia"` e `"text":"A padaria do bairro agora abre mais cedo ..."`.

### Windows ⚠️ Não testado por nós (instrução da documentação oficial: https://github.com/ageitgey/node-unfluff)

1. Instale o Node.js: https://nodejs.org/
2. No PowerShell:

```
npm install -g unfluff
unfluff --lang=pt p.html
```

### Mac ⚠️ Não testado por nós (instrução da documentação oficial: https://github.com/ageitgey/node-unfluff)

1. Instale o Node.js: https://nodejs.org/
2. No Terminal:

```
npm install -g unfluff
unfluff --lang=pt p.html
```

## Erros comuns

### Vistos por nós (Linux, nos testes)

- **Texto vazio ou incompleto sem `--lang`.** Passe sempre o idioma da página (`--lang=pt`).
- **Arquivo inexistente:** erro `ENOENT` com pilha do Node, saída 1.
- **Arquivo vazio:** JSON com campos vazios, saída 0.
- **Aviso de pacote antigo** (`lodash.pick` deprecated) durante a instalação. É só aviso.

### Outros possíveis, não vistos por nós ⚠️

- Qualquer problema específico de Windows ou Mac.

## Como saber que deu certo

1. A saída é um JSON com `title` e `text` preenchidos.
