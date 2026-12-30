# Padaria do Seu Zé

Projeto de exemplo do guia do Claude Code. A padaria e o sistema de caixa são inventados.

**O erro é de propósito.** Uma compra de R$ 7,50 paga com R$ 10,00 deveria dar R$ 2,50 de troco, mas o sistema mostra -2,50. A ideia é você pedir ao Claude Code para achar e corrigir.

## Como baixar (Windows, sem Git)

1. Baixe o [ZIP deste repositório](https://github.com/lucasvnd/no-meu-pc-funciona-guias/archive/refs/heads/main.zip).
2. Clique com o botão direito no arquivo baixado e escolha **Extrair tudo**.
3. Abra a pasta extraída até chegar em `padaria-do-ze`.
4. Crie a pasta `C:\padaria\caixa` e copie para ela os arquivos de `padaria-do-ze`. Se você já tem arquivos seus nessa pasta, use outra, para não sobrescrever nada.

## Como ver o erro

Precisa do Python instalado. No PowerShell:

```powershell
cd C:\padaria\caixa
python -m unittest
```

Um teste falha, com `-2.5 != 2.5`. É o erro do troco.
