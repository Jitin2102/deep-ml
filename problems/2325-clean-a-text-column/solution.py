import pandas as pd

def clean_products(df, keyword):
    parts = df['label'].str.split(':', n=1, expand=True)
    out = pd.DataFrame({
        'sku': df['sku'],
        'category': parts[0].str.strip().str.lower(),
        'name': parts[1].str.replace('_', ' ', regex=False).str.strip().str.title()
    })
    return out[out['name'].str.contains(keyword, case=False, regex=False)]
