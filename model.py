import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
import pickle

# Load dataset
df = pd.read_csv("House Price Prediction Dataset.csv")

# -------- CLEAN DATA --------
df = df.dropna()

# -------- ENCODE CATEGORICAL COLUMNS --------
le_location = LabelEncoder()
le_condition = LabelEncoder()
le_garage = LabelEncoder()

df["Location_enc"] = le_location.fit_transform(df["Location"])
df["Condition_enc"] = le_condition.fit_transform(df["Condition"])
df["Garage_enc"] = le_garage.fit_transform(df["Garage"])

# -------- SELECT FEATURES --------
# Price is in USD (50,000 to 1,000,000 range)
X = df[["Area", "Bedrooms", "Bathrooms", "Floors", "YearBuilt", "Location_enc", "Condition_enc", "Garage_enc"]]
y = df["Price"]  # Keep as USD — display in app as needed

# -------- TRAIN / TEST SPLIT --------
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# -------- TRAIN MODEL --------
model = RandomForestRegressor(n_estimators=200, random_state=42, n_jobs=-1)
model.fit(X_train, y_train)

score = model.score(X_test, y_test)
print(f"R² Score on test set: {score:.4f}")

# -------- SAVE MODEL + ENCODERS --------
pickle.dump(model, open("model.pkl", "wb"))
pickle.dump(le_location, open("le_location.pkl", "wb"))
pickle.dump(le_condition, open("le_condition.pkl", "wb"))
pickle.dump(le_garage, open("le_garage.pkl", "wb"))

print("✅ Model trained and saved successfully!")
print(f"Price range in dataset: ${df['Price'].min():,.0f} – ${df['Price'].max():,.0f}")
print(f"Locations: {list(le_location.classes_)}")
print(f"Conditions: {list(le_condition.classes_)}")
print(f"Garage: {list(le_garage.classes_)}")