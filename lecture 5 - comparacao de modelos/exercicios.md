# 📝 Exercícios — Aula 5: Comparando Modelos

> Rode estes exercícios no notebook da aula (`comparacao_modelos.ipynb`), **depois de rodar todas as células**.

---

### Exercício 1 — Veja um vazamento acontecer

Recoloque o gênero `award_winning` nos atributos e meça o MAE do Gradient Boosting com validação cruzada. O modelo "melhora"? Essa melhoria é real?

<details>
<summary>Ver solução</summary>

```python
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import FunctionTransformer, OneHotEncoder

colunas_com_premio = ['episodes', 'rating'] + GENEROS + ['award_winning'] + TEMAS
prep_premio = ColumnTransformer([
    ('log_episodios', FunctionTransformer(np.log1p), ['episodes']),
    ('rating', OneHotEncoder(handle_unknown='ignore'), ['rating']),
    ('binarios', 'passthrough', GENEROS + ['award_winning'] + TEMAS),
])
Xtr_premio = df.loc[X_train.index, colunas_com_premio]

mae_premio = -cross_val_score(make_pipeline(prep_premio, HistGradientBoostingRegressor(random_state=42)),
                              Xtr_premio, y_train, cv=cv, scoring='neg_mean_absolute_error').mean()
print(f"Sem award_winning: {avaliar(HistGradientBoostingRegressor(random_state=42))[0]:.3f}")
print(f"Com award_winning: {mae_premio:.3f}")
```

O MAE fica um pouco menor, mas a melhoria é **falsa**: para um anime que ainda não estreou, nunca saberíamos se ele vai ganhar prêmios.

</details>

---

### Exercício 2 — Um novo candidato: KNN

O **K-Nearest Neighbors** (`KNeighborsRegressor`) prevê a nota de um anime como a média das notas dos `k` animes **mais parecidos** com ele. Avalie-o com `n_neighbors=25` usando a função `avaliar`. Onde ele fica na tabela?

<details>
<summary>Ver solução</summary>

```python
from sklearn.neighbors import KNeighborsRegressor

media, desvio = avaliar(KNeighborsRegressor(n_neighbors=25))
print(f"KNN (k=25): MAE = {media:.3f} ± {desvio:.3f}")
```

</details>

---

### Exercício 3 — Ajuste a Random Forest

Use `GridSearchCV` para testar `min_samples_leaf` em `[3, 10]` e `max_features` em `['sqrt', 1.0]` numa Random Forest com 100 árvores. Use `cv=3` para ser mais rápido. Ela bate o Gradient Boosting ajustado?

<details>
<summary>Ver solução</summary>

```python
busca_rf = GridSearchCV(
    make_pipeline(preprocessamento, RandomForestRegressor(n_estimators=100, n_jobs=-1, random_state=42)),
    param_grid={
        'randomforestregressor__min_samples_leaf': [3, 10],
        'randomforestregressor__max_features': ['sqrt', 1.0],
    },
    cv=3, scoring='neg_mean_absolute_error',
)
busca_rf.fit(X_train, y_train)
print(f"Random Forest ajustada: MAE = {-busca_rf.best_score_:.3f} com {busca_rf.best_params_}")
print(f"Gradient Boosting ajustado: MAE = {-busca.best_score_:.3f}")
```

</details>
