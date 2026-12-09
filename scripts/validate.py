"""公开仓数据一致性检查。仅Python标准库，仓库根目录或任意目录均可运行。"""
from pathlib import Path
import csv,json,re,sys,collections
ROOT=Path(__file__).resolve().parents[1]
def rows(rel):
    p=ROOT/rel
    assert p.read_bytes().startswith(b'\xef\xbb\xbf'),f'CSV缺少UTF-8 BOM: {rel}'
    with p.open(encoding='utf-8-sig',newline='') as f:
        r=csv.DictReader(f);assert len(r.fieldnames)==len(set(r.fieldnames)),rel
        data=list(r);assert all(None not in x and all(v is not None for v in x.values()) for x in data),rel
        return data
def main():
    m=json.loads((ROOT/'release.json').read_text('utf-8'));c=m['counts'];books=[str(g)+s for g in range(1,7) for s in 'AB']
    rs=rows('primary/data/characters/recognition_all.csv');ws=rows('primary/data/characters/writing_all.csv');cs=rs+ws;vs=rows('primary/data/words/all_words.csv')
    assert len(rs)==c['recognition']==3161 and len(ws)==c['writing']==2500 and len(vs)==c['appendix_words']==2197
    ids={r['entry_id'] for r in cs};assert len(ids)==len(cs)==5661
    assert len({r['entry_id'] for r in vs})==2197
    assert sum(r['word_count']=='2' for r in cs)==5425
    assert sum(r['word_status']=='exception' for r in cs)==236
    assert sum(r['blue_new_pronunciation']=='true' for r in cs)==161
    assert all(r['character'] and r['pronunciation'] and r['meaning'] for r in cs)
    assert all(int(r['word_count'])==sum(bool(r[f'word_{n}']) for n in [1,2]) for r in cs)
    assert all(r['character'] in r[f'word_{n}'] for r in cs for n in [1,2] if r[f'word_{n}'])
    for r in cs+vs:
        assert r['book'] in books and 1<=int(r['unit'])<=8
        assert (r['edition_status']=='early_version_pending_formal_comparison')==(r['book'] in ['4B','5B','6B'])
    for b in books:
        for kind,allrows in [('recognition',rs),('writing',ws)]:assert rows(f'primary/data/characters/{kind}_{b}.csv')==[r for r in allrows if r['book']==b]
        assert rows(f'primary/data/words/words_{b}.csv')==[r for r in vs if r['book']==b]
    lessons=rows('primary/data/units/all_units.csv');lessonids={r['lesson_id'] for r in lessons}
    assert all(r['lesson_id'] in lessonids for r in cs)
    assert all(not r['lesson_id'] or r['lesson_id'] in lessonids for r in vs)
    assert len(rows('primary/data/curriculum/books.csv'))==12
    assert len(rows('bridge/character_progression.csv'))==len({r['character'] for r in cs})==3009
    assert len(rows('bridge/pronunciation_progression.csv'))==len({(r['character'],r['pronunciation']) for r in cs})==3171
    assert all(r['first_record_entry'] in ids for r in rows('bridge/character_progression.csv'))
    assert len(rows('bridge/book_progression.csv'))==12
    for rel,count in [('required_recitations',68),('daily_accumulation',84),('poetry_reading',10)]:assert len(rows(f'applications/recitation/{rel}.csv'))==count
    gs=rows('applications/gardens/gardens.csv');cols=rows('applications/gardens/columns.csv');assert len(gs)==84 and len(cols)==356
    assert len({g['garden_id'] for g in gs})==84 and len({x['column_id'] for x in cols})==356
    assert sum(x['scope']=='adjacent_speaking_or_writing' for x in cols)==23
    assert all(x['garden_id'] in {g['garden_id'] for g in gs} for x in cols)
    assert not (ROOT/'primary/data/review/user_choices.csv').exists(),'私人协作候选不进入公开版'
    assert m['review_layer']=='private_not_published'
    forbidden_ext={'.pdf','.jpg','.jpeg','.png','.zip','.ndjson','.sqlite','.env'}
    textfiles=[];links=0
    for p in ROOT.rglob('*'):
        if not p.is_file() or '.git' in p.parts or '__pycache__' in p.parts:continue
        assert p.suffix.lower() not in forbidden_ext,p
        assert p.stat().st_size<20_000_000,p
        # Windows保留名使英语参考仓无法checkout；公开版路径必须跨平台可用。
        assert all(part.split('.')[0].upper() not in {'CON','PRN','AUX','NUL',*[f'COM{i}' for i in range(1,10)],*[f'LPT{i}' for i in range(1,10)]} for part in p.relative_to(ROOT).parts),p
        if p.suffix in ['.md','.csv','.json','.cff'] or p.name in ['LICENSE','LICENSE-DATA']:
            text=p.read_text('utf-8-sig');textfiles.append(p)
            assert not re.search(r'(?<![A-Za-z])[A-Za-z]:[\\/]|github_pat_[A-Za-z0-9_]+|gh[pousr]_[A-Za-z0-9]{20,}|pan\.quark\.cn|account_id=',text),f'公开文本含路径/凭据/私有分享: {p}'
            if p.suffix=='.csv':assert not re.search(r'PDF\s*(?:第)?\d+',text),f'CSV含PDF页码: {p}'
            if p.suffix=='.md':
                for target in re.findall(r'(?<!!)\[[^\]]+\]\(([^\s)]+)(?:\s+"[^\"]*")?\)',text):
                    if target.startswith(('http://','https://','#','mailto:')):continue
                    target=target.split('#')[0];assert (p.parent/target).exists(),f'无效链接: {p}: {target}';links+=1
    print(json.dumps(dict(result='passed',character_entries=len(cs),appendix_words=len(vs),gardens=len(gs),garden_columns=len(cols),review_layer='private_not_published',csv_files=len(list(ROOT.rglob('*.csv'))),checked_text_files=len(textfiles),local_markdown_links=links,scope='structure_counts_ids_exports_and_publication_boundaries_only_not_teacher_review'),ensure_ascii=False,indent=2))
if __name__=='__main__':
    if hasattr(sys.stdout,'reconfigure'):sys.stdout.reconfigure(encoding='utf-8')
    main()
