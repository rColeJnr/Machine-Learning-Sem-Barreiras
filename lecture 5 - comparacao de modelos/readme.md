# ⚖️ Aula 5: Comparando Modelos de Regressão

[![Abrir no Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rColeJnr/Machine-Learning-Sem-Barreiras/blob/main/lecture%205%20-%20comparacao%20de%20modelos/comparacao_modelos.ipynb)

Na aula 4, o modelo **pré-estreia** errava em média 0.55 pontos. Nesta aula tentamos fazer melhor — e aprendemos a comparar modelos **de forma justa**.

- `Pipeline` e `ColumnTransformer`
- Validação cruzada (*cross-validation*)
- Regressão Linear, Ridge, Random Forest e Gradient Boosting
- Overfitting e underfitting
- Ajuste de hiperparâmetros com `GridSearchCV`
- Importância dos atributos por permutação

| Arquivo | Conteúdo |
|---|---|
| `comparacao_modelos.ipynb` | O notebook da aula |
| `exercicios.md` | Exercícios com soluções |

**Resultado:** o Gradient Boosting ajustado reduz o MAE no teste de 0.538 (Regressão Linear) para **0.507**.
