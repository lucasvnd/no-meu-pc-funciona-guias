# bat (sharkdp/bat)

Repositório oficial: https://github.com/sharkdp/bat

## O que é

Mostra o conteúdo de um arquivo no terminal como o `cat`, mas com cores, número de linha e o nome do arquivo no topo.

## Para quem serve

Para quem lê arquivos de código ou de configuração no terminal e quer uma leitura mais clara.

## O que testamos

- **Sistema:** Linux Debian ARM64 dentro de um container (caixa isolada). Windows e Mac: não testados.
- **Data:** 2026 (Teste #14 do canal).
- **Veredito:** Funciona, com um ajuste no Debian.
- **Detalhe:** Mostramos um arquivo Python: saiu colorido, com número de linha e nome do arquivo. Versão 0.22.1 (a do `apt`, que é antiga).
- **Tempo de instalação:** 9,9 s (medido com outras instalações rodando juntas).
- **Ajuste:** no Debian o comando se chama `batcat`. Criamos o atalho `bat` à mão, como o README já avisa.

## Instalação

### Linux ✅ testado por nós

Testado em Debian (container ARM64, imagem `debian:bookworm`).

```bash
apt-get update && apt-get install -y bat && ln -s /usr/bin/batcat /usr/local/bin/bat
bat --color=always --style=full ola.py
```

Na gravação usamos `bat --theme=Nord --paging=never ola.py`.

### Windows ⚠️ Não testado por nós (instrução da documentação oficial: https://github.com/sharkdp/bat)

No PowerShell, com o gerenciador `winget`:

```
winget install sharkdp.bat
bat ola.py
```

### Mac ⚠️ Não testado por nós (instrução da documentação oficial: https://github.com/sharkdp/bat)

No Terminal, com o Homebrew:

```
brew install bat
bat ola.py
```

## Erros comuns

### Vistos por nós (Linux, nos testes)

- **`bat: command not found` no Debian.** O programa se instala como `batcat`. A correção que usamos foi o atalho: `ln -s /usr/bin/batcat /usr/local/bin/bat`.
- **Arquivo que não existe.** `[bat error]: 'nao-existe.py': No such file or directory`, código 1.
- **Arquivo vazio.** Sai com código 0 e sem mostrar nada, sem aviso.

### Outros possíveis, não vistos por nós ⚠️

- Qualquer problema específico de Windows ou Mac.

## Como saber que deu certo

1. `bat ola.py` mostra o arquivo com cor, número de linha e o nome no topo.
