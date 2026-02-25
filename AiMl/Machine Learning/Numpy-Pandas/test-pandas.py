import pandas as py

df = py.DataFrame({
    "name": ["Bash", "Bashar", "Shahroor"],
    "age": [100, 400, 20000],
    "country": ["Aus", "KW", "Spain"]
})

print(df)

mask = df["name"].str.contains("Bash", na=False) #na=False avoids empty strings
print(mask)
over1000 = df["age"] > 100
print(df[over1000])