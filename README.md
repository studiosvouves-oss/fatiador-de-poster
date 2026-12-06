# Fatiador de pôster

Divide uma imagem em várias folhas (A4, A3 ou Carta) para montar um pôster grande com uma impressora comum. Cada folha já sai com:

- **margem de impressora**, para a borda branca não comer o desenho;
- **faixa de sobreposição** à direita e embaixo, que fica por baixo na colagem e evita frestas;
- **marcas de corte** e **guias de encaixe** na margem branca (não aparecem no pôster montado);
- **nome da folha** (linha-coluna) para saber a ordem de montagem.

O resultado é um PDF pronto para imprimir em tamanho real. Tudo roda no navegador: a imagem não é enviada para nenhum servidor.

## Recursos

- **Dois modos:** pelo número de folhas (colunas × linhas) ou pelo tamanho final em cm, com a grade calculada sozinha.
- **Orientação automática:** escolhe retrato ou paisagem pelo que gasta menos folhas.
- **Margens por lado**, com predefinições (6 mm, 3 mm, base maior) para impressoras que não imprimem até a borda.
- **Página-mapa** no início do PDF, com a miniatura do pôster e a ordem das folhas.
- **Folha de teste de escala** com régua de 10 cm, para conferir se a impressora está em 100%.
- **Reimpressão parcial:** marque só as folhas que quer imprimir.
- **Prévia de cada folha** antes de gerar o PDF.
- **Funciona no celular e sem internet** depois do primeiro acesso (PWA).
- **Português, inglês e espanhol.**

## Como usar

1. Abra o `index.html` no navegador (ou a versão publicada).
2. Arraste a imagem, escolha colunas, linhas, papel, margem e sobreposição.
3. Clique em **Gerar PDF**.

### Na impressora

- Imprima em **Tamanho real / 100%**, sem "Ajustar à página".
- **Não** use o modo "Sem margens": a margem já está prevista no arquivo.
- Escolha o tipo de papel certo (ex.: fotográfico brilhante) nas preferências da impressora.
- Faça um teste em sulfite antes de usar papel caro.

### Na montagem

1. A folha **1-1** (canto superior esquerdo) fica inteira.
2. Nas demais, corte a borda branca da **esquerda** e do **topo** na beira da imagem.
3. Alinhe a beira cortada com as marquinhas da folha vizinha e cole.

## Licença

MIT
