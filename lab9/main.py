import pandas as pd
from sklearn.naive_bayes import GaussianNB
from sklearn.metrics import accuracy_score, confusion_matrix
import matplotlib  # type: ignore
matplotlib.use('Agg')
import matplotlib.pyplot as plt  # type: ignore
import seaborn as sns  # type: ignore
import wittgenstein as lw  # type: ignore
from sklearn.model_selection import train_test_split

data = pd.read_csv('bank.csv')


print("ehnii 10:", data.head(10))
print("statistic:", data.describe(include='all'))

print('\ndutuu utga:')
for col in data.columns:
    print('t%s: %d' % (col, data[col].isnull().sum()))
    if data[col].isnull().sum() == 0:
        print("dutuu utga baihgui")

data = data.drop(columns=['RowNumber', 'CustomerId', 'Surname'])
print("Устгасны дараах баганууд:", list(data.columns))

# Min-Max Normalization
cols_to_normalize = ['CreditScore', 'Age', 'Tenure', 'Balance', 'EstimatedSalary']
for col in cols_to_normalize:
    data[col] = (data[col] - data[col].min()) / (data[col].max() - data[col].min())

print("\nНормчилсны дараах статистик:")
print(data[cols_to_normalize].describe())

# Outlier шалгах ба устгах (IQR арга)
numeric_cols = ['CreditScore', 'Age', 'Tenure', 'Balance', 'NumOfProducts', 'EstimatedSalary']

print("\n=== Outlier шалгалт (IQR арга) ===")
before = len(data)
for col in numeric_cols:
    Q1 = data[col].quantile(0.25)
    Q3 = data[col].quantile(0.75)
    IQR = Q3 - Q1
    lower = Q1 - 1.5 * IQR
    upper = Q3 + 1.5 * IQR
    outlier_count = ((data[col] < lower) | (data[col] > upper)).sum()
    print(f"{col}: {outlier_count} outlier")
    data = data[(data[col] >= lower) & (data[col] <= upper)]

after = len(data)
print(f"\nУстгахаас өмнө: {before} бичлэг")
print(f"Устгасны дараа: {after} бичлэг")
print(f"Устгасан outlier: {before - after} бичлэг")

# Категорийн баганыг тоон утга болгон хөрвүүлэх
data['Gender'] = data['Gender'].map({'Female': 0, 'Male': 1})
data['Geography'] = data['Geography'].map({'France': 0, 'Germany': 1, 'Spain': 2})

print("\n=== Gender, Geography хөрвүүлсний дараа ===")
print(data[['Geography', 'Gender']].head(10))  # type: ignore

# Өгөгдлийг X (features) ба y (target) болгон хуваах
import wittgenstein as lw  # type: ignore
from sklearn.model_selection import train_test_split

train, test = train_test_split(data, random_state=42)
train = pd.DataFrame(train)
test = pd.DataFrame(test)

print("\n=== Train/Test хуваалт ===")
print(f"Нийт өгөгдөл:      {len(data)}")
print(f"Сургалтын багц:    {len(train)} ({len(train)/len(data)*100:.0f}%)")
print(f"Тестийн багц:      {len(test)} ({len(test)/len(data)*100:.0f}%)")

# 1. X, y гаргаж авах
X_test = test.drop(columns=['Exited'])
y_test = test['Exited']

print("\n=== Урьдчилан таамаглагч X ===")
print(f"Баганууд: {list(X_test.columns)}")
print(f"X_test хэмжээ: {X_test.shape}")
print(f"\n=== Зорилтот Y (Exited) ===")
print(y_test.value_counts().to_string())

# 2. Дүрэмд суурилсан ангилагчийг сургах
ripper = lw.RIPPER(random_state=42, verbosity=0)
ripper.fit(trainset=train, class_feat='Exited', pos_class=1)

print("\n=== Сургасан дүрмүүд ===")
ripper.ruleset_.out_pretty()

# 3. Дүрмийн болон нөхцөлийн тоог хэвлэх
rule_count = len(ripper.ruleset_.rules)
cond_count = ripper.ruleset_.count_conds()
print(f"\nДүрмийн тоо:   {rule_count}")
print(f"Нөхцөлийн тоо: {cond_count}")

# 4. Байесын ангилагч
from sklearn.naive_bayes import GaussianNB
from sklearn.metrics import accuracy_score, confusion_matrix
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import seaborn as sns

X_train = train.drop(columns=['Exited'])
y_train = train['Exited']

nb = GaussianNB()
nb.fit(X_train, y_train)

# --- RIPPER үнэлгээ ---
ripper_train_pred = ripper.predict(X_train)
ripper_test_pred  = ripper.predict(X_test)

print("\n=== RIPPER ангилагч ===")
print(f"Train Accuracy: {accuracy_score(y_train, ripper_train_pred):.4f}")
print(f"Test  Accuracy: {accuracy_score(y_test,  ripper_test_pred):.4f}")

# --- Naive Bayes үнэлгээ ---
nb_train_pred = nb.predict(X_train)
nb_test_pred  = nb.predict(X_test)

print("\n=== Байесын ангилагч ===")
print(f"Train Accuracy: {accuracy_score(y_train, nb_train_pred):.4f}")
print(f"Test  Accuracy: {accuracy_score(y_test,  nb_test_pred):.4f}")

# --- Төөрөгдлийн матриц зурах ---
fig, axes = plt.subplots(1, 2, figsize=(12, 5))

for ax, y_pred, title in zip(
    axes,
    [ripper_test_pred, nb_test_pred],
    ["RIPPER", "Naive Bayes"]
):
    mat = confusion_matrix(y_test, y_pred)
    sns.heatmap(mat, annot=True, fmt='d', cmap='Blues', ax=ax,
                xticklabels=['Үлдсэн (0)', 'Гарсан (1)'],
                yticklabels=['Үлдсэн (0)', 'Гарсан (1)'])
    ax.set_title(f'{title} - Төөрөгдлийн матриц')
    ax.set_xlabel('Таамагласан')
    ax.set_ylabel('Жинхэнэ')

plt.tight_layout()
plt.savefig('confusion_matrix.png', dpi=150)
print("\nЗураг 'confusion_matrix.png' хэлбэрээр хадгалагдлаа.")

