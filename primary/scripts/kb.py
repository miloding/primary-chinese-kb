"""共享CSV读取与目标表进度定位。Python 3.9+，仅标准库。"""
from pathlib import Path
import csv,re
ROOT=Path(__file__).resolve().parents[2]
BOOKS=[str(g)+s for g in range(1,7) for s in 'AB']
def read_csv(relative):
    with (ROOT/relative).open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def character_rows():return read_csv('primary/data/characters/recognition_all.csv')+read_csv('primary/data/characters/writing_all.csv')
def parse_progress(value):
    m=re.fullmatch(r'([1-6][AB])-U([1-8])',value.upper())
    if not m:raise ValueError('进度格式应为 3A-U2；A上册、B下册。')
    book,unit=m.group(1),int(m.group(2))
    maxunit=max(int(x['unit']) for x in read_csv('primary/data/units/all_units.csv') if x['book']==book)
    if unit>maxunit:raise ValueError(f'{book}当前记录只有{maxunit}个单元。')
    return book,unit
def at_or_before(row,book,unit):return BOOKS.index(row['book'])<BOOKS.index(book) or row['book']==book and int(row['unit'])<=unit
def is_han(c):return '\u3400'<=c<='\u9fff' or '\uf900'<=c<='\ufaff' or '\U00020000'<=c<='\U000323af'
