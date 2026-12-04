import re

def clean_text(text):
    # Eliminamos saltos de línea, tabulaciones y espacio s seguidos por un único espacio
    texto_limpio = re.sub(r'\s+', ' ', str(text)).strip()
    return texto_limpio



def prepare_dataset(df):
    # Eliminamos los correos que no estén en inglés
    df_en = df[df['language'] == 'en'].copy()

    # Eliminamos los correos tengan body o queue vacíos
    df_en = df_en.dropna(subset = ['body', 'queue'])

    # Rellenamos vacíos de subject
    df_en['subject'] = df_en['subject'].fillna('')

    # Unimos el asunto y el cuerpo en una nueva columna llamada text, y aplicamos la función de limpieza.
    df_en['text'] = (df_en['subject'] + ' ' + df_en['body']).apply(clean_text)

    # Eliminamos duplicados sobre la nueva columna text
    df_en = df_en.drop_duplicates(subset=["text"])

    # Creamos un dataframe solo con las columnas de texto y tipo con el índice reiniciado
    df_clean = df_en[['text', 'queue']].reset_index(drop=True)

    return df_clean