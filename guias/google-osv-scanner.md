# OSV-Scanner (google/osv-scanner)

Repositório oficial: https://github.com/google/osv-scanner

## O que é

Procura em um projeto as bibliotecas que têm falhas de segurança conhecidas, consultando a base pública osv.dev.

## Para quem serve

Para quem quer saber se as dependências de um projeto têm vulnerabilidades já registradas.

## O que testamos

- **Sistema:** Linux Debian ARM64 dentro de um container (caixa isolada). Windows e Mac: não testados.
- **Data:** 2026 (Teste #24 do canal).
- **Veredito:** Funciona.
- **Detalhe:** Escrevemos um `requirements.txt` com duas bibliotecas antigas de Python (`django==3.0.0` e `requests==2.19.0`). Resultado: `Total 5 packages affected by 48 known vulnerabilities (5 Critical, 19 High, 20 Medium, 4 Low, 0 Unknown)`. Os pacotes foram django, requests, urllib3, idna e certifi (os três últimos entraram como dependências resolvidas pela ferramenta). Versão 2.7.1.
- **Tempo de instalação:** 8,0 s.
- **Precisa de internet** para consultar a base osv.dev.

## Instalação

### Linux ✅ testado por nós

Testado em Debian (container ARM64).

```bash
apt-get update -qq && apt-get install -y -qq curl
curl -L -o /usr/local/bin/osv-scanner https://github.com/google/osv-scanner/releases/latest/download/osv-scanner_linux_arm64 && chmod +x /usr/local/bin/osv-scanner && osv-scanner --version
printf 'django==3.0.0\nrequests==2.19.0\n' > demo/requirements.txt && osv-scanner scan source -r demo
```

O binário acima é para ARM64: em outro processador, escolha o arquivo certo na página de releases.

### Windows ⚠️ Não testado por nós (instrução da documentação oficial: https://github.com/google/osv-scanner)

Baixe o arquivo para Windows na página de releases do projeto: https://github.com/google/osv-scanner/releases

```
osv-scanner scan source -r pasta-do-projeto
```

### Mac ⚠️ Não testado por nós (instrução da documentação oficial: https://github.com/google/osv-scanner)

No Terminal, com o Homebrew:

```
brew install osv-scanner
osv-scanner scan source -r pasta-do-projeto
```

## Erros comuns

### Vistos por nós (Linux, nos testes)

- **Pasta que não existe:** `failed to resolve path`, código 127.
- **`requirements.txt` vazio:** `No package sources found`, código 128.
- **Código de saída 1 quando acha vulnerabilidades.** É normal, não é falha da ferramenta.

### Outros possíveis, não vistos por nós ⚠️

- Qualquer problema específico de Windows ou Mac.

## Como saber que deu certo

1. A saída mostra o total de pacotes afetados e a lista de falhas (como as `PYSEC-...`).
