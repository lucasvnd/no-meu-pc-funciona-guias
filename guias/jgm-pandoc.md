# pandoc (jgm/pandoc)

Repositório oficial: https://github.com/jgm/pandoc

## O que é

Converte documentos entre formatos, por exemplo de Markdown para HTML ou para Word (.docx).

## Para quem serve

Para quem escreve em texto simples e precisa entregar em outro formato, ou quer converter documentos em lote.

## O que testamos

- **Sistema:** Linux Debian ARM64 dentro de um container (caixa isolada). Windows e Mac: não testados.
- **Data:** 2026 (Teste #15 do canal).
- **Veredito:** Funciona.
- **Detalhe:** Convertemos um texto em Markdown para HTML e para Word. Os acentos (relatório, maçã, pão) saíram corretos no HTML. Versão 2.17.1.1 (a do `apt`, bem mais antiga que a atual).
- **Tempo de instalação:** 21 s (medido com outras instalações rodando juntas).
- **Limite do nosso teste:** o `.docx` foi conferido só pelo tamanho (9947 bytes). Não abrimos no Word.

## Instalação

### Linux ✅ testado por nós

Testado em Debian (container ARM64, imagem `debian:bookworm`).

```bash
apt-get update && apt-get install -y pandoc
pandoc r.md -o r.html && pandoc r.md -o r.docx && ls -l r.* && cat r.html
```

### Windows ⚠️ Não testado por nós (instrução da documentação oficial: https://github.com/jgm/pandoc)

No PowerShell, com o `winget`:

```
winget install --source winget --exact --id JohnMacFarlane.Pandoc
pandoc r.md -o r.html
```

### Mac ⚠️ Não testado por nós (instrução da documentação oficial: https://github.com/jgm/pandoc)

No Terminal, com o Homebrew:

```
brew install pandoc
pandoc r.md -o r.html
```

## Erros comuns

### Vistos por nós (Linux, nos testes)

- **Extensão de saída desconhecida** (por exemplo `-o x.xyz`). Só aparece o aviso `Could not deduce format from file extension .xyz, Defaulting to html` e o código é 0: ele gera HTML sem reclamar de verdade. Confira a extensão que você digitou.
- **Arquivo de entrada que não existe.** `openBinaryFile: does not exist`, código 1.

### Outros possíveis, não vistos por nós ⚠️

- Qualquer problema específico de Windows ou Mac.
- Como o `.docx` fica aberto no Word: não abrimos.

## Como saber que deu certo

1. `pandoc r.md -o r.html` cria o arquivo e `cat r.html` mostra o HTML com os acentos certos.
