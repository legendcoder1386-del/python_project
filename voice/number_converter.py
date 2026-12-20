import re

DIGITS = str.maketrans("۰۱۲۳۴۵۶۷۸۹٠١٢٣٤٥٦٧٨٩", "01234567890123456789")
ONES = {"صفر":0,"یک":1,"یه":1,"دو":2,"سه":3,"چهار":4,"پنج":5,"شش":6,"شیش":6,"هفت":7,"هشت":8,"نه":9,"ده":10,"یازده":11,"دوازده":12,"سیزده":13,"چهارده":14,"پانزده":15,"شانزده":16,"هفده":17,"هجده":18,"نوزده":19}
TENS={"بیست":20,"سی":30,"چهل":40,"پنجاه":50,"شصت":60,"هفتاد":70,"هشتاد":80,"نود":90}
SCALES={"صد":100,"یکصد":100,"دویست":200,"سیصد":300,"چهارصد":400,"پانصد":500,"ششصد":600,"هفتصد":700,"هشتصد":800,"نهصد":900}

def words_to_number(words):
    total=group=0
    for w in words:
        if w == "و": continue
        if w in ONES: group+=ONES[w]
        elif w in TENS: group+=TENS[w]
        elif w in SCALES: group+=SCALES[w]
        elif w in ("هزار",): total+=(group or 1)*1000; group=0
        else: return None
    return total+group

def convert_numbers(text):
    text=text.translate(DIGITS).replace("‌"," ")
    tokens=re.findall(r"[\w.]+|[^\w\s]", text, flags=re.UNICODE)
    out=[]; group=[]
    def flush():
        if group:
            n=words_to_number(group)
            if n is None: out.extend(group)
            else: out.append(str(n))
            group.clear()
    for token in tokens:
        if token in ONES or token in TENS or token in SCALES or token in ("هزار", "و"): group.append(token)
        else:
            flush(); out.append(token)
    flush()
    return " ".join(out)
