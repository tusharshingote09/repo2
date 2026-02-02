import pandas as pd

reviews = pd.read_csv("C:\\Users\\Downloads\\winemag-data-130k-v2.csv", index_col=0)
pd.set_option("display.max_rows", 5)

print(reviews.groupby('points').points.count())
print(reviews.groupby('points').price.min())

print(reviews.groupby('winery')['title'].first())

idx = reviews.groupby(['country', 'province'])['points'].idxmax()
print(reviews.loc[idx])

print(reviews.groupby('country')['price'].agg(['size', 'min', 'max']))

countries_reviewed = reviews.groupby(['country', 'province']).description.agg(['size'])
countries_reviewed = countries_reviewed.reset_index()

print(countries_reviewed.sort_values(by='size'))
print(countries_reviewed.sort_values(by='size', ascending=False))
print(countries_reviewed.sort_index())
print(countries_reviewed.sort_values(by=['country', 'size']))
