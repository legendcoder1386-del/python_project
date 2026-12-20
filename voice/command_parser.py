import re
from .number_converter import convert_numbers

REPLACEMENTS={"به اضافه":"+","جمع":"+","بعلاوه":"+","منهای":"-","منها":"-","ضربدر":"*","ضرب در":"*","تقسیم بر":"/","تقسیم":"/","به توان":"**","توان":"**","پرانتز باز":"(","پرانتز بسته":")","ریشه دوم":"sqrt ","جذر":"sqrt ","سینوس":"sin ","کسینوس":"cos ","تانژانت":"tan ","لگاریتم طبیعی":"ln ","لگاریتم":"log ","پی":"pi","عدد ای":"e","ممیز":".","اعشار":"."}
def parse_command(text):
    text=convert_numbers(text.lower().strip())
    for phrase, symbol in sorted(REPLACEMENTS.items(), key=lambda x:-len(x[0])):
        text=text.replace(phrase,symbol)
    text=re.sub(r"\s*([+*/()%])\s*",r"\1",text)
    text=re.sub(r"(?<!\*)\s+-\s*", "-",text)
    text=re.sub(r"\s+", " ",text).strip()
    return text
