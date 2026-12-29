import json,re,collections
P='/tmp/claude-0/s/143653487657/scratchpad/ns1/items.json'
d=json.load(open(P))
OV={}
for k,v in {'부등식':'과천고-9 과천고-11 동안고-11 백영고-10 백영고-22 용인외대부고-1 용인외대부고-8 용인외대부고-9 용인외대부고-16 평촌고-15',
 '방정식':'군포고-18 군포고-23 용인외대부고-2 용인외대부고-3 용인외대부고-15 용인외대부고-17 평촌고-10 충훈고-7',
 '이차방정식·복소수':'동산고-15 중동고-1 동안고-19 군포고-19','인수분해':'백영고-15',
 '도형(공통수학2)':'백영고-21 수리고-17 현대고-8 충훈고-20 군포고-1 군포고-17 동안고-1 백운고-13 성문고-4 평촌고-1 평촌고-4 평촌고-17 현대고-1 '+' '.join(f'용인외대부고-{i}' for i in (4,5,6,7,10,11,12,13,14,18,19,20,21,22,23,24))}.items():
    for x in v.split(): OV[x]=k
for x in d:
    s=x['id'].split('_')[-1]
    if s in OV: x['unit']=OV[s]
    q=x['q']; q=re.sub(r'^(\[그림\])?\[표\]\n(.*\n)*?기말\n\d+\.\d점\n','',q) if '용인' in s else q
    x['q']=q
c=collections.Counter(x['unit'] for x in d); print(c,[x['id'] for x in d if x['unit']=='?'])
sch=[]; [sch.append(x['src']) for x in d if x['src'] not in sch]
note='2024 1학년 1학기 기말 15개교(옛 교육과정 고등수학(상), 여러 가지 방정식~원의 방정식) + 중동고 2학년 확률과 통계 1개. q는 문제 글(해설이 있으면 이어서), ans는 원문 정답(검산 전), unit은 낱말로 가른 대략값. 그림은 [그림] 표시만 있음(원본 hwp는 저장소에 두지 않음).'
json.dump(dict(note=note,files=sch,items=d),open('/home/user/CMS/유형문제집/원본/수학상_내신_2024_1학기기말_15개교.json','w'),ensure_ascii=False,indent=1)
