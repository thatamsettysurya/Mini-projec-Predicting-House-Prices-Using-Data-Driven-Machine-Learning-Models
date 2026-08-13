import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import OneHotEncoder

# 1️⃣ Load Dataset
df = pd.read_csv("data/AmesHousing.csv")

print("Dataset loaded successfully!")
print("Shape:", df.shape)

# 2️⃣ Create PropertyAge
df["PropertyAge"] = df["Yr Sold"] - df["Year Built"]

# 3️⃣ Select Final Features
selected_features = [
    "Neighborhood",
    "Gr Liv Area",
    "Lot Area",
    "Bedroom AbvGr",
    "Full Bath",
    "Overall Qual",
    "Functional",
    "Bsmt Qual",
    "Garage Cars",
    "Fireplaces",
    "Total Bsmt SF",
    "PropertyAge",
    "SalePrice",
]

df = df[selected_features]

print("Selected features applied.")
print(df.head())

# 4️⃣ Handle Missing Values
df["Bsmt Qual"].fillna("None", inplace=True)
df["Functional"].fillna("Typ", inplace=True)
df["Garage Cars"].fillna(0, inplace=True)
df["Total Bsmt SF"].fillna(0, inplace=True)

print("Missing values handled.")

# 5️⃣ Encode Categorical Features
categorical_cols = ["Neighborhood", "Bsmt Qual", "Functional"]

df = pd.get_dummies(df, columns=categorical_cols, drop_first=True)

print("Categorical encoding completed.")

# 6️⃣ Split Train/Test
X = df.drop("SalePrice", axis=1)
y = df["SalePrice"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

print("Train-Test split completed.")
print("Training shape:", X_train.shape)
print("Testing shape:", X_test.shape)

# Save processed dataset (optional but good practice)
X_train.to_csv("data/X_train.csv", index=False)
X_test.to_csv("data/X_test.csv", index=False)
y_train.to_csv("data/y_train.csv", index=False)
y_test.to_csv("data/y_test.csv", index=False)

print("Preprocessing completed successfully!")

