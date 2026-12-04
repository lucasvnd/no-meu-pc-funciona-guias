# fkill-cli (sindresorhus/fkill-cli)

Repositório oficial: https://github.com/sindresorhus/fkill-cli

## O que é

Encerra processos (programas rodando) pelo nome ou pelo número (PID), pela linha de comando.

## Para quem serve

Para quem tem um programa travado ou rodando em segundo plano e quer encerrá-lo sem procurar em menus.

## O que testamos

- **Sistema:** Linux Debian ARM64 dentro de um container (caixa isolada). Windows e Mac: não testados.
- **Data:** 2026 (Teste #16 do canal).
- **Veredito:** Funciona, com um ajuste no Linux.
- **Detalhe:** Abrimos um processo em segundo plano e o `fkill` o encerrou pelo nome; ele sumiu da lista. Versão 9.0.0, Node v22.23.5.
- **Tempo de instalação:** 150 s (teto, medido com outras instalações juntas) mais 2,5 s para o `psmisc`.
- **Ajuste:** o README manda só `npm install --global fkill-cli`, mas num Debian mínimo `fkill <nome>` falha até instalar o `killall` (pacote `psmisc`).

## Instalação

### Linux ✅ testado por nós

Testado em Debian (container ARM64, imagem `node:22-bookworm`).

```bash
apt-get install -y npm psmisc && npm install -g fkill-cli
cp /bin/sleep /usr/local/bin/pausa3
pausa3 600 &
fkill pausa3
```

O processo `pausa3` sumiu da lista. A gravação do vídeo rodou num container onde o `psmisc` já estava instalado, ou seja, depois do ajuste.

### Windows ⚠️ Não testado por nós (instrução da documentação oficial: https://github.com/sindresorhus/fkill-cli)

1. Instale o Node.js: https://nodejs.org/
2. No PowerShell:

```
npm install --global fkill-cli
fkill nome-do-programa
```

### Mac ⚠️ Não testado por nós (instrução da documentação oficial: https://github.com/sindresorhus/fkill-cli)

1. Instale o Node.js: https://nodejs.org/
2. No Terminal:

```
npm install --global fkill-cli
fkill nome-do-programa
```

## Erros comuns

### Vistos por nós (Linux, nos testes)

- **`killall` ausente.** `fkill lince` (por nome) falha com `killall doesn't seem to be installed and is required by fkill`. Por PID funcionou sem ele. A solução: `apt-get install -y psmisc`.
- **A mensagem que aparece primeiro engana.** Vem só `Error killing process. Would you like to use the force?` e depois um erro do prompt (`ExitPromptError`), sem citar o `killall`. Só com `--force` (ou `-f`) a causa aparece.
- **Nome que não existe.** Ele pergunta `Error killing process... use the force?` e sai com código 0.
- **Só no nosso ambiente:** no container o processo número 1 era um `sleep`, não um init. Por isso `fkill sleep` tentou matar o PID 1 também, e processos órfãos mortos ficaram zumbis. Não é defeito do programa. O teste final usou um nome próprio (`pausa3`).

### Outros possíveis, não vistos por nós ⚠️

- Se o Windows ou o Mac precisam de algo extra como o `killall`: não sabemos, não testamos.

## Como saber que deu certo

1. Depois do `fkill pausa3`, o processo não aparece mais na lista de processos.
