# 📝 Exercícios — Aula 6: Classificação

> Rode estes exercícios no notebook da aula (`classificacao.ipynb`), **depois de rodar todas as células**.

---

### Exercício 1 — Um limiar mais exigente

Mude a definição de "nota alta" para `score ≥ 8.0`. Que percentagem dos animes passa a ser "nota alta"? Treine a Regressão Logística balanceada de novo: o AUC muda?

<details>
<summary>Ver solução</summary>

```python
y8 = (df['score'] >= 8.0).astype(int)
print(f"Nota ≥ 8.0: {y8.mean():.1%} dos animes")

X8_train, X8_test, y8_train, y8_test = train_test_split(X, y8, test_size=0.2, random_state=42, stratify=y8)
modelo8 = make_pipeline(preprocessamento, StandardScaler(),
                        LogisticRegression(max_iter=1000, class_weight='balanced')).fit(X8_train, y8_train)
print(f"AUC: {roc_auc_score(y8_test, modelo8.predict_proba(X8_test)[:, 1]):.3f}")
```

Com só ~7% de positivos, as classes ficam ainda mais desbalanceadas — e a armadilha da acurácia fica ainda pior.

</details>

---

### Exercício 2 — Escolher o limiar

Um estúdio quer encontrar **pelo menos 60%** dos animes de nota alta (recall ≥ 0.6). Usando as `probabilidades` da Regressão Logística, qual é o **maior limiar** que garante isso? Qual a precisão nesse limiar?

<details>
<summary>Ver solução</summary>

```python
limiares = np.arange(0.05, 0.95, 0.01)
validos = [t for t in limiares if recall_score(y_test, (probabilidades >= t).astype(int)) >= 0.6]
melhor_t = max(validos)
pred_t = (probabilidades >= melhor_t).astype(int)

print(f"Limiar: {melhor_t:.2f} | Recall: {recall_score(y_test, pred_t):.2f} | Precisão: {precision_score(y_test, pred_t):.2f}")
```

Quanto mais alto o limiar, maior a precisão — por isso escolhemos o **maior** que ainda cumpre a exigência de recall.

</details>

---

### Exercício 3 — A matriz da floresta

Mostre a matriz de confusão e o `classification_report` da **Random Forest** (`floresta`). Compare o recall da classe "nota alta" com o da Regressão Logística balanceada.

<details>
<summary>Ver solução</summary>

```python
pred_floresta = floresta.predict(X_test)
ConfusionMatrixDisplay.from_predictions(y_test, pred_floresta, display_labels=['não', 'nota alta'], cmap='Greens')
plt.title('Matriz de Confusão — Random Forest')
plt.show()
print(classification_report(y_test, pred_floresta, target_names=['não', 'nota alta']))
```

</details>

---

### Exercício 4 — Pergunta para pensar

Um teste médico identifica uma doença grave. O que é pior: um **falso positivo** (dizer que a pessoa está doente quando não está) ou um **falso negativo** (dizer que está saudável quando está doente)? Que métrica você tentaria maximizar?

<details>
<summary>Ver solução</summary>

Normalmente o **falso negativo** é muito pior: a pessoa doente vai para casa sem tratamento. Por isso, em testes de triagem, procura-se um **recall alto** (encontrar quase todos os doentes), aceitando mais falsos positivos — que depois são esclarecidos com exames adicionais.

Não existe uma métrica "certa" para todos os problemas: depende do **custo de cada tipo de erro**.

</details>
