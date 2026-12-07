# 📝 Exercícios — Aula 2: Regressão

> Rode estes exercícios no notebook da aula (`notebook.ipynb`), **depois de rodar todas as células**: as soluções usam as variáveis `X`, `y`, `X_train`, etc.

---

### Exercício 1 — Só a renda

A primeira coluna de `X` é a **renda média** do bairro (`MedInc`). Treine um modelo usando **apenas** essa coluna e compare o R² com o do modelo que usa as 8 colunas. A renda sozinha explica muito?

*Dica:* `X_train[:, [0]]` seleciona só a primeira coluna (mantendo o formato de tabela).

<details>
<summary>Ver solução</summary>

```python
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score

modelo_renda = LinearRegression().fit(X_train[:, [0]], y_train)
r2_renda = r2_score(y_test, modelo_renda.predict(X_test[:, [0]]))

print(f"R² só com a renda:     {r2_renda:.3f}")
print(f"R² com as 8 colunas:   {r2_score(y_test, model.predict(X_test)):.3f}")
```

Só a renda já explica quase metade da variação dos preços (R² ≈ 0.46)! As outras 7 colunas juntas acrescentam cerca de 0.12.

</details>

---

### Exercício 2 — A divisão muda o resultado?

Treine o modelo de novo com `random_state=0`, `1` e `2` na função `train_test_split`. O MSE muda? Por quê?

<details>
<summary>Ver solução</summary>

```python
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error

for semente in [0, 1, 2]:
    Xa, Xb, ya, yb = train_test_split(X, y, test_size=0.2, random_state=semente)
    m = LinearRegression().fit(Xa, ya)
    print(f"random_state={semente}: MSE = {mean_squared_error(yb, m.predict(Xb)):.3f}")
```

O MSE muda um pouco porque cada divisão coloca casas **diferentes** no teste. Por isso um único resultado pode ter "sorte" ou "azar". Na **aula 5** vamos aprender a **validação cruzada**, que resolve isso.

</details>

---

### Exercício 3 — Previsões impossíveis

Quantas previsões do modelo são **negativas** (um preço de casa negativo não faz sentido!)? Qual é a menor previsão?

<details>
<summary>Ver solução</summary>

```python
negativas = (y_pred < 0).sum()
print(f"Previsões negativas: {negativas} | Menor previsão: {y_pred.min():.2f}")
```

A Regressão Linear não sabe que preços não podem ser negativos: ela só traça uma reta. É uma das limitações deste modelo — na prática podemos "cortar" as previsões (ex.: `np.clip(y_pred, 0, None)`) ou usar outros modelos.

</details>
