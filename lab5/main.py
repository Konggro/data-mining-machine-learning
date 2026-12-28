import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns


# CSV файлыг унших (одоо байгаа хавтас нь lab5 гэж үзье)
df = pd.read_csv("autompg.csv")

# Эхний 5 мөрийг хэвлэх
print(df.head())
print("\nӨгөгдлийн төрлүүд:")
print(df.dtypes)   

df =df.replace("?", np.nan)
print('\ndutuu utga:')
for col in df.columns:
    print('t%s: %d' % (col, df[col].isnull().sum()))

# horsepower-ийг тоон төрөл рүү хөрвүүлээд NaN-уудыг median-оор нөхнө
df["horsepower"] = pd.to_numeric(df["horsepower"], errors="coerce")

df["horsepower"] = df["horsepower"].fillna(df["horsepower"].median())

print("\nСолисны дараах утга:")
for col in df.columns:
    print('t%s: %d' % (col, df[col].isnull().sum()))


df2 = df.copy()

# Асуудлын шийдэлд хэрэггүй баганыг устгах жишээ (машины нэр)
df2 = df2.drop(columns=["name"])
print("\nБаганууд (хасалтын дараа):")
print(df2.columns)

# Жинг kg-р илэрхийлсэн шинэ талбар (1 pound = 0.4535924 kg)
weight_kg = (df2["weight"] * 0.4535924).astype(int)

# Шинэ баганыг DataFrame-д insert() ашиглан нэмэх (жишээ нь 3-р индекс дээр)
df2.insert(3, "weight_kg", weight_kg)

print("\nШинэ баганууд:")
print(df2[["weight_kg"]].head())



# Зөвхөн тоон багануудыг сонгоно
numeric_cols = ["mpg", "cylinders", "displacement", "horsepower",
                "weight", "acceleration", "year", "origin","weight_kg"]
corr_matrix = df2[numeric_cols].corr()
print("\nКорреляцийн матриц:")
print(corr_matrix)


# Heatmap дүрслэл
plt.figure(figsize=(8, 6))
sns.heatmap(corr_matrix, annot=True, cmap="coolwarm", fmt=".2f")
plt.title("Autompg атрибутуудын корреляцийн матриц")
plt.tight_layout()
plt.savefig("autompg_corr_heatmap.png")
plt.close()



df_norm = df2.copy()
for col in numeric_cols:
    mean = df2[col].mean()
    std = df2[col].std()
    df_norm[col] = (df2[col] - mean) / std

print("\nНормчилсон утгуудын эхний 5 мөр:")
print(df_norm[numeric_cols].head())



plt.figure(figsize=(12, 8))
df_norm[numeric_cols].boxplot()
plt.title("Autompg тоон атрибутуудын boxplot (outlier-уудын харагдац)")
plt.xticks(rotation=45)
plt.tight_layout()


plt.savefig("autompg_boxplots.png")
plt.close()

df_clean = df_norm.copy()
for col in numeric_cols:
    Q1 = df_clean[col].quantile(0.25)
    Q3 = df_clean[col].quantile(0.75)
    IQR = Q3 - Q1
    lower = Q1 - 1.5 * IQR
    upper = Q3 + 1.5 * IQR

    
    df_clean = df_clean[(df_clean[col] >= lower) & (df_clean[col] <= upper)]




print("\nЭхний мөрийн тоо:", len(df2))
print("Цэвэрлэсний дараах мөрийн тоо:", len(df_clean))


from sklearn.decomposition import PCA

# PCA-д ашиглах тоон баганууд (df_clean дээр – outlier-гүй дата)
pca_features = ["mpg", "cylinders", "displacement", "horsepower",
                "weight", "weight_kg", "acceleration", "year", "origin"]

X = df_clean[pca_features]



# 2 хэмжээст PCA
pca = PCA(n_components=2)
X_pca = pca.fit_transform(X)




# PCA үр дүнгээ DataFrame болгож хадгалах
pca_df = pd.DataFrame(X_pca, columns=["PC1", "PC2"])
print("\nPCA (2 хэмжээст) үр дүнгийн эхний 5 мөр:")
print(pca_df.head())


 
plt.figure(figsize=(8, 6))
plt.scatter(pca_df["PC1"], pca_df["PC2"], s=10)
plt.xlabel("PC1")
plt.ylabel("PC2")
plt.title("Autompg PCA (2 хэмжээст)")
plt.tight_layout()
plt.savefig("autompg_pca_2d.png")
plt.close()


