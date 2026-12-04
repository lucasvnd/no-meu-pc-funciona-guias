# ripgrep (rg) (BurntSushi/ripgrep)

Repositório oficial: https://github.com/BurntSushi/ripgrep

## O que é

Procura um texto dentro de todos os arquivos de uma pasta, muito rápido. O comando se chama `rg`.

## Para quem serve

Para quem precisa achar onde uma palavra ou trecho aparece num projeto ou numa pasta de documentos.

## O que testamos

- **Sistema:** Linux Debian ARM64 dentro de um container (caixa isolada). Windows e Mac: não testados.
- **Data:** 2026 (Teste #17 do canal).
- **Veredito:** Funciona (no terminal de verdade; veja a ressalva em erros).
- **Detalhe:** Procuramos a palavra "ação" numa pasta. Ele mostrou o arquivo, a linha e o trecho, com o acento certo. Versão 13.0.0 (a do `apt`, antiga).
- **Tempo de instalação:** 31 s (medido com outras instalações rodando juntas).

## Instalação

### Linux ✅ testado por nós

Testado em Debian (container ARM64, imagem `debian:bookworm`).

```bash
apt-get update && apt-get install -y ripgrep git
cd proj
rg 'ação'
rg -c Cliente
```

Dentro de script ou CI (sem terminal), passe a pasta: `rg 'ação' .`

### Windows ⚠️ Não testado por nós (instrução da documentação oficial: https://github.com/BurntSushi/ripgrep)

No PowerShell, com o `winget`:

```
winget install BurntSushi.ripgrep.MSVC
rg ação
```

### Mac ⚠️ Não testado por nós (instrução da documentação oficial: https://github.com/BurntSushi/ripgrep)

No Terminal, com o Homebrew:

```
brew install ripgrep
rg ação
```

## Erros comuns

### Vistos por nós (Linux, nos testes)

- **Nada encontrado quando rodado por script, sem terminal.** `rg 'ação'` sem pasta saiu com código 1 e nenhuma linha, nem para uma palavra que existia. Sem terminal, o `rg` lê a entrada padrão em vez da pasta atual. Com `rg 'ação' .` achou. Num terminal de verdade, `rg ação` achou sozinho. Não é defeito do programa, mas pega quem usa dentro de script.
- **Expressão inválida** (`rg '('`): `regex parse error ... unclosed group`, código 2.
- **Arquivo inexistente:** código 2. **Sem resultado:** código 1.

### Outros possíveis, não vistos por nós ⚠️

- Qualquer problema específico de Windows ou Mac.

## Como saber que deu certo

1. `rg ação` lista arquivo, linha e trecho, com a palavra destacada.
