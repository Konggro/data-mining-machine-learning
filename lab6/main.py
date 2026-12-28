from pathlib import Path

import pandas as pd
import pydotplus
import category_encoders as ce

from sklearn import tree
from sklearn.tree import export_graphviz
from sklearn.metrics import accuracy_score, classification_report
from sklearn.model_selection import train_test_split

df = pd.read_csv("car.csv")

# Өгөгдлийн эхний 5 бичлэг
print(df.head(5))

dup_count = df.duplicated().sum()
print(f"\nДавхцсан мөрийн тоо: {dup_count}")
if dup_count > 0:
    df = df.drop_duplicates()
    print(f"Устгасны дараа мөрийн тоо: {len(df)}")

# Дутуу утга (Missing value) шалгах
missing_per_col = df.isnull().sum()
print("\nДутуу утга — багана бүрээр:")
print(missing_per_col)
total_missing = int(missing_per_col.sum())
print(f"\nНийт дутуу утгын тоо: {total_missing}")
if total_missing == 0:
    print("Дутуу утга байхгүй.")

# Урьдчилан таамаглагч шинж чанарууд (X), зорилтот ангилал (Y)
# Жишээ: Y = data["Class"]; X = data.drop(["Name", "Class"], axis=1)
# car.csv-д "Name" багана байхгүй, зөвхөн "class"-ыг хасна
target_col = "class"
Y = df[target_col]
X = df.drop([target_col], axis=1)
print("\nТаамаглагч (X) — баганууд:", list(X.columns))
print("Зорилтот ангилал (Y) — багана:", target_col)
print("X хэлбэр:", X.shape, "| Y хэлбэр:", Y.shape)

# Сургалтын болон тестийн багц руу хуваах (Тэмдэглэл-2)
# test_size: тестийн эзлэх хувь; shuffle=True (анхдагч); random_state: давтагдахуйц санамсаргүй хуваалт
X_train, X_test, y_train, y_test = train_test_split(
    X, Y, test_size=0.33, random_state=42, shuffle=True
)
assert isinstance(X_train, pd.DataFrame) and isinstance(X_test, pd.DataFrame)
assert isinstance(y_train, pd.Series) and isinstance(y_test, pd.Series)
print("\nСургалтын багц / тестийн багц — X-ийн хэлбэр:")
print("X_train хэлбэр:", X_train.shape)
print("X_test хэлбэр:", X_test.shape)

# Категорийн шинж чанаруудыг OrdinalEncoder-ээр кодлох (зөвхөн сургалтаар fit)
print("\nКодлохоос өмнө — X_train (эхний 5 мөр):")
print(X_train.head())

ordinalencoder = ce.OrdinalEncoder()
X_train_enc = ordinalencoder.fit_transform(X_train)
X_test_enc = ordinalencoder.transform(X_test)

print("\nOrdinalEncoder-ийн дараа — X_train (эхний 5 мөр):")
print(X_train_enc.head())
print("X_train_enc төрлүүд:\n", X_train_enc.dtypes)

# 6-р алхам: хуваалт бэлэн — Gini index (бохирдлын шалгуур) бүхий шийдвэрийн мод
clf = tree.DecisionTreeClassifier(criterion="gini")
clf.fit(X_train_enc, y_train)
print("\nШийдвэрийн мод сургагдсан: criterion=gini, сургалтын шошготой өгөгдөл (X_train_enc, y_train).")

# Сурсан загварыг тестийн өгөгдөл дээр ашиглах; тестийн нарийвчлал (accuracy)
y_test_pred = clf.predict(X_test_enc)
test_accuracy = accuracy_score(y_test, y_test_pred)
# clf.score(X_test_enc, y_test) нь олон ангилалт үед accuracy-тай ижил
test_accuracy_score_fn = clf.score(X_test_enc, y_test)
assert abs(test_accuracy - test_accuracy_score_fn) < 1e-9

print("\n--- Тестийн өгөгдөл дээрх ангилагчийн нарийвчлал ---")
print(f"Accuracy: {test_accuracy:.6f}  ({100.0 * test_accuracy:.2f}%)")
print("\nДэлгэрэнгүй — classification report (тест):")
print(classification_report(y_test, y_test_pred, digits=4))
print("Жишээ — эхний 10 мөр (үнэн шошго / таамаглал):")
print(
    pd.DataFrame({"үнэн": y_test.values, "таамаглал": y_test_pred}).head(10).to_string(index=False)
)

# Шийдвэрийн модыг Graphviz + pydotplus ашиглан PNG болгон хадгалах (системд graphviz суусан байх)
tree_png = Path(__file__).resolve().parent / "car_decision_tree.png"
class_labels = [str(c) for c in clf.classes_]
dot_data = export_graphviz(
    clf,
    out_file=None,
    feature_names=list(X_train_enc.columns),
    class_names=class_labels,
    filled=True,
    rounded=True,
    impurity=True,
)
gv_graph = pydotplus.graph_from_dot_data(dot_data)
if gv_graph is not None:
    gv_graph.write_png(str(tree_png))  # type: ignore[union-attr]
print(f"Шийдвэрийн модны зураг: {tree_png}")
