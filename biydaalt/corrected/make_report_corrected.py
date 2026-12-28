from docx import Document
from docx.shared import Pt, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
import os

OUTPUT = "/Users/macbook/Desktop/Recovered_Project/biydaalt/corrected/adult_income_report_corrected.docx"
IMGS   = "/Users/macbook/Desktop/Recovered_Project/biydaalt/corrected"
FONT   = "Times New Roman"

doc = Document()
sec0 = doc.sections[0]
sec0.page_width    = Cm(21)
sec0.page_height   = Cm(29.7)
sec0.top_margin    = Cm(3.0)
sec0.bottom_margin = Cm(2.5)
sec0.left_margin   = Cm(2.2)
sec0.right_margin  = Cm(2.3)

def twips(cm): return int(cm * 567)

def set_cols(sec, num=1):
    cols = sec._sectPr.find(qn('w:cols'))
    if cols is None:
        cols = OxmlElement('w:cols')
        sec._sectPr.append(cols)
    cols.attrib.clear()
    if num == 2:
        cols.set(qn('w:num'), '2')
        cols.set(qn('w:space'), str(twips(0.63)))
    else:
        cols.set(qn('w:space'), '720')

set_cols(sec0, 1)

def add_run(para_obj, text, size=10, bold=False, italic=False):
    r = para_obj.add_run(text)
    r.font.name   = FONT
    r.font.size   = Pt(size)
    r.font.bold   = bold
    r.font.italic = italic
    return r

def add_para(doc, text="", size=10, bold=False, italic=False,
             align=WD_ALIGN_PARAGRAPH.JUSTIFY,
             before=0, after=3, indent=0, first_indent=0):
    p = doc.add_paragraph()
    p.paragraph_format.alignment         = align
    p.paragraph_format.space_before      = Pt(before)
    p.paragraph_format.space_after       = Pt(after)
    p.paragraph_format.left_indent       = Pt(indent)
    p.paragraph_format.first_line_indent = Pt(first_indent)
    if text:
        add_run(p, text, size=size, bold=bold, italic=italic)
    return p

def h1(doc, num_roman, title):
    p = doc.add_paragraph()
    p.paragraph_format.alignment    = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(6)
    p.paragraph_format.space_after  = Pt(3)
    add_run(p, "%s. %s" % (num_roman, title), size=10, bold=True)
    return p

def h2(doc, letter, title):
    p = doc.add_paragraph()
    p.paragraph_format.alignment    = WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.space_before = Pt(4)
    p.paragraph_format.space_after  = Pt(2)
    add_run(p, "%s. %s" % (letter, title), size=10, italic=True)
    return p

def add_img(doc, filename, width_cm, caption=None):
    path = os.path.join(IMGS, filename)
    if not os.path.exists(path):
        add_para(doc, "[Зураг: %s]" % filename, size=9, italic=True,
                 align=WD_ALIGN_PARAGRAPH.CENTER)
        return
    p = doc.add_paragraph()
    p.paragraph_format.alignment   = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(2)
    r = p.add_run()
    r.add_picture(path, width=Cm(width_cm))
    if caption:
        pc = doc.add_paragraph()
        pc.paragraph_format.alignment   = WD_ALIGN_PARAGRAPH.CENTER
        pc.paragraph_format.space_after = Pt(6)
        add_run(pc, caption, size=8, italic=True)

def hr(doc):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after  = Pt(4)
    pBdr = OxmlElement('w:pBdr')
    b = OxmlElement('w:bottom')
    b.set(qn('w:val'), 'single')
    b.set(qn('w:sz'), '6')
    b.set(qn('w:space'), '1')
    b.set(qn('w:color'), '000000')
    pBdr.append(b)
    p._p.get_or_add_pPr().append(pBdr)

def bullet(doc, text):
    bp = doc.add_paragraph()
    bp.paragraph_format.alignment   = WD_ALIGN_PARAGRAPH.JUSTIFY
    bp.paragraph_format.space_after = Pt(2)
    bp.paragraph_format.left_indent = Pt(10)
    add_run(bp, text, size=10)

# ─── TITLE ──────────────────────────────────────────────────────────────────
tp = doc.add_paragraph()
tp.paragraph_format.alignment    = WD_ALIGN_PARAGRAPH.CENTER
tp.paragraph_format.space_before = Pt(0)
tp.paragraph_format.space_after  = Pt(8)
add_run(tp,
    "НАСАНД ХҮРЭГЧДИЙН ОРЛОГЫН АНГИЛАЛ:\n"
    "ШИЙДВЭРИЙН МОД, SVM, RIPPER БА ХИЙМЭЛ МЭДРЭЛИЙН СҮЛЖЭЭНИЙ ХАРЬЦУУЛСАН СУДАЛГАА",
    size=13.5, bold=True)

# Authors
ap = doc.add_paragraph()
ap.paragraph_format.alignment   = WD_ALIGN_PARAGRAPH.CENTER
ap.paragraph_format.space_after = Pt(2)
add_run(ap, "Б.Отгонбаяр", size=9)
r_sup = ap.add_run("1")
r_sup.font.name = FONT; r_sup.font.size = Pt(9)
va = OxmlElement('w:vertAlign')
va.set(qn('w:val'), 'superscript')
r_sup._element.get_or_add_rPr().append(va)
add_run(ap, ", Г.Мөнхзул", size=9)
r_sup2 = ap.add_run("1")
r_sup2.font.name = FONT; r_sup2.font.size = Pt(9)
va2 = OxmlElement('w:vertAlign')
va2.set(qn('w:val'), 'superscript')
r_sup2._element.get_or_add_rPr().append(va2)

affp = doc.add_paragraph()
affp.paragraph_format.alignment   = WD_ALIGN_PARAGRAPH.CENTER
affp.paragraph_format.space_after = Pt(1)
add_run(affp, "1Монгол Улс, Улаанбаатар, ШУТИС, Мэдээлэл, Холбооны Технологийн Сургууль", size=9, italic=True)

emailp = doc.add_paragraph()
emailp.paragraph_format.alignment   = WD_ALIGN_PARAGRAPH.CENTER
emailp.paragraph_format.space_after = Pt(8)
add_run(emailp, "otgonbayar.b@must.edu.mn", size=9, italic=True)

# ─── ABSTRACT ───────────────────────────────────────────────────────────────
abs_p = doc.add_paragraph()
abs_p.paragraph_format.alignment   = WD_ALIGN_PARAGRAPH.JUSTIFY
abs_p.paragraph_format.space_after = Pt(2)
add_run(abs_p, "Хураангуй", size=9, bold=True, italic=True)
add_run(abs_p,
    (u"—Энэхүү судалгааны ажилд UCI Census Income (Adult) өгөгдлийн санг ашиглан "
     "насанд хүрэгчдийн жилийн орлого 50,000 долларт хүрэх эсэхийг таамаглах "
     "хоёртын ангиллын загваруудыг боловсруулж, харьцуулсан шинжилгээ хийв. "
     "Шийдвэрийн мод (Decision Tree), Тулгуур вектор машин (SVM), "
     "RIPPER дүрмийн сурагч болон Хиймэл мэдрэлийн сүлжээ (ANN) гэсэн дөрвөн "
     "алгоритм болон тэдгээрт тохирсон Random Forest, Boosting, Bagging ансамблийн "
     "аргуудыг нэмж нийт 8 загварыг туршив. Урьдчилсан боловсруулалтад "
     "алдагдсан утга нөхөх, категорийн кодлол, IQR-аар алга утга арилгах, Min-Max "
     "нормчлол хийж 70/15/15 хуваалтаар сургав. Тестийн өгөгдөлд Bagging (RIPPER) "
     "нь F1=0.609 хамгийн өндөр F1 оноо, ANN нь 0.8771 хамгийн өндөр ROC-AUC "
     "үзүүлэлтийг харуулав."),
    size=9)

kw_p = doc.add_paragraph()
kw_p.paragraph_format.alignment   = WD_ALIGN_PARAGRAPH.JUSTIFY
kw_p.paragraph_format.space_after = Pt(6)
add_run(kw_p, "Түлхүүр үг", size=9, bold=True, italic=True)
add_run(kw_p,
    (u"—машин сургалт, хоёртын ангилал, шийдвэрийн мод, SVM, "
     "RIPPER, хиймэл мэдрэлийн сүлжээ, ансамбль арга, орлогын таамаглал"),
    size=9)

hr(doc)

# ─── Section break → 2-column ──────────────────────────────────────────────
bp = doc.add_paragraph()
bp.paragraph_format.space_before = Pt(0)
bp.paragraph_format.space_after  = Pt(0)
pPr = bp._p.get_or_add_pPr()
sPr = OxmlElement('w:sectPr')
pgSz = OxmlElement('w:pgSz')
pgSz.set(qn('w:w'), str(int(21*1440/2.54)))
pgSz.set(qn('w:h'), str(int(29.7*1440/2.54)))
sPr.append(pgSz)
pgMar = OxmlElement('w:pgMar')
pgMar.set(qn('w:top'),    str(int(3.0*1440/2.54)))
pgMar.set(qn('w:bottom'), str(int(2.5*1440/2.54)))
pgMar.set(qn('w:left'),   str(int(2.2*1440/2.54)))
pgMar.set(qn('w:right'),  str(int(2.3*1440/2.54)))
sPr.append(pgMar)
c1 = OxmlElement('w:cols')
c1.set(qn('w:num'), '1')
c1.set(qn('w:space'), '720')
sPr.append(c1)
pPr.append(sPr)

new_sec = doc.add_section(WD_SECTION.CONTINUOUS)
new_sec.page_width    = Cm(21)
new_sec.page_height   = Cm(29.7)
new_sec.top_margin    = Cm(3.0)
new_sec.bottom_margin = Cm(2.5)
new_sec.left_margin   = Cm(2.2)
new_sec.right_margin  = Cm(2.3)
set_cols(new_sec, 2)

# ═══════════════════════════════════════════════════════════════
# I. ОРШИЛ
# ═══════════════════════════════════════════════════════════════
h1(doc, "I", "ОРШИЛ")
add_para(doc,
    "Орлогын тэгш бус байдал нь орчин үеийн нийгмийн нэгэн хурц асуудал хэвээр байна. "
    "Хувь хүний орлогын түвшинг таамаглах нь нийгмийн бодлого боловсруулагчид, "
    "банк болон санхүүгийн байгууллагуудад практик ач холбогдолтой. "
    "UCI Machine Learning Repository-ийн Adult (Census Income) өгөгдлийн сан нь "
    "АНУ-ын 1994 оны хүн амын тооллогын мэдээлэлд тулгуурлан жилийн орлого "
    "50,000 доллараас дээш эсэхийг таамаглах стандарт тестийн өгөгдлийн сан юм.")
add_para(doc,
    "Энэхүү судалгаанд дөрвөн ялгаатай алгоритм — Шийдвэрийн мод, SVM, RIPPER, "
    "ANN — болон тэдгээрт тохирсон ансамблийн аргуудыг нэгтгэн харьцуулав. "
    "Өгөгдөл тэнцвэргүй (75.9% vs 24.1%) учраас нарийвчлалаас гадна F1 оноо, "
    "ROC-AUC-г гол үнэлгүүр болгон авч үзэв.")

# ═══════════════════════════════════════════════════════════════
# II. ӨГӨГДӨЛ
# ═══════════════════════════════════════════════════════════════
h1(doc, "II", "ӨГӨГДӨЛ БА УРЬДЧИЛСАН БОЛОВСРУУЛАЛТ")
h2(doc, "A", "Өгөгдлийн тайлбар")
add_para(doc,
    "Adult өгөгдлийн сан 32,561 мөр, 15 баганатай. Урьдчилсан боловсруулалтын "
    "дараа IQR шүүлтүүрийн үр дүнд нийт 19,619 дээж үлдэж, энийг дүн шинжилгээнд "
    "ашиглав. Зорилтот хувьсагч: <=50K (класс 0, 75.9%), >50K (класс 1, 24.1%). "
    "Хамаарлын шинжилгээний дараа 8 шинж чанар сонгогдов: education.num, relationship, "
    "age, hours.per.week, capital.gain, sex, marital.status, capital.loss.")

add_img(doc, "01_class_distribution.png", 7.5,
        "1-р зураг. Зорилтот хувьсагчийн ангиллын тархалт (<=50K vs >50K)")

h2(doc, "B", "Урьдчилсан боловсруулалт")
add_para(doc,
    "Өгөгдлийн урьдчилсан боловсруулалт нь дараах дарааллыг чанд баримталсан. "
    "Эхлээд '?' тэмдэгтийг NaN-аар орлуулж, тоон баганад медиан, категорийн "
    "баганад моод ашиглан алдагдсан утгыг нөхөв. Pandas 2.x хувилбарт StringDtype "
    "нь is_numeric_dtype() шалгалтад буруу ажилладаг тул pd.api.types.is_numeric_dtype() "
    "ашиглан засав.")
add_para(doc,
    "Дараа нь Label Encoding-аар категорийн баганыг тоон кодонд хөрвүүлж, "
    "хамаарлын шинжилгээг хийв. IQR (Interquartile Range) аргаар алга утгыг "
    "арилгав — энэ үйл ажиллагааг Min-Max нормчлолын ӨМНӨ хийсэн нь чухал. "
    "Учир нь нормчлол нь хамгийн бага ба хамгийн их утгад суурилдаг тул алга утга "
    "байвал бүх өгөгдлийн масштабыг гажуудуулна.")

add_img(doc, "02_correlation_matrix.png", 7.5,
        "2-р зураг. Шинж чанаруудын хамаарлын матриц")
add_img(doc, "03_feature_correlation.png", 7.5,
        "3-р зураг. Зорилтот хувьсагчтай харьцуулсан шинж чанарын хамаарал")
add_img(doc, "04_outlier_removal.png", 7.5,
        "4-р зураг. IQR аргаар алга утга арилгасны өмнө болон дараа")
add_img(doc, "05_normalization.png", 7.5,
        "5-р зураг. Min-Max нормчлолын дараах өгөгдлийн тархалт")
add_img(doc, "06_split_distribution.png", 7.5,
        "6-р зураг. Өгөгдлийн хуваалтын тархалт (Train/Val/Test)")

# ═══════════════════════════════════════════════════════════════
# III. АРГ ЗҮЙ
# ═══════════════════════════════════════════════════════════════
h1(doc, "III", "АРГ ЗҮЙ")
h2(doc, "A", "Шийдвэрийн мод (Decision Tree)")
add_para(doc,
    "CART алгоритм дээр суурилсан Шийдвэрийн мод нь Gini impurity шалгуурыг "
    "ашиглан хуваалт хийнэ. max_depth параметрийг 3-аас 20 хүртэл туршиж, "
    "баталгаажуулалтын нарийвчлалаар шилдэг гүн=5-г сонгов (val acc=0.8372).")
add_para(doc,
    "Ансамблийн арга 1 — Random Forest (100 мод): олон bootstrapped дээжинд "
    "ажиллуулсан модуудын дундажаар хувьсалтыг бууруулна. "
    "Ансамблийн арга 2 — Boosting (DT stump): AdaBoost ашиглан дараалан "
    "засч сайжруулдаг.")

add_para(doc,
    "7-р зурагт харуулснаар гүн 5-аас цааш нэмэгдэхэд баталгаажуулалтын нарийвчлал "
    "сайжрахаа болиод бага зэрэг буурах хандлагатай болсон — энэ нь загвар "
    "сургалтын өгөгдөлд хэт тохирч (overfitting) эхлэж байгааг илтгэнэ. "
    "Тиймээс max_depth=5 нь хамгийн тохиромжтой тэнцвэрийн цэг болов.")
add_img(doc, "07_dt_depth.png", 7.5,
        "7-р зураг. Шийдвэрийн модны гүнтэй нарийвчлалын хамаарал")
add_img(doc, "08_dt_tree.png", 7.5,
        "8-р зураг. max_depth=5 Шийдвэрийн модны бүтэц")

h2(doc, "B", "Тулгуур вектор машин (SVM)")
add_para(doc,
    "SVM нь хоёр ангийг зааглах хамгийн өргөн зайтай гиперплант олдог. RBF "
    "цөмийн функцтэй, C={50, 10, 1.0, 0.1, 0.01} утгуудаар туршиж тестийн "
    "нарийвчлалаар шилдэг C=50 (Test Acc=0.8376)-г сонгов.")
add_para(doc,
    "Ансамблийн арга: анх AdaBoost туршиж үзсэн боловч sklearn 1.6+-д 'algorithm' "
    "параметр хасагдаж, 50 дахин SVM-ийг дахин сургах нь хэт удаан байснаас "
    "практикт хэрэгжүүлэх боломжгүй болов. Тиймээс Bagging (n=10) аргаар солив "
    "— bootstrapped дэд өгөгдлүүд дээр бие даасан SVM-уудыг сургаж, "
    "majority vote-оор ангилна.")

add_img(doc, "09_svm_C_comparison.png", 7.5,
        "9-р зураг. SVM-ийн C утгын Train/Test нарийвчлалын харьцуулалт")

h2(doc, "C", "RIPPER дүрмийн алгоритм")
add_para(doc,
    "RIPPER (Repeated Incremental Pruning to Produce Error Reduction) нь хүний "
    "унших боломжтой IF-THEN дүрмүүдийг автоматаар үүсгэдэг. wittgenstein "
    "сангийн RIPPER хэрэгжилтийг DataFrame форматаар оролт өгч сургав. "
    "Алгоритм нийт 39 дүрэм, 156 нөхцөл үүсгэв. 39 дүрэм гэдэг нь загвар "
    ">50K орлоготой хүнийг таних 39 өөр IF-THEN нөхцөлийг олсон гэсэн үг. "
    "Дүрэм бүр дундажаар 4 нөхцөлтэй байсан нь харьцангуй нарийн боловч "
    "хүний унших боломжтой хэвээр үлдсэн. Дүрмүүд голдуу marital.status болон "
    "education.num шинж чанаруудад тулгуурласан байв — энэ нь гэр бүлтэй, "
    "дээд боловсролтой хүмүүс өндөр орлоготой байх магадлал өндөр гэдгийг "
    "өгөгдөл дотроос автоматаар олж тогтоосон хэрэг юм.")
add_para(doc,
    "Ансамблийн арга: AdaBoost-ийг RIPPER-тэй туршсан боловч wittgenstein-ийн "
    "RIPPER нь sample_weight аргументыг дэмждэггүй учраас нийцэхгүй. Тиймээс "
    "sklearn-тэй нийцтэй RIPPERSklearn wrapper класс бичиж, BaggingClassifier-т "
    "ашиглав. n_estimators=10 туршиж үзэхэд тооцооллын хугацаа хэт уртассан "
    "тул n=5 болгон бууруулав.")

h2(doc, "D", "Хиймэл мэдрэлийн сүлжээ (ANN)")
add_para(doc,
    "Keras Sequential загвараар 3 давхаргатай ANN бүтээв: оролт (8 нейрон), "
    "хоёр нуугдмал давхарга (тус бүр 24 нейрон, ReLU), гаралт (1 нейрон, Sigmoid). "
    "Adam оновчлогч, binary_crossentropy алдааны функц, batch_size=10, epoch=50, "
    "validation_split=0.2 тохиргоотойгоор сургав. "
    "Epoch 1: val_accuracy=0.8296, Epoch 50: val_accuracy=0.8355. "
    "ANN нь epoch бүрийн сургалтаар аяндаа боловсорч байдаг тул ансамблийн "
    "нэмэлт арга шаардлагагүй гэж үзэв.")

add_img(doc, "10_ann_history.png", 7.5,
        "10-р зураг. ANN-ийн сургалтын явц (accuracy болон loss per epoch)")

# ═══════════════════════════════════════════════════════════════
# IV. ҮР ДҮН
# ═══════════════════════════════════════════════════════════════
h1(doc, "IV", "ҮР ДҮН БА ШИНЖИЛГЭЭ")
h2(doc, "A", "Загваруудын гүйцэтгэлийн харьцуулалт")
add_para(doc,
    "Нийт 8 загварыг тестийн 2,943 дээжид үнэлж, Accuracy, F1, Precision, "
    "Recall болон ROC-AUC үзүүлэлтүүдийг тооцов. Тэнцвэргүй өгөгдлийг харгалзан "
    "F1 оноог гол харьцуулалтын үзүүлэлт болгов (1-р хүснэгт).")

# TABLE CAPTION (above)
tbl_cap = doc.add_paragraph()
tbl_cap.paragraph_format.alignment   = WD_ALIGN_PARAGRAPH.CENTER
tbl_cap.paragraph_format.space_after = Pt(2)
add_run(tbl_cap, "1-р хүснэгт. Загваруудын тестийн гүйцэтгэлийн харьцуулалт", size=9, italic=True)

tbl = doc.add_table(rows=9, cols=6)
tbl.style = 'Table Grid'
tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
tbl.autofit = False
_W = [2.38, 1.16, 0.90, 1.16, 0.94, 1.22]          # нийт 7.76 см — нэг баганад багтана
_mar = OxmlElement('w:tblCellMar')
for _side in ('left', 'right'):
    _m = OxmlElement('w:' + _side); _m.set(qn('w:w'), '40'); _m.set(qn('w:type'), 'dxa'); _mar.append(_m)
_look = tbl._tbl.tblPr.find(qn('w:tblLook'))
_look.addprevious(_mar) if _look is not None else tbl._tbl.tblPr.append(_mar)
for _i, _w in enumerate(_W):
    tbl.columns[_i].width = Cm(_w)
    for _c in tbl.columns[_i].cells: _c.width = Cm(_w)

headers = ["Загвар", "Accuracy", "F1", "Precision", "Recall", "ROC-AUC"]
data = [
    ["Decision Tree",        "0.8352", "0.5429", "0.6531", "0.4645", "0.8656"],
    ["SVM",                  "0.8376", "0.5210", "0.6878", "0.4194", "0.8686"],
    ["RIPPER",               "0.8012", "0.6050", "0.5203", "0.7226", "0.7963"],
    ["ANN",                  "0.8372", "0.5634", "0.6478", "0.4984", "0.8771"],
    ["Random Forest (DT)",   "0.8104", "0.5009", "0.5622", "0.4516", "0.8232"],
    ["Boosting (DT)",        "0.8366", "0.5344", "0.6683", "0.4452", "0.8698"],
    ["Bagging (SVM)",        "0.8393", "0.5331", "0.6870", "0.4355", "0.8688"],
    ["Bagging (RIPPER) *",   "0.8114", "0.6094", "0.5406", "0.6984", "0.8253"],
]

for ci, h in enumerate(headers):
    cell = tbl.rows[0].cells[ci]
    cell.paragraphs[0].clear()
    add_run(cell.paragraphs[0], h, size=6.5, bold=True)
    cell.paragraphs[0].paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER

for ri, row_data in enumerate(data):
    for ci, val in enumerate(row_data):
        cell = tbl.rows[ri+1].cells[ci]
        cell.paragraphs[0].clear()
        add_run(cell.paragraphs[0], val, size=7.5)
        align = WD_ALIGN_PARAGRAPH.LEFT if ci == 0 else WD_ALIGN_PARAGRAPH.CENTER
        cell.paragraphs[0].paragraph_format.alignment = align

note = doc.add_paragraph()
note.paragraph_format.space_before = Pt(2)
note.paragraph_format.space_after  = Pt(6)
add_run(note, "* F1 оноогоор шилдэг загвар", size=8, italic=True)

add_para(doc,
    "ANN (ROC-AUC=0.8771) болон SVM (Precision=0.6878) өндөр нарийвчлалтай бол "
    "RIPPER болон Bagging(RIPPER) нь recall=0.72 хүрч >50K классыг илүү их "
    "олж таних чадвартай. Тэнцвэргүй өгөгдөлд F1-г харвал Bagging(RIPPER) шилдэг.")
add_para(doc,
    "RIPPER-ийн recall өндөр байсны шалтгаан нь дүрмийн сурагчийн шинж чанараас "
    "үүдэлтэй. RIPPER нь >50K классыг тодорхойлох дүрмүүдийг шууд оновчилдог "
    "тул тухайн классын дээжийг алдахаас зайлсхийх хандлагатай байдаг. "
    "Харин SVM болон Decision Tree нь нийт нарийвчлалыг оновчилдог учраас "
    "цөөнх класс болох >50K-г бага онооддог. Өөрөөр хэлбэл, RIPPER нь "
    "'>50K-г алдахгүй байх' зорилгод илүү тохирсон загвар гэж хэлж болно.")

add_img(doc, "11_model_comparison.png", 7.5,
        "11-р зураг. Загваруудын гүйцэтгэлийн харьцуулалт")

h2(doc, "B", "Алдааны матриц (Confusion Matrix)")
add_para(doc,
    "12-р зурагт 8 загварын confusion matrix-уудыг харуулав. Хамгийн тод ялгаа: "
    "RIPPER болон Bagging(RIPPER) нь false negative буурсан — >50K ангийг "
    "алдах тохиолдол цөөн. Харин SVM, Decision Tree нь <=50K ангид илүү "
    "найдвартай боловч >50K-г олж тааних чадвар сул.")

add_img(doc, "12_confusion_matrices.png", 7.5,
        "12-р зураг. 8 загварын Confusion Matrix харьцуулалт")

h2(doc, "C", "ROC муруй")
add_para(doc,
    "13-р зурагт бүх загварын ROC муруйг нэг графикт харуулав. ANN (0.8771) "
    "болон SVM цувралууд хамгийн өндөр AUC-тай. RIPPER дангаараа (0.7963) "
    "хамгийн бага боловч Bagging RIPPER нь 0.8253 болж мэдэгдэхүйц сайжирсан "
    "нь ансамблийн нөлөөг тодотгож байна.")

add_img(doc, "13_roc_curves.png", 7.5,
        "13-р зураг. Бүх загварын ROC муруй (Test set)")

h2(doc, "D", "Шинж чанарын чухлын шинжилгээ")
add_para(doc,
    "Decision Tree загварын feature importance шинжилгээнд relationship (0.6004) "
    "болон education.num (0.3009) шинж чанарууд хамгийн өндөр нөлөөтэй, "
    "дараа нь age (0.0741), hours.per.week (0.0236) орж байна (14-р зураг). "
    "capital.gain болон capital.loss-ийн нөлөө 0 гарсан нь IQR шүүлтүүрээр "
    "эдгээр баганын тэгээс ялгаатай утгатай мөрүүд бүгд хасагдсантай холбоотой.")

add_img(doc, "14_feature_importance.png", 7.5,
        "14-р зураг. Decision Tree-ийн шинж чанарын чухлын шинжилгээ")

h2(doc, "E", "Spider диаграм")
add_para(doc,
    "15-р зурагт radar (spider) диаграмаар 8 загварыг 5 хэмжүүрээр нэгэн зэрэг "
    "харуулав. ANN нь бараг бүх хэмжүүрт тэгш гүйцэтгэлтэй. RIPPER нь recall "
    "хэмжүүрт давамгайлдаг боловч precision-д сул.")

add_img(doc, "15_spider_chart.png", 7.5,
        "15-р зураг. Spider/Radar диаграм — 8 загварын 5 хэмжүүрийн харьцуулалт")

# ═══════════════════════════════════════════════════════════════
# V. ДҮГНЭЛТ
# ═══════════════════════════════════════════════════════════════
h1(doc, "V", "ДҮГНЭЛТ")
add_para(doc,
    "Энэхүү судалгаагаар Adult Census Income өгөгдлийн санд 8 загварыг хэрэгжүүлж, "
    "дараах дүгнэлтэд хүрэв:")

items_conc = [
    "ANN нь хамгийн өндөр ROC-AUC (0.8771) үзүүлж, өгөгдлийн шугаман бус "
     "хамаарлыг сайн олж тогтоодог. Нарийвчлалаар Bagging (SVM) (0.8393) тэргүүлж, "
     "ANN-ийн нарийвчлал 0.8372 байв.",
    "Bagging(RIPPER) нь F1 (0.609) болон Recall (0.698) хамгийн өндөр. "
     ">50K классыг алдахгүй байх шаардлагатай бизнесийн асуудалд энэ загвар тохиромжтой.",
    "SVM нь Precision хамгийн өндөр (0.688) — >50K гэж таамагласан тохиолдол "
     "буруу байх нь хамгийн бага, өөрөөр хэлбэл худал эерэг (false positive) цөөн.",
    "RIPPER алгоритм нь accuracy-д хамгийн бага (0.801) боловч 39 дүрэм, "
     "156 нөхцөл бүхий ойлгомжтой тайлбарлалт өгсөн нь практик "
     "шийдвэр гаргалтад давуу тал болно.",
    "Ансамблийн аргууд ганц загварыг дийлэнхэд сайжруулсан. Онцгой "
     "анхаарал татсан зүйл бол Bagging(RIPPER)-ийн recall 0.70-с дээш байсан.",
    "IQR-г нормчлолын өмнө хийсэн нь зөв шийдвэр. Min-Max нормчлол нь "
     "min/max-д мэдрэмжтэй тул алга утга байхад масштаб гажуудана.",
]
for it in items_conc:
    bullet(doc, it)

add_para(doc,
    "Загвар сонгох зөвлөмж: хэрэв зорилго нь >50K орлоготой хүнийг аль болох "
    "олж илрүүлэх (recall чухал) бол Bagging(RIPPER); аль болох буруу "
    "таамаглал гаргахгүй байх (precision чухал) бол SVM; тайлбарлах "
    "боломжтой дүрэм шаардлагатай бол RIPPER; ерөнхий хамгийн тэнцвэртэй "
    "гүйцэтгэл хэрэгтэй бол ANN хамгийн тохиромжтой сонголт болно.",
    before=4)

# ═══════════════════════════════════════════════════════════════
# VI. ЦААШДЫН АЖИЛ
# ═══════════════════════════════════════════════════════════════
h1(doc, "VI", "ЦААШДЫН АЖИЛ")
add_para(doc, "Судалгааны ажлыг дараах чиглэлд үргэлжлүүлэх боломжтой:")

items_future = [
    "XGBoost, LightGBM зэрэг gradient boosting аргуудыг нэмж туршиж, одоогийн загваруудтай харьцуулах.",
    "SMOTE эсвэл class_weight тохиргоогоор ангиллын тэнцвэргүй байдлыг шийдвэрлэх.",
    "Optuna эсвэл GridSearchCV-аар гиперпараметрийн автомат оновчлол хийх.",
    "k-fold cross-validation нэвтрүүлж загварын тогтвортой байдлыг баталгаажуулах.",
    "RIPPER дүрмүүдийн бизнесийн тайлбарыг судалж бодлого боловсруулагчдад "
     "ойлгомжтой форматаар гаргах.",
]
for it in items_future:
    bullet(doc, it)

# ═══════════════════════════════════════════════════════════════
# ТАЛАРХАЛ
# ═══════════════════════════════════════════════════════════════
th = doc.add_paragraph()
th.paragraph_format.alignment    = WD_ALIGN_PARAGRAPH.LEFT
th.paragraph_format.space_before = Pt(6)
th.paragraph_format.space_after  = Pt(2)
add_run(th, "ТАЛАРХАЛ", size=10, bold=True)

add_para(doc,
    "Энэхүү судалгааны ажлыг гүйцэтгэхэд UCI Machine Learning Repository, "
    "sklearn, Keras болон wittgenstein нээлттэй эхийн сангуудыг ашигласанд "
    "хөгжүүлэгч бүлгүүдэд талархал илэрхийлье.", after=6)

# ═══════════════════════════════════════════════════════════════
# НОМ ЗҮЙ
# ═══════════════════════════════════════════════════════════════
nh = doc.add_paragraph()
nh.paragraph_format.alignment    = WD_ALIGN_PARAGRAPH.LEFT
nh.paragraph_format.space_before = Pt(4)
nh.paragraph_format.space_after  = Pt(2)
add_run(nh, "НОМ ЗҮЙ", size=10, bold=True)

refs = [
    "[1] D. Dua and C. Graff, UCI Machine Learning Repository, University of California, "
     "Irvine, CA, 2019. Available: http://archive.ics.uci.edu/ml",
    "[2] L. Breiman, Random forests, Machine Learning, vol. 45, no. 1, pp. 5-32, 2001.",
    "[3] C. Cortes and V. Vapnik, Support-vector networks, Machine Learning, "
     "vol. 20, no. 3, pp. 273-297, 1995.",
    "[4] W. W. Cohen, Fast effective rule induction, in Proc. 12th Int. Conf. Machine "
     "Learning, 1995, pp. 115-123.",
    "[5] Y. LeCun, Y. Bengio, and G. Hinton, Deep learning, Nature, vol. 521, "
     "pp. 436-444, 2015.",
    "[6] L. Breiman, Bagging predictors, Machine Learning, vol. 24, no. 2, "
     "pp. 123-140, 1996.",
    "[7] F. Pedregosa et al., Scikit-learn: Machine learning in Python, "
     "J. Machine Learning Research, vol. 12, pp. 2825-2830, 2011.",
    "[8] F. Chollet et al., Keras. Available: https://keras.io, 2015.",
    "[9] R. Kohavi, Scaling up the accuracy of Naive-Bayes classifiers, "
     "in Proc. KDD, 1996, pp. 202-207.",
]
for ref in refs:
    rp = doc.add_paragraph()
    rp.paragraph_format.alignment         = WD_ALIGN_PARAGRAPH.JUSTIFY
    rp.paragraph_format.space_after       = Pt(2)
    rp.paragraph_format.left_indent       = Pt(14)
    rp.paragraph_format.first_line_indent = Pt(-14)
    add_run(rp, ref, size=9)

doc.save(OUTPUT)
print("Saved:", OUTPUT)
