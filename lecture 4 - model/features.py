"""Engenharia de atributos partilhada entre o treino (modelo.ipynb) e a app (app.py).

Manter esta lógica num único lugar garante que o modelo recebe, na hora da
inferência, exatamente as mesmas colunas (e na mesma ordem) que viu no treino.
"""

import numpy as np
import pandas as pd

# Gêneros e temas escolhidos na EDA (aula 3)
TOP_GENRES = [
    'mystery', 'suspense', 'sports', 'drama', 'slice_of_life', 'romance',
    'adventure', 'supernatural', 'gourmet', 'action', 'fantasy', 'comedy', 'sci-fi',
]
TOP_THEMES = [
    'theme_iyashikei', 'theme_childcare', 'theme_gag_humor', 'theme_organized_crime',
    'theme_adult_cast', 'theme_visual_arts', 'theme_love_status_quo', 'theme_love_polygon',
    'theme_performing_arts', 'theme_combat_sports', 'theme_urban_fantasy', 'theme_cgdct',
    'theme_team_sports', 'theme_otaku_culture', 'theme_showbiz', 'theme_historical',
    'theme_time_travel', 'theme_racing', 'theme_delinquents', 'theme_detective',
    'theme_medical', 'theme_military', 'theme_samurai', 'theme_school',
]

# Classificações etárias. A primeira ('G') é a categoria de referência:
# não recebe coluna própria (equivalente a pd.get_dummies(..., drop_first=True)).
RATINGS = ['G', 'PG', 'PG-13', 'R', 'R+', 'Rx']


def build_features(df: pd.DataFrame, use_favorites: bool = True) -> pd.DataFrame:
    """Transforma a tabela de animes na matriz X que o modelo usa.

    use_favorites=False cria o modelo "pré-estreia": sem `favorites`, que só
    existe depois de o anime ser lançado.
    """
    X = pd.DataFrame(index=df.index)

    # Log suaviza colunas com valores muito extremos (ex.: One Piece com 1000+ episódios)
    X['log_episodes'] = np.log1p(df['episodes'])
    if use_favorites:
        X['log_favorites'] = np.log1p(df['favorites'])

    for col in TOP_GENRES + TOP_THEMES:
        X[col] = df[col].astype(int)

    # Dummies do rating com uma lista fixa de categorias, para que a app
    # produza sempre as mesmas colunas, mesmo ao prever um único anime.
    for rating in RATINGS[1:]:
        X[f'rating_{rating}'] = (df['rating'] == rating).astype(int)

    return X
