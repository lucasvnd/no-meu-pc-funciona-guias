# zizmor (zizmorcore/zizmor)

Repositório oficial: https://github.com/zizmorcore/zizmor

## O que é

Analisa arquivos de workflow do GitHub Actions (os `.yml` em `.github/workflows`) e aponta brechas de segurança.

## Para quem serve

Para quem mantém repositórios no GitHub e quer checar se a automação tem erros que abrem brecha.

## O que testamos

- **Sistema:** Linux Debian ARM64 dentro de um container (caixa isolada). Windows e Mac: não testados.
- **Data:** 2026 (Teste #25 do canal).
- **Veredito:** Funciona.
- **Detalhe:** Escrevemos um workflow de propósito com uma brecha. O zizmor apontou `error[template-injection]`, `error[dangerous-triggers]` e `warning[excessive-permissions]`, com resumo `7 findings (4 suppressed...)`. Versão 1.33.1.
- **Tempo de instalação:** 5,1 s.
- Rodou igual sem token do GitHub. O programa avisa que roda em modo offline por padrão (aviso do próprio programa), o que não mudou os achados.

## Instalação

### Linux ✅ testado por nós

Testado em Debian (container ARM64, imagem `python:3.12-bookworm`).

```bash
python3 -m venv /opt/z && /opt/z/bin/pip install zizmor && ln -s /opt/z/bin/zizmor /usr/local/bin/zizmor && zizmor --version
mkdir -p proj/.github/workflows
printf 'on: [issue_comment]\njobs:\n  oi:\n    runs-on: ubuntu-latest\n    steps:\n      - run: echo "${{ github.event.comment.body }}"\n' > proj/.github/workflows/ci.yml
zizmor proj
```

### Windows ⚠️ Não testado por nós (instrução da documentação oficial: https://github.com/zizmorcore/zizmor)

Com Python instalado, no PowerShell:

```
pip install zizmor
zizmor pasta-do-projeto
```

### Mac ⚠️ Não testado por nós (instrução da documentação oficial: https://github.com/zizmorcore/zizmor)

Com Python instalado, no Terminal:

```
pip install zizmor
zizmor pasta-do-projeto
```

## Erros comuns

### Vistos por nós (Linux, nos testes)

- **Pasta sem workflow ou YAML inválido:** `no inputs collected`, código 3.
- **Código de saída 14 quando há achados.** É normal, não é falha.
- **Aviso do `pip`** de versão nova. É só aviso.

### Outros possíveis, não vistos por nós ⚠️

- Qualquer problema específico de Windows ou Mac.

## Como saber que deu certo

1. `zizmor --version` mostra a versão, e `zizmor proj` lista os achados.
