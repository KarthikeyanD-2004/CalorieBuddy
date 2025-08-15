import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.linear_model import LinearRegression
import pickle

# Load dataset
df = pd.read_csv("food_calories.csv")

# Convert food names to numeric features
vectorizer = CountVectorizer()
X = vectorizer.fit_transform(df['Food'])

# Target calories
y = df['Calories']

# Train regression model
model = LinearRegression()
model.fit(X, y)

# Save model & vectorizer
pickle.dump(model, open("model.pkl", "wb"))
pickle.dump(vectorizer, open("vectorizer.pkl", "wb"))

print("✅ Model trained and saved!")
