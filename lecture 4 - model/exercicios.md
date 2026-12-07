# 📝 Exercícios — Aula 4: Treinar, Avaliar e Salvar o Modelo

> Rode estes exercícios no notebook da aula (`modelo.ipynb`), **depois de rodar todas as células**.

---

### Exercício 1 — Os temas ajudam?

Treine o modelo **pré-estreia** sem as colunas de **temas** (as que começam com `theme_`). O MAE piora muito?

<details>
<summary>Ver solução</summary>

```python
sem_temas = [c for c in X_pre.columns if not c.startswith('theme_')]

Xs_train, Xs_test = Xp_train[sem_temas], Xp_test[sem_temas]
modelo_sem_temas = LinearRegression().fit(Xs_train, yp_train)
mae_sem_temas = mean_absolute_error(yp_test, modelo_sem_temas.predict(Xs_test))

print(f"Pré-estreia com temas: MAE = {mae_pre:.3f}")
print(f"Pré-estreia sem temas: MAE = {mae_sem_temas:.3f}")
```

</details>

---

### Exercício 2 — Preveja o seu anime

Use o modelo **pré-estreia** salvo em `anime_linear_model.pkl` para prever a nota de um anime imaginário: 24 episódios, rating `PG-13`, gêneros *action* e *fantasy*, tema *school*.

*Dica:* monte uma tabela de **uma linha** com todas as colunas que `build_features` espera (como a `app.py` faz).

<details>
<summary>Ver solução</summary>

```python
import pickle
from features import TOP_GENRES, TOP_THEMES, build_features

with open('anime_linear_model.pkl', 'rb') as arquivo:
    pre = pickle.load(arquivo)['pre_release']

meu_anime = {'episodes': 24, 'favorites': 0, 'rating': 'PG-13'}
meu_anime.update({g: int(g in ['action', 'fantasy']) for g in TOP_GENRES})
meu_anime.update({t: int(t in ['theme_school']) for t in TOP_THEMES})

X_meu = build_features(pd.DataFrame([meu_anime]), use_favorites=False)[pre['columns']]
print(f"Nota prevista: {pre['model'].predict(X_meu)[0]:.2f}")
```

</details>

---

### Exercício 3 — Caçando vazamentos

Olhe para as colunas de `df`. Além de `favorites`, quais outras colunas **não** deveriam ser usadas para prever a nota antes da estreia? Por quê?

<details>
<summary>Ver solução</summary>

```python
print(df.columns[:10].tolist())
```

- **`rank`** — é a posição do anime no ranking **por nota**. É calculado a partir da própria resposta!
- **`popularity`** e **`scored_by_members`** — número de pessoas que viram/avaliaram; só existem depois da estreia.
- **`status`** — se o anime ainda está em exibição; não se aplica a um anime que nem estreou.
- **`award_winning`** — prêmios são dados depois do sucesso (veremos na aula 5).

</details>
