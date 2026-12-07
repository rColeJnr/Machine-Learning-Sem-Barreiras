# 📝 Exercícios — Aula 3: Análise de Dados

> Rode estes exercícios no notebook de EDA (`eda_da_data.ipynb`), **depois de rodar todas as células**: as soluções usam a tabela `df_clean`.

---

### Exercício 1 — Os gêneros mais comuns

Quais são os **5 gêneros mais frequentes** no dataset? Use a lista `genre_columns` criada no notebook.

*Dica:* como as colunas de gênero são 0/1, a soma de cada coluna é o número de animes daquele gênero.

<details>
<summary>Ver solução</summary>

```python
contagem = df_clean[genre_columns].sum().sort_values(ascending=False)
print(contagem.head(5))
```

</details>

---

### Exercício 2 — Séries longas são mais bem avaliadas?

Crie uma coluna `longo` que vale `True` quando o anime tem **mais de 26 episódios**. Compare a nota média dos animes longos e curtos. E quantos animes há em cada grupo?

<details>
<summary>Ver solução</summary>

```python
df_clean['longo'] = df_clean['episodes'] > 26
print(df_clean.groupby('longo')['score'].agg(['mean', 'count']).round(2))
df_clean = df_clean.drop(columns='longo')  # remover para não alterar o CSV salvo depois
```

As séries longas têm, em média, notas um pouco mais altas — mas lembre-se do **viés de sobrevivência** discutido no resumo da EDA: só séries de sucesso chegam a ter tantos episódios.

</details>

---

### Exercício 3 — Classificação etária

Que percentagem dos animes tem cada `rating`? E qual rating tem a **maior nota média**?

<details>
<summary>Ver solução</summary>

```python
print((df_clean['rating'].value_counts(normalize=True) * 100).round(1))
print()
print(df_clean.groupby('rating')['score'].mean().sort_values(ascending=False).round(2))
```

</details>

---

### Exercício 4 — Pergunta para pensar

No notebook de limpeza, removemos as linhas sem `score` em vez de preenchê-las com a média. Mas preenchemos `rank` com a média. Por que tratar estas duas colunas de forma diferente?

<details>
<summary>Ver solução</summary>

`score` é o **alvo**: é o que queremos que o modelo aprenda. Se preenchêssemos notas em falta com a média, estaríamos ensinando o modelo com respostas **inventadas**.

`rank` é só uma coluna auxiliar. Preenchê-la com a média é uma solução simples para não perder linhas. (E, como vimos na aula 4, `rank` nem deveria ser usado para prever a nota: ele é calculado **a partir** da nota — vazamento de dados!)

</details>
