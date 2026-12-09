"""查询独立识字/写字/附录词语表；Python 3.9+，无需外部依赖。"""
import argparse,json,sys
from kb import *
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--book',choices=BOOKS);p.add_argument('--unit',type=int);p.add_argument('--kind',choices=['all','recognition','writing','words'],default='all');p.add_argument('--character');p.add_argument('--word');p.add_argument('--limit',type=int,default=20,help='默认展示20项，0为全部')
    a=p.parse_args()
    if a.limit<0:p.error('limit不可为负数')
    rs=[]
    if a.kind!='words' and not a.word:rs+=character_rows()
    if a.kind in ['all','words'] and not a.character:rs+=read_csv('primary/data/words/all_words.csv')
    if a.book:rs=[r for r in rs if r['book']==a.book]
    if a.unit is not None:rs=[r for r in rs if int(r['unit'])==a.unit]
    if a.kind in ['recognition','writing']:rs=[r for r in rs if r.get('table')==a.kind]
    if a.character:rs=[r for r in rs if r.get('character')==a.character]
    if a.word:rs=[r for r in rs if r.get('word')==a.word]
    print(json.dumps(dict(匹配总数=len(rs),展示条数=min(len(rs),a.limit) if a.limit else len(rs),数据=rs[:a.limit] if a.limit else rs),ensure_ascii=False,indent=2))
if __name__=='__main__':
    if hasattr(sys.stdout,'reconfigure'):sys.stdout.reconfigure(encoding='utf-8')
    main()
