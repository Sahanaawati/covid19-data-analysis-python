import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("covid_19_clean_complete.csv")

# Display first 5 rows
print(df.head())

print(df.columns)
df['Date'] = pd.to_datetime(df['Date'])
print(df.dtypes)
# Global confirmed cases by date
global_trend = df.groupby('Date')['Confirmed'].sum()

print(global_trend.head())
# Plot global trend
plt.figure()

plt.plot(global_trend)

plt.title("Global COVID-19 Confirmed Cases Over Time")
plt.xlabel("Date")
plt.ylabel("Confirmed Cases")

plt.xticks(rotation=45)

plt.tight_layout()
plt.savefig("visuals/cases_trend.png")
plt.close()

# Top 10 countries by confirmed cases
top_countries = df.groupby('Country/Region')['Confirmed'].max().sort_values(ascending=False).head(10)

print(top_countries)
# Plot top countries
plt.figure()

top_countries.plot(kind='bar')

plt.title("Top 10 Countries by Confirmed COVID-19 Cases")
plt.xlabel("Country")
plt.ylabel("Confirmed Cases")

plt.xticks(rotation=45)

plt.tight_layout()
plt.savefig("visuals/top_countries.png")
plt.close()
# Calculate death rate
df['Death Rate'] = df['Deaths'] / df['Confirmed']

print(df[['Country/Region','Confirmed','Deaths','Death Rate']].head())
# Top 10 countries by death rate
death_rate_country = df.groupby('Country/Region')['Death Rate'].max().sort_values(ascending=False).head(10)

print(death_rate_country)

# Plot death rate by country
plt.figure()

death_rate_country.plot(kind='bar')

plt.title("Top 10 Countries by COVID-19 Death Rate")
plt.xlabel("Country")
plt.ylabel("Death Rate")

plt.xticks(rotation=45)

plt.tight_layout()
plt.savefig("visuals/death_rate.png")
plt.close()
# Correlation heatmap
plt.figure()

data = df[['Confirmed', 'Deaths', 'Recovered', 'Active']]

sns.heatmap(data.corr(), annot=True)

plt.title("COVID-19 Data Correlation Heatmap")

plt.tight_layout()
plt.savefig("visuals/heatmap.png")
plt.close()

# Calculate recovery rate
df['Recovery Rate'] = df['Recovered'] / df['Confirmed']

print(df[['Country/Region','Recovered','Confirmed','Recovery Rate']].head())
# Top 10 countries by recovery rate
recovery_rate_country = df.groupby('Country/Region')['Recovery Rate'].max().sort_values(ascending=False).head(10)

print(recovery_rate_country)
# Plot recovery rate by country
plt.figure()

recovery_rate_country.plot(kind='bar')

plt.title("Top 10 Countries by COVID-19 Recovery Rate")
plt.xlabel("Country")
plt.ylabel("Recovery Rate")

plt.xticks(rotation=45)

plt.tight_layout()
plt.savefig("visuals/recovery_rate.png")
plt.close()