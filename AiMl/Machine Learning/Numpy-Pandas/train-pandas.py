import pandas as pd
print("\nCREATE A DATAFRAME\n")
df = pd.DataFrame({
    "name": ["Bashar", "Hind", "Shahroor", "Abdelhalim"],
    "age": [28, 29, 8, 8],
    "score": [100,100,0,0]
})

print(df)
print("shape:", df.shape)
print("columns:", df.columns)

print("\nMASKING\n")
mask = df["age"] >= 18
print("mask age>18:\n", mask)
adults = df[mask]
print("adults conditions age>18:\n", adults)