import json,re,collections
P='/tmp/claude-0/s/143653487657/scratchpad/ns1/items.json'
d=json.load(open(P)); c=collections.Counter()
for x in d:
    if '확통' in x['src']: x['unit']='확통'; c[x['unit']]+=1; continue
    # 문제 글(보기·해설 앞) = 첫 두세 줄
    q=x['q']; h='\n'.join(q.split('\n')[:3])
    if re.search(r'이차함수|최댓값|최솟값',h) and re.search('이차함수',h) and not re.search('부등식',h): u='이차함수'
    elif re.search(r'부등식',h): u='부등식'
    elif re.search(r'삼차|사차|연립|omega|세 근|허근|이차방정식|x ?\^ ?\{?3|x ?\^ ?\{?4|근이|두 근',h) and not re.search(r'원\s|직선|좌표|두 점|삼각형',h): u='방정식'
    elif re.search(r'좌표|직선|두 점|세 점|원 |원의|평행이동|대칭이동|점 ',h): u='도형(공통수학2)'
    else: u='?'
    x['unit']=u; c[u]+=1
json.dump(d,open(P,'w'),ensure_ascii=False,indent=1); print(c,len(d))
