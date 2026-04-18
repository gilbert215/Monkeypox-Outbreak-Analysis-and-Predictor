import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load the data
df = pd.read_excel(r'C:\Users\HP\Desktop\hanga hubs\data science\class project\monkeypox\scrapped data\rest_world.xlsx')
df['date'] = pd.to_datetime(df['date'])  # Convert date to datetime

# Set the style for all plots using seaborn
sns.set_style("whitegrid")

# 1. Time series of total cases for top 5 countries
top_5_countries = df.groupby('location')['total_cases'].max().nlargest(5).index
plt.figure(figsize=(12, 6))
for country in top_5_countries:
    country_data = df[df['location'] == country].sort_values('date')
    plt.plot(country_data['date'], country_data['total_cases'], label=country)
plt.title('Total Monkeypox Cases Over Time (Top 5 Countries)')
plt.xlabel('Date')
plt.ylabel('Total Cases')
plt.legend()
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# 2. Bar plot of total cases per million for top 10 countries
top_10_countries = df.groupby('location')['total_cases_per_million'].max().nlargest(10)
plt.figure(figsize=(12, 6))
sns.barplot(x=top_10_countries.index, y=top_10_countries.values)
plt.title('Total Monkeypox Cases per Million Country population (Top 10 Countries)')
plt.xlabel('Country')
plt.ylabel('Total Cases per Million')
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# 3. Heatmap of correlation between different metrics
correlation_columns = ['total_cases', 'total_deaths', 'new_cases', 'new_deaths', 
                       'new_cases_smoothed', 'new_deaths_smoothed', 'new_cases_per_million', 
                       'total_cases_per_million', 'new_deaths_per_million', 'total_deaths_per_million']
correlation_matrix = df[correlation_columns].corr()
plt.figure(figsize=(12, 10))
sns.heatmap(correlation_matrix, annot=True, cmap='coolwarm', linewidths=0.5)
plt.title('Correlation Heatmap of Monkeypox Metrics')
plt.tight_layout()
plt.show()

# 4. Scatter plot of total cases vs total deaths
plt.figure(figsize=(10, 6))
sns.scatterplot(data=df, x='total_cases', y='total_deaths', hue='location')
plt.title('Total Monkeypox Cases vs Total Deaths')
plt.xlabel('Total Cases')
plt.ylabel('Total Deaths')
plt.legend(bbox_to_anchor=(1.05, 1), loc='upper left')
plt.tight_layout()
plt.show()

#               Proportion of Total Cases by Location

# Grouping and summing the data
location_data = df.groupby('location')['total_cases'].sum()

# Calculate percentages
total_cases = location_data.sum()
percentages = (location_data / total_cases) * 100

# Function to display labels only if percentage > 2%
def autopct_func(pct):
    return ('%1.1f%%' % pct) if pct > 2 else ''

# Filter labels
labels = [location if pct > 2 else '' for location, pct in zip(location_data.index, percentages)]

# Plotting the pie chart
plt.figure(figsize=(10, 10))
plt.pie(location_data, labels=labels, autopct=autopct_func, startangle=140)
plt.title('Proportion of Total Cases by Location')
plt.show()
