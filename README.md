# Fatiador de pôster

Divide uma imagem em várias folhas (A4, A3 ou Carta) para montar um pôster grande com uma impressora comum. Cada folha já sai com:

- **margem de impressora**, para a borda branca não comer o desenho;
- **faixa de sobreposição** à direita e embaixo, que fica por baixo na colagem e evita frestas;
- **marcas de corte** e **guias de encaixe** na margem branca (não aparecem no pôster montado);
- **nome da folha** (linha-coluna) para saber a ordem de montagem.

O resultado é um PDF pronto para imprimir em tamanho real. Tudo roda no navegador: a imagem não é enviada para nenhum servidor.

## Recursos

**Entrada**
- Imagem (JPG, PNG), **SVG** e **PDF** (moldes de costura, plantas e mapas mantêm a escala real do arquivo).
- **Faixa de texto**: digite a frase, escolha fonte e cores, e a ferramenta monta a faixa em várias folhas.
- **Colagem de fotos**: várias fotos viram um painel em grade.
- Colar imagem com Ctrl+V e arrastar e soltar em qualquer lugar.

**Tamanho e enquadramento**
- Assistente em 4 etapas com ícones (imagem, tamanho, imprimir, montar), uma etapa por vez e a prévia mudando conforme a etapa.
- Tamanho em cm ou por referência (porta, mesa, parede, pessoa), ou pelo número de folhas.
- **Comparador de papel**: mostra quantas folhas cada opção gasta (A4, A3, Carta, retrato ou paisagem).
- **Enquadrar**: girar, escolher proporção, dar zoom e arrastar para escolher o pedaço.
- Abas **Na parede** (escala com pessoa e sofá) e **Tamanho real** (como um trecho vai sair impresso).
- Indicador de qualidade: ótima, boa de longe ou vai borrar.

**Impressão e montagem**
- Margens por lado com predefinições, sobreposição ajustável e guias de encaixe que não aparecem no pôster.
- Montagem com sobreposição ou **lado a lado sem cola**.
- Página-mapa, **folha de teste de escala**, número grande no verso e régua de 5 cm na margem.
- **Pula folhas em branco** e permite reimprimir só algumas folhas.
- **Economia de tinta**: troca um fundo liso por branco.
- **Efeito retícula** (pontos pretos ou coloridos) para murais grandes com imagens de baixa resolução.

**Exportar e compartilhar**
- PDF pronto para imprimir ou **folhas como imagens (ZIP)** para levar à gráfica.
- **Salvar e abrir projeto** e **link com os ajustes**.
- Funciona no celular e **sem internet** depois do primeiro acesso (PWA). Português, inglês e espanhol.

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

## Desenvolvimento

É um único `index.html`, sem etapa de build. O teste ponta a ponta fica em `tests/test_tool.py` e roda automaticamente no GitHub Actions a cada mudança:

```bash
pip install playwright pypdf && playwright install chromium
python tests/test_tool.py
```

## Licença

MIT
