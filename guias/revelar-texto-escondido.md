# revelar.py (lucasvnd/no-meu-pc-funciona-guias)

Repositório oficial: https://github.com/lucasvnd/no-meu-pc-funciona-guias

## O que é

Um script pequeno, feito pelo canal, que mostra o texto escondido em um arquivo. Alguns caracteres do Unicode (o bloco chamado "Tags") não aparecem na tela, mas continuam no arquivo, e uma ferramenta de IA pode ler o que está escrito com eles.

O script é um arquivo só: [revelar.py](https://raw.githubusercontent.com/lucasvnd/no-meu-pc-funciona-guias/main/revelar/revelar.py).

## Para quem serve

Para quem cola ou entrega a uma IA textos que vieram de outras pessoas (aviso, orçamento, pedido, instrução) e quer olhar antes se tem algo escondido.

O script só trata os caracteres do bloco Tags. Outros invisíveis (largura zero, controles de direção) ele não procura. Resultado "0 caracteres escondidos" vale só para esse bloco.

## O que testamos

Em 02/01/2027, no Windows 11, com Python 3.13, num arquivo de exemplo de padaria: o arquivo parecia um aviso comum sobre encomendas, e o script mostrou 55 caracteres escondidos na linha 5, com o texto da instrução que estava ali. Com `--limpar`, a cópia gravada deu 0 caracteres escondidos. Também baixamos o script com o `curl.exe` abaixo. Em Linux e Mac não testamos.

## Instalação

Precisa do Python 3. Não precisa instalar nenhum pacote.

### Windows ✅ testado por nós

Baixe o script na pasta onde está o arquivo que você quer olhar:

```
curl.exe -L -o revelar.py https://raw.githubusercontent.com/lucasvnd/no-meu-pc-funciona-guias/main/revelar/revelar.py
```

Mostre o que está escondido (troque `pedido.txt` pelo nome do seu arquivo):

```
python revelar.py pedido.txt
```

Para gravar uma cópia sem os caracteres escondidos (ela se chama `pedido.txt.limpo` e o original não muda):

```
python revelar.py --limpar pedido.txt
```

### Linux ⚠️ Não testado por nós (mesmos comandos, com python3)

```
curl -L -o revelar.py https://raw.githubusercontent.com/lucasvnd/no-meu-pc-funciona-guias/main/revelar/revelar.py
python3 revelar.py pedido.txt
```

### Mac ⚠️ Não testado por nós (mesmos comandos, com python3)

```
curl -L -o revelar.py https://raw.githubusercontent.com/lucasvnd/no-meu-pc-funciona-guias/main/revelar/revelar.py
python3 revelar.py pedido.txt
```

## Erros comuns

- `python` não é reconhecido: o Python não está instalado ou não está no PATH.
- Arquivo salvo em UTF-16 (por exemplo, criado com `>` no Windows PowerShell): o script responde 0 mesmo havendo texto escondido. Salve o arquivo como UTF-8 antes.
- `FileNotFoundError`: o nome do arquivo está errado ou ele está em outra pasta.
- Arquivo do Word ou PDF: o script lê texto puro. Copie o conteúdo para um arquivo `.txt` antes.

## Como saber que deu certo

Crie um arquivo de teste com a palavra PAO escondida:

```
python -c "open('teste.txt','w',encoding='utf-8').write('Aviso da padaria' + ''.join(chr(0xE0000+ord(c)) for c in 'PAO'))"
```

Depois rode:

```
python revelar.py teste.txt
```

A resposta esperada:

```
teste.txt: 3 caracteres escondidos
  linha 1 (3): PAO
```
