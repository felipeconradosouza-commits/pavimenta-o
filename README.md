# Calculadora de pavimentação

Projeto inicial em Python para calcular a área de um retângulo e estimar o custo de pavimentação a partir do preço por metro quadrado.

## Como executar

Você precisa do Python 3. Não há bibliotecas extras para instalar.

1. Abra um terminal na pasta deste projeto.
2. Execute:

   ```powershell
   python main.py
   ```

   No Windows, se o comando `python` não funcionar, tente `py main.py`.

3. Informe o comprimento e a largura em metros e o preço em reais por m².

Os valores devem ser maiores que zero. Você pode usar `10,5` ou `10.5` para decimais. Não use separadores de milhar nem símbolos de moeda na entrada: digite `1500`, por exemplo.

## Exemplo

Para um comprimento de **10 m**, largura de **5 m** e preço de **R$ 120,00/m²**:

```text
Área: 50,00 m²
Custo estimado: R$ 6.000,00
```

As fórmulas são:

```text
área = comprimento × largura
custo = área × preço por m²
```

O resultado inclui somente os itens contemplados no preço por m² que você informar. Perdas, preparação do terreno, transporte e outros serviços não são calculados separadamente.

## Entenda o código

- `ler_numero`: lê e valida cada valor informado.
- `calcular_pavimentacao`: calcula a área e o custo.
- `formatar_numero`: formata o resultado com duas casas decimais.
- `main`: organiza as perguntas e mostra o resultado.

O módulo `decimal`, que já vem com Python, mantém os cálculos em representação decimal. O resultado é arredondado para duas casas na exibição.

## Próximas ideias

- Calcular várias áreas na mesma execução.
- Acrescentar percentual de perda de material.
- Salvar o orçamento em um arquivo.
