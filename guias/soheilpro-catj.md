# catj (soheilpro/catj)

Repositório oficial: https://github.com/soheilpro/catj

## O que é

Mostra um arquivo JSON como uma lista de linhas, cada uma com o caminho até o valor (por exemplo `.itens[0].produto = "pão"`). Funciona pela linha de comando.

## Para quem serve

Para quem precisa olhar um JSON grande e achar rápido onde está cada valor, sem ficar contando chaves e colchetes.

## O que testamos

- **Sistema:** Linux Debian ARM64 dentro de um container (caixa isolada). Windows e Mac: não testados.
- **Data:** 2026 (Teste #13 do canal).
- **Veredito:** Funciona.
- **Detalhe:** Rodamos o caminho do README com um pedido de padaria ("Padaria do Zé", "pão", "café") e a saída conferiu. Versão 1.0.4, Node v22.23.5.
- **Tempo de instalação:** 146 s no total, medido com outras instalações rodando juntas na mesma máquina, então é um teto. O `npm install` em si levou cerca de 1 s.

## Instalação

### Linux ✅ testado por nós

Testado em Debian (container ARM64, imagem `node:22-bookworm`).

```bash
apt-get update && apt-get install -y npm && npm install -g catj
catj pedido.json
```

### Windows ⚠️ Não testado por nós (instrução da documentação oficial: https://github.com/soheilpro/catj)

1. Instale o Node.js: https://nodejs.org/
2. No PowerShell:

```
npm install -g catj
catj pedido.json
```

### Mac ⚠️ Não testado por nós (instrução da documentação oficial: https://github.com/soheilpro/catj)

1. Instale o Node.js: https://nodejs.org/
2. No Terminal:

```
npm install -g catj
catj pedido.json
```

## Erros comuns

### Vistos por nós (Linux, nos testes)

- **JSON quebrado ou arquivo vazio.** Não há mensagem amigável: o programa sai com código 1 e mostra uma pilha de erro do Node (`SyntaxError: Unexpected end of JSON input`). Se você vir isso, o problema está no arquivo, não na instalação.

### Outros possíveis, não vistos por nós ⚠️

- Qualquer problema específico de Windows ou Mac.

## Como saber que deu certo

1. `catj pedido.json` escreve uma linha por valor, com o caminho antes do `=`.
