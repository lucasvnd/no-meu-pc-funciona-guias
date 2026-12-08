# jq (jqlang/jq)

Repositório oficial: https://github.com/jqlang/jq

## O que é

Filtra e transforma dados JSON pela linha de comando: escolhe campos, filtra por condição, faz contas.

## Para quem serve

Para quem lida com JSON de APIs ou arquivos e quer extrair só o que interessa.

## O que testamos

- **Sistema:** Linux Debian ARM64 dentro de um container (caixa isolada). Windows e Mac: não testados.
- **Veredito:** Funciona.
- **Detalhe:** Versão 1.8.2, sem ajustes. Filtramos três alunos e ele devolveu só Ana e Cíntia (nota 8 ou mais), com acento certo.
- **Tempo de instalação:** 18,3 s (instalar o `curl` e baixar o binário linux-arm64 do release).

## Instalação

### Linux ✅ testado por nós

Testado em Debian (container ARM64, imagem `debian:bookworm`). O `curl` precisa estar instalado.

```bash
curl -L -o /usr/local/bin/jq https://github.com/jqlang/jq/releases/latest/download/jq-linux-arm64 && chmod +x /usr/local/bin/jq && jq --version
```

Crie um arquivo chamado `t.json` com este conteúdo:

```json
{"alunos":[{"nome":"Ana","nota":9},{"nome":"Beto","nota":6},{"nome":"Cíntia","nota":8}]}
```

Depois rode:

```bash
jq '.alunos[] | select(.nota >= 8) | .nome' t.json
jq '[.alunos[].nota] | add / length' t.json
```

Resultados: `"Ana"` e `"Cíntia"` no primeiro, `7.666666666666667` no segundo. O binário acima é para ARM64: em outro processador, escolha o arquivo certo na página de releases.

### Windows ⚠️ Não testado por nós (instrução da documentação oficial: https://github.com/jqlang/jq)

No PowerShell, com o `winget`:

```
winget install jqlang.jq
jq --version
```

### Mac ⚠️ Não testado por nós (instrução da documentação oficial: https://github.com/jqlang/jq)

No Terminal, com o Homebrew:

```
brew install jq
jq --version
```

## Erros comuns

### Vistos por nós (Linux, nos testes)

- **JSON incompleto:** `jq: parse error: Unfinished JSON term at EOF at line 1, column 12`, saída 5.
- **Arquivo inexistente:** `Could not open file`, saída 2.
- **Arquivo vazio:** nenhuma saída e código 0.

### Outros possíveis, não vistos por nós ⚠️

- Qualquer problema específico de Windows ou Mac.

## Como saber que deu certo

1. `jq --version` mostra a versão e o filtro devolve só os valores pedidos.
