# Terminalizer (faressoft/terminalizer)

Repositório oficial: https://github.com/faressoft/terminalizer

## O que é

Grava o que você faz no terminal e promete gerar um GIF animado (ou vídeo) dessa gravação.

## Para quem serve

A ideia seria para quem faz tutoriais e quer mostrar comandos em GIF. **No nosso teste, gravar e reproduzir funcionaram, mas gerar o GIF não.**

## O que testamos

- **Sistema:** Linux Debian ARM64 dentro de um container (caixa isolada). Windows e Mac: não testados.
- **Data:** 2026 (Teste #27 do canal).
- **Veredito:** NÃO funciona (a promessa principal do README, gerar o GIF, falhou).
- **Detalhe:** Versão 0.12.0, com Node 16.20.2.
- **Funcionou:** `terminalizer record demo` (criou `demo.yml` de 3177 bytes) e `terminalizer play demo` (reproduz a sessão).
- **Falhou:** `terminalizer render demo -o demo.gif` terminou com `Rendering exited with code 127` e o GIF não foi criado.
- **Causa:** faltou uma biblioteca do sistema (`libnss3`) para o Electron, que o programa usa para desenhar o GIF. Não houve segunda tentativa por falta de disco na nossa máquina de testes, então **não sabemos** se instalando a `libnss3` o GIF sairia.
- **Tempo de instalação:** 26,6 s (`npm install -g terminalizer`; o `npm audit` apontou 6 vulnerabilidades).

## Instalação

### Linux ✅ testado por nós

Testado em Debian (container ARM64), Node 16.20.2.

```bash
npm install -g terminalizer
terminalizer record demo
terminalizer play demo
terminalizer render demo -o demo.gif
```

O `record` é interativo: digitamos `echo Ola, mundo`, `ls /` e `exit`. Na gravação do vídeo usamos `terminalizer record demo -d 'ls /' -k`. A flag `-k` (`--skip-sharing`) evita a pergunta se você quer publicar em terminalizer.com, onde o padrão é Sim. O último comando (`render`) **falhou**.

### Windows ⚠️ Não testado por nós (instrução da documentação oficial: https://github.com/faressoft/terminalizer)

1. Instale o Node.js: https://nodejs.org/
2. No PowerShell:

```
npm install -g terminalizer
terminalizer record demo
```

Não sabemos se o `render` funciona no Windows.

### Mac ⚠️ Não testado por nós (instrução da documentação oficial: https://github.com/faressoft/terminalizer)

1. Instale o Node.js: https://nodejs.org/
2. No Terminal:

```
npm install -g terminalizer
terminalizer record demo
```

Não sabemos se o `render` funciona no Mac.

## Erros comuns

### Vistos por nós (Linux, nos testes)

- **`render` sem GIF.** `electron: error while loading shared libraries: libnss3.so ...` seguido de `Rendering exited with code 127`.
- **`-c` não é o comando.** Usamos `-c` como se fosse o comando a gravar, mas no terminalizer `-c` é o arquivo de configuração: `The provided file doesn't exit`. O comando é `-d`.
- **Gravação que não termina.** Com `-d` e um terminal simulado, a gravação ficou rodando até o limite de 120 s. Não investigamos.
- **`terminalizer play nao_existe`:** `The provided file doesn't exit`, código 1.

### Outros possíveis, não vistos por nós ⚠️

- Se o `render` funciona com a `libnss3` instalada, ou em Windows e Mac: não testamos.

## Como saber que deu certo

1. `terminalizer play demo` reproduz a sessão gravada. O `render` **não** chegou a gerar o GIF.
