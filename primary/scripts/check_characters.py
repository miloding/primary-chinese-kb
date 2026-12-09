"""按教材目标表进度比对句中字形；不推断孩子掌握或句内读音。"""
import argparse,json,sys
from kb import *
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('progress');p.add_argument('text');p.add_argument('--all',action='store_true',help='同时列出已列入目标表的字')
    a=p.parse_args()
    try:book,unit=parse_progress(a.progress)
    except ValueError as e:p.error(str(e))
    rows=character_rows();before=[r for r in rows if at_or_before(r,book,unit)]
    seen={r['character'] for r in before};writing={r['character'] for r in before if r['table']=='writing'};all_glyphs={r['character'] for r in rows}
    text_glyphs=list(dict.fromkeys(c for c in a.text if is_han(c)))
    categories={'已列写字目标':[c for c in text_glyphs if c in writing],'已列识字或新读音目标但未列写字目标':[c for c in text_glyphs if c in seen-writing],'目标表在该进度后列入':[c for c in text_glyphs if c in all_glyphs-seen],'十二册目标表未收录':[c for c in text_glyphs if c not in all_glyphs]}
    if not a.all:categories={k:v for k,v in categories.items() if k not in ['已列写字目标','已列识字或新读音目标但未列写字目标']}
    result=dict(进度=f'{book}-U{unit}',统计单位='去重字形；忽略标点、数字和拉丁字母',结果=categories,限制='仅对照现有目标表，不能据此认定孩子不认识、真实掌握或整句超纲；不自动判断句内读音。',累计涉及早期版册次=sorted({r['book'] for r in before if r['edition_status'].startswith('early_')}))
    print(json.dumps(result,ensure_ascii=False,indent=2))
if __name__=='__main__':
    if hasattr(sys.stdout,'reconfigure'):sys.stdout.reconfigure(encoding='utf-8')
    main()
