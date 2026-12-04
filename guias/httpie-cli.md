# HTTPie (httpie/cli)

Repositório oficial: https://github.com/httpie/cli

## O que é

Cliente de linha de comando para fazer pedidos HTTP (acessar APIs e sites) com comandos fáceis de ler e resposta colorida. O comando se chama `http`.

## Para quem serve

Para quem desenvolve ou testa APIs e quer enviar pedidos e ler a resposta sem montar comandos longos.

## O que testamos

- **Sistema:** Linux Debian ARM64 dentro de um container (caixa isolada). Windows e Mac: não testados.
- **Data:** 2026 (Teste #19 do canal).
- **Veredito:** Funciona, com um ajuste só em ambiente sem terminal.
- **Detalhe:** Versão 3.2.4. Mandamos "São Paulo" com acento e a resposta voltou certa; quando erramos o número, ele explicou o erro.
- **Tempo de instalação:** 46,9 s (ambiente virtual do Python mais `pip`).
- **Depende do site `httpbin.org`** estar no ar nos exemplos (estava).

## Instalação

### Linux ✅ testado por nós

Testado em Debian (container ARM64, imagem `python:3.12-bookworm`).

```bash
python3 -m venv /opt/h && /opt/h/bin/python -m pip install --upgrade pip wheel && /opt/h/bin/python -m pip install httpie && ln -s /opt/h/bin/http /usr/local/bin/http
http --body GET https://httpbin.org/get nome==Brasil
http --body POST https://httpbin.org/post cidade='São Paulo' idade:=30
```

O POST devolveu `"cidade": "São Paulo"` e `"idade": 30`.

### Windows ⚠️ Não testado por nós (instrução da documentação oficial: https://github.com/httpie/cli)

Com Python instalado, no PowerShell:

```
pip install httpie
http --body GET https://httpbin.org/get nome==Brasil
```

### Mac ⚠️ Não testado por nós (instrução da documentação oficial: https://github.com/httpie/cli)

No Terminal, com o Homebrew:

```
brew install httpie
http --body GET https://httpbin.org/get nome==Brasil
```

## Erros comuns

### Vistos por nós (Linux, nos testes)

- **POST sem terminal** (por exemplo, SSH sem TTY): `Request body (from stdin...) and request data (key=value) cannot be mixed`. Resolvemos com `--ignore-stdin`. No terminal de verdade, rodou sem a flag.
- **Domínio inexistente:** `gaierror ... name resolution`, saída 1.
- **`idade:=abc`** (texto onde se espera número): `Expecting value`, saída 1.

### Outros possíveis, não vistos por nós ⚠️

- Qualquer problema específico de Windows ou Mac.

## Como saber que deu certo

1. `http --body GET https://httpbin.org/get nome==Brasil` devolve um JSON com `"nome": "Brasil"`.
