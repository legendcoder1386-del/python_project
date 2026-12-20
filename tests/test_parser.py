from voice.number_converter import convert_numbers
from voice.command_parser import parse_command
def test_digits(): assert convert_numbers("۱۲۳") == "123"
def test_compound_number(): assert convert_numbers("بیست و پنج") == "25"
def test_large_number(): assert convert_numbers("هزار و دویست") == "1200"
def test_speech_examples():
 for phrase, expected in [("دو به اضافه دو","2+2"),("بیست منهای پنج","20-5"),("پنج ضربدر هشت","5*8"),("صد تقسیم بر چهار","100/4"),("پرانتز باز پنج به اضافه سه پرانتز بسته ضربدر دو","(5+3)*2"),("دو به توان سه","2**3")]:
  assert parse_command(phrase)==expected
