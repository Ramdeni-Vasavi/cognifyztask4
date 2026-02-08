import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_csv("/Users/ramdenivasavi/Desktop/cognifyz/zomato.csv")

print("Dataset Loaded Successfully")

data = data[['Restaurant Name', 'City', 'Locality', 'Latitude', 'Longitude',
             'Aggregate rating', 'Price range', 'Cuisines']]

data.dropna(subset=['Latitude', 'Longitude'], inplace=True)
data['City'].fillna("Unknown", inplace=True)
data['Locality'].fillna("Unknown", inplace=True)

plt.figure(figsize=(8,6))
plt.scatter(data['Longitude'], data['Latitude'], alpha=0.4)
plt.xlabel("Longitude")
plt.ylabel("Latitude")
plt.title("Geographical Distribution of Restaurants")
plt.show()

city_count = data.groupby('City')['Restaurant Name'].count().sort_values(ascending=False)
print("\nTop Cities by Restaurant Count:")
print(city_count.head(10))

avg_rating_city = data.groupby('City')['Aggregate rating'].mean().sort_values(ascending=False)
print("\nAverage Rating by City:")
print(avg_rating_city.head(10))

avg_price_city = data.groupby('City')['Price range'].mean().sort_values(ascending=False)
print("\nAverage Price Range by City:")
print(avg_price_city.head(10))

locality_count = data.groupby('Locality')['Restaurant Name'].count().sort_values(ascending=False)
print("\nTop Localities by Restaurant Count:")
print(locality_count.head(10))

print("\nInsights:")
print("- Certain cities and localities have a high concentration of restaurants.")
print("- Some cities show higher average ratings.")
print("- Price range varies across locations.")
