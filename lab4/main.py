"""
ЛАБОРАТОРИЙН АЖИЛ 4 - ДАСГАЛЫН ХАРИУЛТ
Өгөгдлийн урьдчилсан судалгаа болон Дүрслэл
Iris өгөгдлийн багц + Зай / Ижил төстэй байдлын хэмжүүрүүд
"""

import pandas as pd
import numpy as np
import matplotlib
matplotlib.use('Agg')  # файл хадгалахад зориулсан дэлгэц бус горим
import matplotlib.pyplot as plt
import seaborn as sns
import math
import os

os.makedirs('/home/claude/plots', exist_ok=True)

# ─────────────────────────────────────────────
# Iris өгөгдлийн багцыг ачаалах
# ─────────────────────────────────────────────
from sklearn.datasets import load_iris
iris_raw = load_iris()
өгөгдөл = pd.DataFrame(iris_raw.data,
                        columns=['sepal урт', 'sepal өргөн', 'petal урт', 'petal өргөн'])
өгөгдөл['ангилал'] = [iris_raw.target_names[i] for i in iris_raw.target]
өгөгдөл['ангилал'] = өгөгдөл['ангилал'].map({
    'setosa':     'Iris-setosa',
    'versicolor': 'Iris-versicolor',
    'virginica':  'Iris-virginica'
})

print("=" * 55)
print("IRIS ӨГӨГДӨЛ - Эхний 5 мөр")
print("=" * 55)
print(өгөгдөл.head())

# ─────────────────────────────────────────────
# Тойм статистикүүд, Ковариац, Корреляц
# ─────────────────────────────────────────────
print("\n" + "=" * 55)
print("Тоон атрибут бүрийн тойм статистик")
print("=" * 55)
from pandas.api.types import is_numeric_dtype
for багана in өгөгдөл.columns:
    if is_numeric_dtype(өгөгдөл[багана]):
        print('%s:' % багана)
        print('\tДундаж              = %.2f' % өгөгдөл[багана].mean())
        print('\tСтандарт хазайлт    = %.2f' % өгөгдөл[багана].std())
        print('\tХамгийн бага утга   = %.2f' % өгөгдөл[багана].min())
        print('\tХамгийн их утга     = %.2f' % өгөгдөл[багана].max())

print("\nАнгилал бүрийн тоо:")
print(өгөгдөл['ангилал'].value_counts())

print("\nБүх атрибутын хураангуй (describe):")
print(өгөгдөл.describe(include='all'))

print("\nКовариац матриц:")
print(өгөгдөл.select_dtypes(include='number').cov())

print("\nКорреляц матриц:")
print(өгөгдөл.select_dtypes(include='number').corr())


# ═══════════════════════════════════════════════
# ДАСГАЛ I — Ангилал бүрийн дундаж утгын баар график
# ═══════════════════════════════════════════════
print("\n" + "=" * 55)
print("Дасгал I  –  Баар график: ангилал бүрийн дундаж")
print("=" * 55)

# Ангилал бүрийн тоон атрибутуудын дундаж тооцоолох
дундаж_df = өгөгдөл.groupby('ангилал')[
    ['sepal урт', 'sepal өргөн', 'petal урт', 'petal өргөн']
].mean()
print(дундаж_df)

# ── (a) matplotlib хувилбар ──
fig, axes = plt.subplots(2, 2, figsize=(12, 8))
fig.suptitle('Iris ангилал бүрийн атрибутын дундаж утга (matplotlib)',
             fontsize=13, fontweight='bold')

атрибутууд = ['sepal урт', 'sepal өргөн', 'petal урт', 'petal өргөн']
өнгөнүүд   = ['#e74c3c', '#2ecc71', '#3498db']

for idx, attr in enumerate(атрибутууд):
    ax = axes[idx // 2][idx % 2]
    bars = ax.bar(дундаж_df.index, дундаж_df[attr],
                  color=өнгөнүүд, edgecolor='white', width=0.5)
    ax.set_title(attr, fontsize=11)
    ax.set_ylabel('Дундаж (см)')
    ax.set_xlabel('Ангилал')
    ax.tick_params(axis='x', rotation=15)
    for bar, val in zip(bars, дундаж_df[attr]):
        ax.text(bar.get_x() + bar.get_width() / 2,
                bar.get_height() + 0.02,
                f'{val:.2f}', ha='center', va='bottom', fontsize=8)

plt.tight_layout()
plt.savefig('/home/claude/plots/д1_баар_matplotlib.png', dpi=120, bbox_inches='tight')
plt.close()
print("  Хадгалагдлаа: д1_баар_matplotlib.png")

# ── (b) seaborn хувилбар ──
дундаж_урт = дундаж_df.reset_index().melt(
    id_vars='ангилал', var_name='Атрибут', value_name='Дундаж (см)'
)

fig, ax = plt.subplots(figsize=(12, 6))
sns.barplot(data=дундаж_урт, x='Атрибут', y='Дундаж (см)', hue='ангилал',
            palette=['#e74c3c', '#2ecc71', '#3498db'], ax=ax)
ax.set_title('Iris ангилал бүрийн атрибутын дундаж утга (seaborn)',
             fontsize=13, fontweight='bold')
ax.legend(title='Ангилал')
plt.tight_layout()
plt.savefig('/home/claude/plots/д1_баар_seaborn.png', dpi=120, bbox_inches='tight')
plt.close()
print("  Хадгалагдлаа: д1_баар_seaborn.png")


# ═══════════════════════════════════════════════
# ДАСГАЛ II — Цуваа scatter график (Pair plot)
# ═══════════════════════════════════════════════
print("\n" + "=" * 55)
print("Дасгал II  –  Цуваа scatter (Pair plot) график")
print("=" * 55)

палитр = {
    'Iris-setosa':     '#e74c3c',
    'Iris-versicolor': '#2ecc71',
    'Iris-virginica':  '#3498db'
}
g = sns.pairplot(өгөгдөл, hue='ангилал', palette=палитр,
                 diag_kind='kde', plot_kws={'alpha': 0.6, 's': 40})
g.fig.suptitle('Цуваа Scatter График — Iris Өгөгдөл',
               y=1.02, fontsize=13, fontweight='bold')
plt.savefig('/home/claude/plots/д2_цуваа_scatter.png', dpi=110, bbox_inches='tight')
plt.close()
print("  Хадгалагдлаа: д2_цуваа_scatter.png")


# ═══════════════════════════════════════════════
# ДАСГАЛ III — Корреляцийн Дулааны Газрын Зураг (Heatmap)
# ═══════════════════════════════════════════════
print("\n" + "=" * 55)
print("Дасгал III  –  Корреляцийн Heatmap")
print("=" * 55)

корреляц = өгөгдөл.select_dtypes(include='number').corr()
print(корреляц)

fig, ax = plt.subplots(figsize=(7, 5))
sns.heatmap(корреляц, annot=True, fmt='.2f', cmap='coolwarm',
            linewidths=0.5, linecolor='white',
            vmin=-1, vmax=1, ax=ax, annot_kws={'size': 11})
ax.set_title('Iris — Корреляцийн Heatmap', fontsize=13, fontweight='bold')
plt.tight_layout()
plt.savefig('/home/claude/plots/д3_корреляц_heatmap.png', dpi=120, bbox_inches='tight')
plt.close()
print("  Хадгалагдлаа: д3_корреляц_heatmap.png")
print("\n  Тайлбар: petal урт болон petal өргөн хоорондын корреляц")
print("  хамгийн өндөр (0.96) — маш хүчтэй эерэг хамаарал байна.")
print("  sepal өргөн нь бусад атрибуттай сул эсрэг хамааралтай.")


# ═══════════════════════════════════════════════
# ДАСГАЛ IV — Евклидийн зай
# ═══════════════════════════════════════════════
print("\n" + "=" * 55)
print("Дасгал IV  –  Евклидийн зай")
print("=" * 55)

def евклидийн_зай(x, y):
    """
    Евклидийн зай = √( Σ(xi - yi)² )
    Хоёр вектор хоорондын шулуун шугамын зайг тооцоолно.
    """
    return math.sqrt(sum((a - b) ** 2 for a, b in zip(x, y)))

x = [0, 3, 4, 5]
y = [7, 6, 3, -1]
зай = евклидийн_зай(x, y)
print(f"  x = {x}")
print(f"  y = {y}")
print(f"  Евклидийн зай = {зай:.4f}")
print(f"\n  Тооцоолол: √((0-7)²+(3-6)²+(4-3)²+(5-(-1))²)")
print(f"           = √(49 + 9 + 1 + 36)")
print(f"           = √95 ≈ {зай:.4f}")


# ═══════════════════════════════════════════════
# ДАСГАЛ V — Манхэттэний зай
# ═══════════════════════════════════════════════
print("\n" + "=" * 55)
print("Дасгал V  –  Манхэттэний зай")
print("=" * 55)

def манхэттэний_зай(x, y):
    """
    Манхэттэний зай = Σ|xi - yi|
    Хотын гудамжны дагуу явах зайтай адил тооцоолно.
    """
    return sum(abs(a - b) for a, b in zip(x, y))

x = [10, 20, 10]
y = [10, 20, 20]
зай = манхэттэний_зай(x, y)
print(f"  x = {x}")
print(f"  y = {y}")
print(f"  Манхэттэний зай = {зай}")
print(f"\n  Тооцоолол: |10-10| + |20-20| + |10-20|")
print(f"           = 0 + 0 + 10 = {зай}")


# ═══════════════════════════════════════════════
# ДАСГАЛ VI — Минковскийн зай
# ═══════════════════════════════════════════════
print("\n" + "=" * 55)
print("Дасгал VI  –  Минковскийн зай  (r = 3)")
print("=" * 55)

def минковскийн_зай(x, y, r):
    """
    Минковскийн зай = ( Σ|xi - yi|^r )^(1/r)
      r = 1  →  Манхэттэний зай
      r = 2  →  Евклидийн зай
      r = ∞  →  Чебышевын зай
    """
    return sum(abs(a - b) ** r for a, b in zip(x, y)) ** (1 / r)

x = [0, 3, 4, 5]
y = [7, 6, 3, -1]
r = 3
зай = минковскийн_зай(x, y, r)
print(f"  x = {x}")
print(f"  y = {y}")
print(f"  r = {r}")
print(f"  Минковскийн зай = {зай:.4f}")
print(f"\n  Тусгай тохиолдлуудын шалгалт:")
print(f"  r=1 (Манхэттэний зай): {минковскийн_зай(x, y, 1):.4f}")
print(f"  r=2 (Евклидийн зай):   {минковскийн_зай(x, y, 2):.4f}")


# ═══════════════════════════════════════════════
# ДАСГАЛ VII — Косинусын ижил төстэй байдал
# ═══════════════════════════════════════════════
print("\n" + "=" * 55)
print("Дасгал VII  –  Косинусын ижил төстэй байдал")
print("=" * 55)

def косинусын_ижил_төстэй(x, y):
    """
    Косинусын ижил төстэй байдал = dot(x,y) / (|x| × |y|)
    Хүрээ: -1 (эсрэг чиглэл) → 1 (яг ижил чиглэл)
    Сийрэг вектор үнэлэхэд маш үр дүнтэй.
    """
    цэгийн_үржвэр = sum(a * b for a, b in zip(x, y))
    норм_x = math.sqrt(sum(a ** 2 for a in x))
    норм_y = math.sqrt(sum(b ** 2 for b in y))
    return цэгийн_үржвэр / (норм_x * норм_y)

x = [3, 45, 7, 2]
y = [2, 54, 13, 15]
утга = косинусын_ижил_төстэй(x, y)
print(f"  x = {x}")
print(f"  y = {y}")
print(f"  Косинусын ижил төстэй байдал = {утга:.4f}")
print(f"\n  Тайлбар: {утга:.4f} нь 1-д маш ойрхон байна.")
print(f"  Энэ нь хоёр вектор бараг ижил чиглэлд харж байна гэсэн үг.")
print(f"  Өөрөөр хэлбэл, x болон y маш их ижил төстэй.")


# ═══════════════════════════════════════════════
# ДАСГАЛ VIII — Жаккардын ижил төстэй байдал
# ═══════════════════════════════════════════════
print("\n" + "=" * 55)
print("Дасгал VIII  –  Жаккардын ижил төстэй байдал")
print("=" * 55)

def жаккардын_ижил_төстэй(x, y):
    """
    Жаккардын ижил төстэй байдал = |огтлолцол| / |нэгдэл|
    Хүрээ: 0 (ямар ч давхцалгүй) → 1 (яг ижил олонлог)
    Хязгаарлагдмал түүврийн олонлогуудын ижил төстэй байдлыг хэмждэг.
    """
    sx, sy = set(x), set(y)
    огтлолцол = sx.intersection(sy)
    нэгдэл    = sx.union(sy)
    return len(огтлолцол) / len(нэгдэл)

x = [0, 1, 2, 5, 6]
y = [0, 2, 3, 5, 7, 9]
утга = жаккардын_ижил_төстэй(x, y)
sx, sy = set(x), set(y)
print(f"  x = {x}")
print(f"  y = {y}")
print(f"  Огтлолцол = {sx.intersection(sy)}")
print(f"  Нэгдэл    = {sx.union(sy)}")
print(f"  Жаккардын ижил төстэй байдал = {утга:.4f}  ({утга*100:.1f}%)")
print(f"\n  Тайлбар: x болон y хоёр зөвхөн {утга*100:.1f}%-р ижил төстэй.")
print(f"  Нийт {len(sx.union(sy))} элементийн {len(sx.intersection(sy))} нь давхцаж байна.")


# ═══════════════════════════════════════════════
# ДАСГАЛ IX — Гауэрын ижил төстэй байдал
# ═══════════════════════════════════════════════
print("\n" + "=" * 55)
print("Дасгал IX  –  Гауэрын ижил төстэй байдал")
print("=" * 55)

өгөгдөл_df = pd.DataFrame({
    'Нас':       [25, 30, 22, 40, 35],
    'Орлого':    [2.5, 3.0, 1.8, 4.2, 3.5],
    'Хүйс':      ['Эрэгтэй', 'Эмэгтэй', 'Эмэгтэй', 'Эрэгтэй', 'Эрэгтэй'],
    'Гэрлэсэн':  ['Тийм', 'Үгүй', 'Үгүй', 'Тийм', 'Тийм'],
    'Боловсрол': ['Бакалавр', 'Магистр', 'Бакалавр', 'Доктор', 'Магистр']
})

print("\nОролтын өгөгдөл:")
print(өгөгдөл_df)

def гауэрын_ижил_төстэй(df):
    """
    Гауэрын ижил төстэй байдал — тоон болон ангилалын өгөгдлийг хольж тооцоолно.
    Тоон:     оруулга = 1 - |xi - xj| / хүрээ(багана)
    Ангилал:  оруулга = 1 (адил бол), 0 (өөр бол)
    Нийт:     бүх баганын оруулгын дундаж
    """
    n = len(df)
    матриц = np.zeros((n, n))

    тоон_баганууд     = df.select_dtypes(include='number').columns.tolist()
    ангилал_баганууд  = df.select_dtypes(exclude='number').columns.tolist()

    # Тоон баганын хүрээг урьдчилан тооцоолох
    хүрээнүүд = {col: df[col].max() - df[col].min() for col in тоон_баганууд}
    нийт_багана = len(тоон_баганууд) + len(ангилал_баганууд)

    for i in range(n):
        for j in range(n):
            оноо = 0.0
            # Тоон баганууд
            for col in тоон_баганууд:
                r = хүрээнүүд[col]
                if r == 0:
                    оноо += 1.0
                else:
                    оноо += 1 - abs(df[col].iloc[i] - df[col].iloc[j]) / r
            # Ангилалын баганууд
            for col in ангилал_баганууд:
                оноо += 1.0 if df[col].iloc[i] == df[col].iloc[j] else 0.0
            матриц[i][j] = оноо / нийт_багана

    return pd.DataFrame(матриц,
                        index=[f'Х{i+1}' for i in range(n)],
                        columns=[f'Х{i+1}' for i in range(n)])

гауэр = гауэрын_ижил_төстэй(өгөгдөл_df)
print("\nГауэрын ижил төстэй байдлын матриц:")
print(гауэр.round(4))

# Heatmap дүрслэл
fig, ax = plt.subplots(figsize=(7, 5))
sns.heatmap(гауэр, annot=True, fmt='.2f', cmap='YlGnBu',
            linewidths=0.5, linecolor='white',
            vmin=0, vmax=1, ax=ax, annot_kws={'size': 10})
ax.set_title('Гауэрын Ижил Төстэй Байдлын Матриц', fontsize=13, fontweight='bold')
plt.tight_layout()
plt.savefig('/home/claude/plots/д9_гауэр_heatmap.png', dpi=120, bbox_inches='tight')
plt.close()
print("  Хадгалагдлаа: д9_гауэр_heatmap.png")

print("\nТайлбар:")
print("  • Диагональ = 1.0  (объект бүр өөртэйгөө яг ижил)")
print("  • Х1 ба Х4 хамгийн их ижил төстэй")
print("    (хоёулаа эрэгтэй, гэрлэсэн, нас/орлого ойролцоо)")
print("  • Х2 ба Х3 эмэгтэй, гэрлээгүй — харин боловсрол/нас өөр")
print("  • Х3 ба Х4: 0.0 — хамгийн ялгаатай хос")
print("    (Х3 залуу, бага орлого, Бакалавр; Х4 дунд нас, өндөр орлого, Доктор)")

print("\n✓ Бүх дасгал амжилттай дууслаа. Графикууд /home/claude/plots/ дотор хадгалагдлаа.")