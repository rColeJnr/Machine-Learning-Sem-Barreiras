# 🤝 Como Contribuir

Obrigado pelo interesse em melhorar o **Machine Learning Sem Barreiras**! Todo tipo de ajuda é bem-vinda: corrigir um erro de digitação, melhorar uma explicação, adicionar um exercício ou propor uma aula nova.

## Princípios do curso

- **Tudo em português.** Textos, comentários no código, títulos de gráficos e mensagens. Termos técnicos em inglês (ex.: *overfitting*) podem aparecer, mas sempre explicados em português.
- **Para iniciantes.** Prefira código simples e explicado passo a passo a código "esperto".
- **Explique o porquê**, não só o como.
- **Funciona no Colab.** Notebooks que leem arquivos do repositório devem usar a função `obter(...)` da célula de configuração, para funcionarem também no Google Colab.

## Fluxo de trabalho

1. Faça um *fork* do repositório e crie um *branch* para a sua mudança.
2. Instale as dependências: `pip install -r requirements.txt pytest nbmake`
3. Faça as alterações e **rode os notebooks que mudou do início ao fim** (no Jupyter: *Kernel → Restart & Run All*). Faça commit dos notebooks **com as saídas**, para que os alunos as vejam no GitHub.
4. Abra um *pull request* explicando o que mudou e por quê.

## Testes automáticos (CI)

A cada *push* e *pull request*, o GitHub Actions ([`.github/workflows/notebooks.yml`](.github/workflows/notebooks.yml)):
1. roda os notebooks das aulas 1 a 6 (a aula 7 fica de fora porque depende de uma API externa);
2. verifica se os CSVs gerados pela aula 3 são **iguais** aos commitados;
3. testa a app Streamlit da aula 4 (`tests/`).

Para rodar o mesmo localmente, a partir da raiz do repositório:

```bash
pytest --nbmake "lecture 3 - data/limpeza_da_data.ipynb" "lecture 3 - data/eda_da_data.ipynb" "lecture 4 - model/modelo.ipynb"
pytest tests/
```

## Regenerar os dados

Os arquivos `anime_data_clean.csv` e `anime_data_eda.csv` são gerados pelos notebooks da aula 3. Se mudar a limpeza ou a EDA, rode **os dois notebooks por ordem** (primeiro `limpeza_da_data.ipynb`, depois `eda_da_data.ipynb`) e faça commit dos CSVs atualizados — senão o CI vai falhar.

## Exercícios

Cada aula tem um `exercicios.md`. As soluções ficam dentro de `<details>` e assumem que o aluno já rodou todas as células do notebook da aula. Teste as suas soluções antes de enviar!
