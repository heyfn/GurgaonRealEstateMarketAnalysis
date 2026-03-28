import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("gurgaon_real_estate.csv")
#df.head()

#df.shape
#df.info()

df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")

df["price"] = df["price"].astype(str).str.replace(",", "").astype(int)
df["area"] = df["area"].astype(str).str.replace(",", "").astype(int)
df["rate_per_sqft"] = df["rate_per_sqft"].astype(str).str.replace(",", "").astype(int)

df["status"] = df["status"].str.strip().str.lower()
df["rera_approval"] = df["rera_approval"].str.strip().str.lower()
df["flat_type"] = df["flat_type"].str.strip().str.lower()

df = df.drop_duplicates()

#Question 1: Which is the costliest flat?
print("\n QUESTION 1")
print(df.loc[df["price"].idxmax()])

#Question 2: Which locality has the highest average price?
print("\n QUESTION 2")
print(df.groupby("locality")["price"].mean().sort_values(ascending=False))

#Question 3: Which locality has the highest rate per square foot?
print("\n QUESTION 3")
print(df.groupby("locality")["rate_per_sqft"].mean().sort_values(ascending=False))

#Question 4: Ready-to-move vs Under-construction pricing
print("\n QUESTION 4")
print(df.groupby("status")["price"].median())

#Question 5: Does RERA approval affect pricing?
print("\n QUESTION 5")
print(df.groupby("rera_approval")["price"].median())

#Question 6: How does area impact price?
print("\n QUESTION 6")
sns.scatterplot(x="area", y="price", data=df)
plt.title("QUESTION 6")
plt.show()

#Question 7: Which BHK configuration is most expensive?
print("\n QUESTION 7")
print(df.groupby("bhk_count")["price"].mean())

#Question 8: Which property type is the costliest?
print("\n QUESTION 8")
print(df.groupby("flat_type")["price"].mean())

#Question 9: Do certain builders price higher?
print("\n QUESTION 9")
print(df.groupby("company_name")["price"].mean().sort_values(ascending=False))

#Question 10: Are larger homes more expensive per sqft?
print("\n QUESTION 10")
sns.scatterplot(x="area", y="rate_per_sqft", data=df)
plt.title("QUESTION 10")
plt.show()

