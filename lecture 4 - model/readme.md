# 🤖 Aula 4: Treinar, Avaliar e Fazer Deploy do Modelo

[![Abrir no Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rColeJnr/Machine-Learning-Sem-Barreiras/blob/main/lecture%204%20-%20model/modelo.ipynb)

Nesta aula finalizamos o **Preditor de Anime Score**: treinamos uma Regressão Linear com os dados preparados na aula 3, salvamos o modelo com `pickle` e criamos uma app web com `Streamlit` para testá-lo.

---

## 📁 Arquivos

| Arquivo | O que faz |
|---|---|
| `modelo.ipynb` | O notebook da aula: treina, avalia e salva o modelo em `anime_linear_model.pkl`. |
| `features.py` | Engenharia de atributos (log dos episódios/favoritos, gêneros, temas, dummies do rating). Usado **tanto no treino como na app**, para garantir que o modelo recebe sempre as mesmas colunas. |
| `app.py` | Interface web onde qualquer pessoa pode descrever um anime e ver a nota prevista. |
| `exercicios.md` | Exercícios da aula, com soluções. |

Os dados vêm de `../lecture 3 - data/anime_data_eda.csv` (gerado na aula 3).

---

## ▶️ Como rodar

1. Abra e rode todas as células de `modelo.ipynb` (no seu computador ou no Colab).
2. No seu computador, dentro desta pasta e com o ambiente `ml_env` ativo, abra a app:

```bash
streamlit run app.py
```

---

## 📊 Resultados

| Modelo | MAE | R² |
|---|---|---|
| Linha de base (prever sempre a média) | 0.60 | 0.00 |
| **Completo** (com `favorites`) | **0.44** | 0.43 |
| **Pré-estreia** (sem `favorites`) | 0.55 | 0.15 |

### ⚠️ Lição importante: vazamento de dados (data leakage)

O nosso desafio era prever a nota de um anime **antes de ele estrear**. Mas o número de `favorites` só existe **depois** da estreia — e animes bons recebem mais favoritos *porque* são bons. Usar essa coluna faz o modelo parecer melhor do que realmente seria num anime novo.

Por isso o notebook treina **dois** modelos:
- **Completo** — útil para animes que já estrearam.
- **Pré-estreia** — usa apenas gêneros, temas, classificação etária e episódios. O erro é maior, mas é a resposta honesta ao nosso desafio.

A app usa automaticamente o modelo certo, dependendo de o anime já ter estreado ou não.

> 💡 Na **aula 5** vamos tentar melhorar o modelo pré-estreia com algoritmos mais poderosos.
