# 🎓 Machine Learning Sem Barreiras

[![Notebooks](https://github.com/rColeJnr/Machine-Learning-Sem-Barreiras/actions/workflows/notebooks.yml/badge.svg)](https://github.com/rColeJnr/Machine-Learning-Sem-Barreiras/actions/workflows/notebooks.yml)
[![Licença: MIT + CC BY 4.0](https://img.shields.io/badge/licen%C3%A7a-MIT%20%2B%20CC%20BY%204.0-blue)](LICENSE-CONTEUDO.md)

**Um curso de Machine Learning para iniciantes, totalmente em português.**

A maior parte do material de Machine Learning está em inglês — e para muita gente isso é uma barreira. Este curso existe para removê-la: explicações, código comentado, gráficos e exercícios, tudo em português, para falantes de português de qualquer país.

O curso leva estudantes do zero (Python básico) até a construção e o deploy de modelos de Machine Learning. O foco não é só a teoria, mas entender o **porquê** de cada decisão técnica: por que usar certa biblioteca, por que escolher um modelo em vez de outro — desde a limpeza dos dados até o deploy do modelo.

---

## 🚀 Como Começar

### Opção 1: No navegador, sem instalar nada (recomendado para começar)
Clique no botão **"Abrir no Colab"** de qualquer aula na tabela abaixo. O notebook abre no [Google Colab](https://colab.research.google.com), basta ter uma conta Google. Os dados são baixados automaticamente.

### Opção 2: No seu computador
1. Siga o [guia de configuração](<lecture 1 - introducao/guia de configuracao.md>) para instalar o Miniconda e criar o ambiente `ml_env`.
2. Baixe este repositório e instale as bibliotecas do curso:
   ```bash
   git clone https://github.com/rColeJnr/Machine-Learning-Sem-Barreiras.git
   cd Machine-Learning-Sem-Barreiras
   pip install -r requirements.txt
   ```
3. Abra os notebooks com `jupyter notebook` e siga as aulas por ordem.

---

## 📚 Aulas

| Aula | Notebook | Rodar online | Praticar |
|---|---|---|---|
| 1 | [Introdução ao Machine Learning](<lecture 1 - introducao/introducao.ipynb>) | [![Abrir no Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rColeJnr/Machine-Learning-Sem-Barreiras/blob/main/lecture%201%20-%20introducao/introducao.ipynb) | [Exercícios](<lecture 1 - introducao/exercicios.md>) |
| 2 | [Regressão Linear (California Housing)](<lecture 2 - regressao/notebook.ipynb>) | [![Abrir no Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rColeJnr/Machine-Learning-Sem-Barreiras/blob/main/lecture%202%20-%20regressao/notebook.ipynb) | [Exercícios](<lecture 2 - regressao/exercicios.md>) |
| 3a | [Limpeza de dados](<lecture 3 - data/limpeza_da_data.ipynb>) | [![Abrir no Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rColeJnr/Machine-Learning-Sem-Barreiras/blob/main/lecture%203%20-%20data/limpeza_da_data.ipynb) | [Exercícios](<lecture 3 - data/exercicios.md>) |
| 3b | [Análise exploratória (EDA)](<lecture 3 - data/eda_da_data.ipynb>) | [![Abrir no Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rColeJnr/Machine-Learning-Sem-Barreiras/blob/main/lecture%203%20-%20data/eda_da_data.ipynb) | ↑ |
| 4 | [Treinar, avaliar e salvar o modelo](<lecture 4 - model/modelo.ipynb>) | [![Abrir no Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rColeJnr/Machine-Learning-Sem-Barreiras/blob/main/lecture%204%20-%20model/modelo.ipynb) | [Exercícios](<lecture 4 - model/exercicios.md>) |
| 5 | [Comparando modelos de regressão](<lecture 5 - comparacao de modelos/comparacao_modelos.ipynb>) | [![Abrir no Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rColeJnr/Machine-Learning-Sem-Barreiras/blob/main/lecture%205%20-%20comparacao%20de%20modelos/comparacao_modelos.ipynb) | [Exercícios](<lecture 5 - comparacao de modelos/exercicios.md>) |
| 6 | [Classificação](<lecture 6 - classificacao/classificacao.ipynb>) | [![Abrir no Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rColeJnr/Machine-Learning-Sem-Barreiras/blob/main/lecture%206%20-%20classificacao/classificacao.ipynb) | [Exercícios](<lecture 6 - classificacao/exercicios.md>) |
| 7 | [Coletando os seus próprios dados (API)](<lecture 7 - coleta de dados/coleta_de_dados.ipynb>) | [![Abrir no Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rColeJnr/Machine-Learning-Sem-Barreiras/blob/main/lecture%207%20-%20coleta%20de%20dados/coleta_de_dados.ipynb) | [Exercícios](<lecture 7 - coleta de dados/exercicios.md>) |

---

## 🏗️ Estrutura do Curso

### 1. Introdução ao Machine Learning
* **Fundamentos:** O que é aprendizado de máquina e como ele se diferencia da programação tradicional.
* **Tipos de aprendizado:** supervisionado (regressão e classificação), não supervisionado e por reforço.
* **Ambiente:** configuração do Python, Jupyter e bibliotecas ([guia](<lecture 1 - introducao/guia de configuracao.md>)).

### 2. Introdução à Regressão
* **Regressão:** O que é regressão e quais são os tipos ([teoria](<lecture 2 - regressao/regressao.md>)).
* **Treino vs. teste:** Por que separar os dados.
* **Métricas:** MSE, RMSE, MAE e R² — como saber se o modelo é bom?

### 3. Análise de Dados *(início do projeto Preditor de Anime Score)*
* **Limpeza de dados:** valores em falta, conversão de tipos, colunas inúteis.
* **EDA (Análise Exploratória de Dados):** descoberta de padrões, correlações e visualização dos dados.
* **Engenharia de atributos:** transformar categorias em números (one-hot encoding, dummies).

### 4. Treinar, Avaliar e Fazer Deploy do Modelo
* **Avaliação honesta:** linha de base e **vazamento de dados** (data leakage).
* **Persistência:** salvar o modelo treinado com `pickle`.
* **Interface interativa:** uma app web com `Streamlit`.

### 5. Comparando Modelos
* **Pipeline e ColumnTransformer:** preparar os dados do jeito profissional.
* **Validação cruzada:** comparar modelos de forma justa.
* **Random Forest e Gradient Boosting**, **overfitting** e ajuste de hiperparâmetros com `GridSearchCV`.

### 6. Classificação
* **Regressão Logística:** prever categorias e probabilidades.
* **Métricas de classificação:** a armadilha da acurácia, matriz de confusão, precisão, recall, F1 e curva ROC.
* **Classes desbalanceadas** e escolha do limiar de decisão.

### 7. Coletando os Seus Próprios Dados
* **APIs e JSON:** pedir dados do MyAnimeList à API [jikan-edge](https://github.com/LucasHenriqueDiniz/jikan-edge) com `requests`.
* **Coleta responsável:** paginação, limites de uso e cache.
* ℹ️ Cada aluno coleta os **seus próprios dados** (`RECOLETAR = True`): é preciso internet, e a coleta de 400 animes demora entre 8 e 20 minutos. Depois da primeira coleta, use `RECOLETAR = False` para reaproveitar o arquivo salvo.
* **Melhores dados vs. melhores algoritmos:** os novos atributos melhoram o modelo?

---

## 🧪 Projeto Prático: Preditor de Anime Score

Do início ao fim do curso construímos um **Preditor de Scores de Animes**.

> **O Desafio:** É possível prever a nota que o público dará a um anime antes mesmo de ele estrear, baseando-se apenas no seu gênero, temas, número de episódios e classificação etária?

| Modelo | Aula | MAE (erro médio, em pontos de nota) |
|---|---|---|
| Linha de base (chutar sempre a média) | 4 | 0.60 |
| Regressão Linear pré-estreia | 4 | 0.55 |
| Gradient Boosting ajustado | 5 | 0.51 |

---

## 🏆 Desafio Final

Consegue fazer melhor do que o **Gradient Boosting da aula 5 (MAE 0.507 no conjunto de teste)**?

**Regras:**
1. Use os dados de `lecture 3 - data/anime_data_eda.csv`.
2. Use apenas atributos **pré-estreia** — nada de `favorites`, `rank`, `popularity`, `scored_by_members` ou `award_winning`.
3. Avalie no mesmo conjunto de teste: `train_test_split(..., test_size=0.2, random_state=42)`.
4. Não use o conjunto de teste para escolher o modelo (use validação cruzada no treino).

Algumas ideias: criar novos atributos (número de gêneros, combinações de gêneros), experimentar outros algoritmos, ou juntar os dados coletados na aula 7.

**Conseguiu?** Abra um *pull request* adicionando o seu resultado à tabela abaixo, com um link para o seu notebook.

| Nome | MAE no teste | Ideia principal | Notebook |
|---|---|---|---|
| *Referência (aula 5)* | 0.507 | Gradient Boosting com `GridSearchCV` | [aula 5](<lecture 5 - comparacao de modelos/comparacao_modelos.ipynb>) |

---

## 🤝 Contribuir

Encontrou um erro, uma explicação confusa ou quer sugerir uma aula? Veja o [guia de contribuição](CONTRIBUTING.md). Toda ajuda é bem-vinda — especialmente de quem está aprendendo!

## 📄 Licença

O código está sob a [Licença MIT](LICENSE) e o conteúdo didático sob [CC BY 4.0](LICENSE-CONTEUDO.md): pode usar, adaptar e partilhar livremente, desde que dê o crédito.
