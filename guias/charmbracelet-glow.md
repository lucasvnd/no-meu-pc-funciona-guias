# glow (charmbracelet/glow)

Repositório oficial: https://github.com/charmbracelet/glow

## O que é

Mostra arquivos Markdown no terminal já formatados: títulos, listas, citações e tabelas.

## Para quem serve

Para quem lê arquivos `.md` (README, anotações) no terminal e quer uma leitura mais bonita.

## O que testamos

- **Sistema:** Linux Debian ARM64 dentro de um container (caixa isolada). Windows e Mac: não testados.
- **Data:** 2026 (Teste #26 do canal).
- **Veredito:** Funciona, com a ressalva do terminal.
- **Detalhe:** Mostramos uma lista de compras em Markdown. Saíram formatados título, itens `[✓]`/`[ ]`, citação e tabela, com os acentos certos. Versão 3.1.0.
- **Tempo de instalação:** 14,5 s (pelo repositório `apt` oficial da Charm).
- **Atenção:** o repositório da Charm é um repositório `apt` de terceiros que se adiciona ao sistema (o que o README manda). Fizemos isso só dentro do container.

## Instalação

### Linux ✅ testado por nós

Testado em Debian (container ARM64). Use o bloco de instalação do README oficial: baixar a chave com `curl`+`gpg`, adicionar `deb [signed-by=/etc/apt/keyrings/charm.gpg] https://repo.charm.sh/apt/ * *` e depois:

```bash
apt-get install -y glow
glow -s dark compras.md
```

Rode num terminal de verdade (com tela).

### Windows ⚠️ Não testado por nós (instrução da documentação oficial: https://github.com/charmbracelet/glow)

No PowerShell, com o `winget`:

```
winget install charmbracelet.glow
glow compras.md
```

### Mac ⚠️ Não testado por nós (instrução da documentação oficial: https://github.com/charmbracelet/glow)

No Terminal, com o Homebrew:

```
brew install glow
glow compras.md
```

## Erros comuns

### Vistos por nós (Linux, nos testes)

- **Sem terminal, a saída fica em branco.** Rodando sem terminal (por exemplo `docker exec` sem `-t`, ou com a saída num pipe), `glow arquivo.md` imprime só linhas em branco, com código 0. Com terminal, ou via entrada padrão (`glow - < arquivo.md`), formatou certo.
- **Arquivo inexistente:** `unable to open file`, código 1 (só visto com terminal).
- **Arquivo vazio:** saída em branco, código 0.

### Outros possíveis, não vistos por nós ⚠️

- Qualquer problema específico de Windows ou Mac.

## Como saber que deu certo

1. `glow -s dark compras.md` mostra o documento formatado, não o Markdown cru.
