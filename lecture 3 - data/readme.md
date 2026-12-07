# 🎬 Projeto de Curso: Preditor da Avaliação de Anime

Este projeto prático foi desenhado para ensinar o fluxo fundamental de Ciência de Dados. Construiremos um sistema que prevê a nota dos usuários (0.0 - 10.0) de um anime no MyAnimeList (MAL) utilizando dados atualizados de 2025.

---

Com este projeto você vai entender melhor como trabalhar com dados, como escolher um modelo com base nos seus dados, como preparar os dados para o modelo e, por fim, como apresentar um modelo ao usuário (inferência)!

---

## 🛤️ O Roteiro de Aprendizagem

Para manter o aprendizado focado e eficiente, dividiremos o trabalho em três etapas claras:

### 1. Limpeza de Dados 🧹
Dados brutos costumam ser "sujos". Começaremos com o dataset original do Kaggle e faremos o seguinte:
- **Tratamento de valores ausentes:** Identificar e tratar a falta de informação no dataset.
- **Conversão de dados:** Transformar colunas de texto em números que o computador consiga processar. Formatar colunas de dados num formato que o modelo consiga usar para aprender devidamente.
- **Filtragem:** Remover informação irrelevante do dataset.

**Notebook:** `limpeza_da_data.ipynb` (lê `top_anime_data.csv`, o dataset do [Kaggle](https://www.kaggle.com/datasets/wiltheman/anime-data-set-for-ml)).

**Objetivo:** Gerar o arquivo `anime_data_clean.csv`, "limpo" e pronto para a análise.

---

### 2. Análise Exploratória (EDA - Exploratory Data Analysis) 📊
Antes de aplicar matemática, precisamos entender os padrões visuais e estatísticos:
- **Análise de Correlação:** Será que o número de episódios realmente afeta a avaliação final?
- **Distribuição de Gêneros:** Quais categorias (Ação, Romance, Isekai) costumam ser mais bem avaliadas?
- **Visualização:** Criação de gráficos para validar nossas hipóteses sobre os dados.

**Notebook:** `eda_da_data.ipynb` → gera `anime_data_eda.csv`, usado na aula 4.

---

### 3. Modelagem com Regressão Linear 🤖 *(aula 4)*
Neste projeto, utilizaremos a Regressão Linear como nossa ferramenta principal por sua clareza e simplicidade.
- **Conceito:** Aprenderemos como o modelo encontra a relação matemática entre as características (gênero, episódios, rating) e a nota final.
- **Avaliação:** Usaremos o MAE (Erro Médio Absoluto) para medir, em média, quantos pontos o nosso "chute" erra em relação à nota real.
- **Prática:** Veremos como o Scikit-Learn executa o treinamento com poucas linhas de código.

---

## 📊 Métricas de Performance Esperadas
Ao final, seu modelo deverá atingir resultados próximos a estes:

- `MAE ≈ 0.44 pontos` — modelo completo (usa o número de favoritos)
- `MAE ≈ 0.55 pontos` — modelo pré-estreia (sem favoritos)

Veja na aula 4 por que esta diferença é uma lição importante sobre **vazamento de dados**.

---

## 🛠️ Tecnologias Utilizadas
- **Python:** Linguagem de programação.
- **Pandas & NumPy:** Ferramentas essenciais para manipulação e limpeza de tabelas.
- **Scikit-Learn:** Biblioteca principal para criação e avaliação do modelo de Regressão Linear.
- **Matplotlib & Seaborn:** Para a geração de gráficos e visualizações.
- **Streamlit:** Para criar a interface web interativa onde o usuário poderá testar o preditor.

---

## 📝 Pratique
Depois de rodar os dois notebooks, faça os [exercícios desta aula](exercicios.md).
