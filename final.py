import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("population.csv", skiprows=4)
df.columns = df.columns.str.strip()

year = df.columns[-2]

df[year] = pd.to_numeric(df[year], errors='coerce')

# REMOVE aggregates properly
df_countries = df[
    (~df['Country Name'].str.contains('income|World|Asia|Europe|Africa|America|dividend|IDA|IBRD', case=False, na=False))
]

df_countries = df_countries.dropna(subset=[year])

# TOP 10 COUNTRIES
top10 = df_countries.sort_values(by=year, ascending=False).head(10)
print(top10['Country Name'])
plt.figure(figsize=(12,6))
plt.bar(top10['Country Name'], top10[year])
plt.xticks(rotation=45, ha='right')
plt.title(f'Top 10 Most Populated Countries ({year})')
plt.xlabel('Country')
plt.ylabel('Population')
plt.tight_layout()
plt.savefig("barchart.png")
plt.show()

# HISTOGRAM
plt.figure(figsize=(12,6))
plt.hist(df_countries[year], bins=30)
plt.title(f'Population Distribution Across Countries ({year})')
plt.xlabel('Population')
plt.ylabel('Number of Countries')
plt.tight_layout()
plt.savefig("barchart.png")
plt.show()

print("SUCCESSFULLY COMPLETED.....")
