import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("zomato.csv")
df.shape

df.shape

df.columns

df.info()

df.isnull().sum()

df = df.dropna()

df.duplicated().sum()

df = df.drop_duplicates()

df['online_order'].value_counts()

df['rest_type'].value_counts().head(10)


df['location'].value_counts().head(10)

df['rate'] = df['rate'].astype(str)
df['rate'] = df['rate'].apply(lambda x: x.split('/')[0])
df['rate'] = pd.to_numeric(df['rate'], errors='coerce')

df['rate'].describe()

df['approx_cost(for two people)'] = (
    df['approx_cost(for two people)']
    .astype(str)
    .str.replace(',', '')
    .astype(float)
)

df['approx_cost(for two people)'].describe()

df.groupby('online_order')['rate'].mean()

df.groupby('location')['rate'].mean().sort_values(ascending=False).head(10)

df['rate'] = df['rate'].astype(str)

df['rate'] = df['rate'].apply(lambda x: x.split('/')[0] if '/' in x else None)

df['rate'] = pd.to_numeric(df['rate'])

df = df.dropna(subset=['rate'])

df['rate'].mean()

df.groupby('online_order')['rate'].mean()

df.groupby('rest_type')['rate'].mean().sort_values(ascending=False).head(10)

df['approx_cost(for two people)'] = df['approx_cost(for two people)'].astype(str)
df['approx_cost(for two people)'] = df['approx_cost(for two people)'].str.replace(',', '')
df['approx_cost(for two people)'] = pd.to_numeric(df['approx_cost(for two people)'])

df.groupby('approx_cost(for two people)')['rate'].mean().head()

df.groupby('location')['rate'].mean().sort_values(ascending=False).head(10)

df['location'].value_counts().head(10)

import matplotlib.pyplot as plt

df['online_order'].value_counts().plot(kind='bar')
plt.title('Online vs Offline Restaurants')
plt.show()

df['online_order'].unique()
df.groupby('rest_type')['approx_cost(for two people)'].mean().sort_values()

df.shape
