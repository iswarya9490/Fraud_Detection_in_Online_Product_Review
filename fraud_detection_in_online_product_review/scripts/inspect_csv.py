import pandas as pd
import os

path = os.path.join(os.getcwd(), 'product_reviews.csv')
df = pd.read_csv(path)
print('rows', len(df))
print('columns', df.columns.tolist())
print('head:', df.head(5).to_dict(orient='records'))
print('overall unique values:', sorted(df['overall'].unique())[:10])
print('example words:', df['reviewText'].dropna().astype(str).head(5).tolist())
