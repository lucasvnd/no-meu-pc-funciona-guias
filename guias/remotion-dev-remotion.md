# Remotion (remotion-dev/remotion)

Repositório oficial: https://github.com/remotion-dev/remotion

## O que é

Um programa para **criar vídeos escrevendo código** (em React, uma biblioteca de JavaScript para montar telas). Você descreve o que aparece em cada instante e o programa gera o arquivo de vídeo MP4.

## Para quem serve

Para quem tem alguma familiaridade com código, ou usa uma IA para escrever o código, e quer gerar vídeos repetidos ou automáticos (por exemplo, anúncios com o texto trocado). No nosso teste, uma IA escreveu a "receita" e saiu um anúncio em cerca de 5 minutos sem escrevermos código. A IA é paga à parte, e o resultado precisa ser conferido por uma pessoa.

**Licença:** a do Remotion não é uma licença comum de código aberto. Segundo o arquivo `LICENSE.md` do repositório, pessoas, empresas com até 3 funcionários e organizações sem fins lucrativos podem usar de graça. Empresas maiores com fins lucrativos precisam de licença paga. Leia o arquivo antes de usar em trabalho: https://github.com/remotion-dev/remotion/blob/main/LICENSE.md

## O que testamos

- **Sistema principal:** Linux Debian ARM64 dentro de um container, com Node 22, em 01/12/2026 (versão 4.0.548, commit `9d64310`).
- **Resultado no Linux:** o vídeo saiu completo (MP4 1920x1080, 5 segundos, 30 quadros por segundo, 150 quadros), com som, acento e animação. A instalação levou cerca de 26 segundos. Mas o primeiro render falhou por falta de bibliotecas do sistema (veja "Erros comuns").
- **Windows e macOS, só em máquina virtual de CI:** rodamos o mesmo teste (criar o projeto e gerar o vídeo) em máquinas virtuais do GitHub Actions, com Windows (`windows-latest`) e macOS (`macos-latest`, ARM64). Em ambos o projeto foi criado e o vídeo saiu, sem erro. Isso é **diferente de testar num computador de uma pessoa comum**: são máquinas de teste automáticas, recém-criadas, e ninguém usou o programa com a mão. O registro completo fica nos arquivos internos do canal (não públicos).
- **Nota do canal:** 8,5 de 10. Veredito: Excelente.
- **Episódio:** ainda sem link direto nos nossos registros. Veja o canal: https://www.youtube.com/@nomeupcfunc_br

## Instalação

Em todos os sistemas você precisa antes do **Node.js** (o programa que roda o `npx`). A versão que o projeto gerado pede é a 20.19 ou mais nova (ou a 22.13+). Para saber a sua, abra o terminal e digite `node -v`.

### Linux ✅ testado por nós

Testado em Debian 12 ARM64, num container, em 01/12/2026.

**Passo 1.** Instale as bibliotecas do sistema que o navegador interno do Remotion exige. No nosso teste, sem elas o primeiro vídeo falhou:

```bash
apt-get update
apt-get install -y libnss3 libdbus-1-3 libatk1.0-0 libgbm-dev libasound2 libxrandr2 libxkbcommon-dev libxfixes3 libxcomposite1 libxdamage1 libatk-bridge2.0-0 libpango-1.0-0 libcairo2 libcups2
```

No nosso container o usuário era `root` (administrador), então não usamos `sudo`. No seu Linux provavelmente você vai precisar colocar `sudo` na frente. Isso levou cerca de 9 segundos. (Nota: no Ubuntu da máquina virtual do GitHub não faltou nada, então talvez você nem precise desse passo.)

**Passo 2.** Crie um projeto em branco:

```bash
npx --yes create-video@latest --yes --blank video
```

Levou cerca de 26 segundos e instalou 337 pacotes.

**Passo 3.** Gere um vídeo de teste (depende de ter uma composição chamada `MyComp`; no nosso teste escrevemos uma):

```bash
cd video
npx remotion render MyComp out/video.mp4
```

Na primeira vez o Remotion baixa um navegador interno (Chrome Headless Shell). O render dos 150 quadros levou cerca de 16 segundos.

### Windows ⚠️ Não testado por nós em PC de verdade (instrução copiada da documentação oficial: https://www.remotion.dev/docs/)

Rodou sem erro numa máquina virtual do GitHub (veja acima), mas nunca num computador de uso comum.

1. Instale o Node.js: https://nodejs.org/
2. No Terminal ou PowerShell: `npx create-video@latest`
3. Siga as perguntas na tela. Depois, dentro da pasta criada, o README oficial indica `npm run dev` para abrir o editor de vídeo no navegador e `npx remotion render` para gerar o arquivo.

### Mac ⚠️ Não testado por nós em Mac de verdade (instrução copiada da documentação oficial: https://www.remotion.dev/docs/)

Rodou sem erro numa máquina virtual macOS do GitHub (veja acima), mas nunca num Mac de uso comum.

1. Instale o Node.js: https://nodejs.org/
2. No Terminal: `npx create-video@latest`
3. Os mesmos passos do Windows para abrir e gerar o vídeo.

## Erros comuns

### Vistos por nós

- **No Linux: `Failed to launch the browser process!` e `libnspr4.so: cannot open shared object file`.** Faltam bibliotecas do sistema para o navegador interno. O `npx` não avisa antes. Instalar as bibliotecas do Passo 1 resolveu.
- **`Error creating git repository: ... git commit` ao criar o projeto.** O projeto foi criado mesmo assim (o próprio programa diz "Project has been created nonetheless"). Vimos no container; não investigamos a causa.
- **Erro de tipo no código não impede o vídeo.** O verificador `tsc` aponta o erro, mas o `npx remotion render` gera o MP4 do mesmo jeito. Se quiser conferir, rode o verificador à parte. Só erro de sintaxe ou falha na hora de rodar parou o render.
- **`npm audit` mostra 6 alertas de severidade alta.** Vimos nos 3 sistemas. Na nossa análise, todos vêm de um único problema numa peça chamada `ws` (negação de serviço, ou seja, derrubar o programa, não vazar dados), usada pelo Remotion para conversar com o navegador interno na própria máquina. Isso é o que a nossa análise concluiu naquele dia; não é garantia, e a situação pode mudar com novas versões.
- **Só no Windows (máquina virtual):** o vídeo saiu com formato de cor diferente (`yuvj420p`) e arquivo maior (816 KB contra cerca de 500 KB nos outros). Não é falha: o vídeo foi gerado.

### Outros possíveis, não vistos por nós ⚠️

- Erros de permissão, antivírus, caminho com espaço ou acento em computadores Windows e Mac de verdade.
- Computador com pouca memória travando durante o render.
- Mudanças de versão: testamos a 4.0.548.

## Como saber que deu certo

1. `npx create-video@latest` termina mostrando "Get started by running" e uma pasta do projeto aparece.
2. `npx remotion render MyComp out/video.mp4` termina com `Encoded 150/150` (ou número equivalente ao tamanho do seu vídeo), e o arquivo `out/video.mp4` existe.
3. O arquivo abre em qualquer player de vídeo.
