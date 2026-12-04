# Puck (puckeditor/puck)

Repositório oficial: https://github.com/puckeditor/puck

## O que é

Um editor visual de páginas para quem faz sites com **React** (uma biblioteca para construir telas de sites, escrita em JavaScript). Você monta a página arrastando blocos, e os blocos são componentes que o próprio programador criou. O editor é embutido no seu site. Licença MIT. O repositório também menciona serviços pagos opcionais (Puck Cloud e Puck AI), que não usamos.

## Para quem serve

Para quem já tem ou vai criar um site em React e quer que outras pessoas editem as páginas arrastando blocos, sem mexer em código. **Não é um programa pronto para quem nunca mexeu com sites**: você precisa criar um projeto e, para criar blocos novos, escrever código.

## O que testamos

- **Sistema:** Linux Debian ARM64 dentro de um container, com Node 20. Windows e Mac: não testados.
- **Data:** 29/11/2026 (commit `aea29a7`; pacote `create-puck-app` 0.24.2).
- **Resultado:** funcionou **depois de ajustes nossos**. Criamos o app de exemplo, arrastamos blocos, escrevemos texto em português, clicamos em Publish e a página publicada apareceu certinha, com acentos. Mas o app recém-criado abriu com erro 500 até trocarmos um arquivo (veja "Erros comuns").
- **Limites do que vimos:** o app de exemplo tem um único tipo de bloco, e as páginas ficam num arquivo `database.json`, não num banco de dados de verdade. Se esse arquivo ficar corrompido, o editor deixa de abrir (erro 500).
- **Nota do canal:** 7,3 de 10. Veredito do dono: "Aprovo".
- **Episódio:** https://youtu.be/KpyjlQrK_QE

## Instalação

Em todos os sistemas você precisa antes do **Node.js** (o programa que roda o `npm` e o `npx`). Para saber se já tem, abra o terminal e digite `node -v`.

### Linux ✅ testado por nós

Testado em Debian 12 ARM64, num container com Node 20, em 29/11/2026. Criar o app de exemplo:

```bash
npx --yes create-puck-app my-app --use-npm
```

O comando faz perguntas. Uma delas é "Add Puck AI to the editor?" (Puck AI exige conta no Puck Cloud). Nós respondemos `n` (não). Ele cria a pasta `my-app` e instala as peças necessárias.

**Ajuste que precisamos fazer para o app abrir** (veja "Erros comuns"): trocar o arquivo `app/favicon.ico` por uma cópia boa do repositório oficial:

```bash
cd my-app
curl -fsSL -o app/favicon.ico https://raw.githubusercontent.com/puckeditor/puck/main/recipes/next/app/favicon.ico
```

Nota: nós trocamos o arquivo copiando do repositório já baixado, em vez de usar esse `curl`. Depois da troca, a página inicial e o `/edit` responderam normalmente. O `curl` acima faz a mesma troca, mas ele em si não foi o comando que rodamos.

Ligar o app:

```bash
npm run dev
```

Depois abra no navegador `http://localhost:3000/edit` para editar a página inicial, ou `http://localhost:3000/promo/edit` para criar uma página nova em `/promo`.

### Windows ⚠️ Não testado por nós (instrução copiada da documentação oficial: https://puckeditor.com/docs)

1. Instale o Node.js: https://nodejs.org/
2. Abra o Terminal ou o PowerShell e rode `npx create-puck-app my-app`.
3. Entre na pasta (`cd my-app`) e rode `npm run dev`.

Se for adicionar o Puck a um projeto React que você já tem, o README oficial (https://github.com/puckeditor/puck) mostra `npm i @puckeditor/core --save`.

### Mac ⚠️ Não testado por nós (instrução copiada da documentação oficial: https://puckeditor.com/docs)

Os mesmos passos do Windows: instalar o Node.js (https://nodejs.org/), rodar `npx create-puck-app my-app`, entrar na pasta e rodar `npm run dev`.

## Erros comuns

### Vistos por nós (Linux, nos testes)

- **Tela de erro 500 logo depois de criar o app.** O terminal mostra `Processing image failed` e `Format error decoding Ico`. Causa: o arquivo `favicon.ico` (o iconezinho da aba) que vem dentro do pacote publicado no npm tem 16832 bytes, e o do repositório tem 15086. Esse arquivo do pacote o Next.js não consegue ler. Trocar pelo arquivo do repositório resolveu e as páginas voltaram a abrir (200).
- **`ENOSPC: no space left on device` na instalação.** Foi falta de espaço no disco do nosso container, e deixou a pasta `node_modules` pela metade. Reinstalar do zero (`rm -rf node_modules package-lock.json` e `npm install`) resolveu. É um problema do ambiente de teste e pode não acontecer com você, mas se aparecer, confira o espaço livre.
- **Aviso sobre `allowedDevOrigins` do Next.** Apareceu porque acessamos o app por um túnel e não pelo `localhost`. Se você abrir direto em `http://localhost:3000`, pode ser que nem veja.
- **Editor, rotas novas e a API param (500) se o `database.json` ficar corrompido.** Só aconteceu quando nós estragamos o arquivo de propósito. Não mexa nele à mão.

### Outros possíveis, não vistos por nós ⚠️

- Erros próprios do Windows e do Mac (permissão, antivírus, caminho com espaço ou acento).
- Porta 3000 já ocupada por outro programa.
- Versão do Node diferente da 20 que usamos.

## Como saber que deu certo

1. Depois do `npm run dev`, o terminal mostra que o servidor subiu e `http://localhost:3000` abre uma página (no nosso teste, o texto "Edit this page by adding /edit to the end of the URL").
2. `http://localhost:3000/edit` abre o editor, com a lista de blocos de um lado.
3. Arraste um bloco para a página, escreva um texto e clique em **Publish**. Abrir de novo a página (por exemplo `/promo`) mostra o que você escreveu.
