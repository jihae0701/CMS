import zipfile,re,sys,html
src,dst=sys.argv[1],sys.argv[2]
zi=zipfile.ZipFile(src); zo=zipfile.ZipFile(dst,"w")
EQ={"A= {a_{1} it^{2} + {a_{2} it^{2} + {a_{3} it^{2} + it CDOTS it + {a_{10} it^{2}":"A= {a_{1}}^{2} + {a_{2}}^{2} + {a_{3}}^{2} + it CDOTS it + {a_{10}}^{2}",
"CDOTS + LEFT ( {1} over {n} - {1} over {n+1} RIGHT ) RIGHT }":"LEFT . CDOTS + LEFT ( {1} over {n} - {1} over {n+1} RIGHT ) RIGHT }",
"a_{n+1} ={a_{n}it ^{2} -n":"a_{n+1} ={a_{n}}^{2} -n"}
EQ.update({
"log_3 12=2.timestimestimes":"log_3 12=2. times times times",
"= 1over4 LEFT (  1overn - 1overn+1 RIGHT )":"= {1} over {4} LEFT ( {1} over {n} - {1} over {n+1} RIGHT )",
"sum _{ k=1} ^{n }a_k = 1over4 sum _{ k=1} ^{n } LEFT ( 1overk - 1overk+1 RIGHT )":"sum _{ k=1} ^{n }a_k = {1} over {4} sum _{ k=1} ^{n } LEFT ( {1} over {k} - {1} over {k+1} RIGHT )",
"= 1over2 LEFT ( 1over2n-1 - 1over2n+1 RIGHT )":"= {1} over {2} LEFT ( {1} over {2n-1} - {1} over {2n+1} RIGHT )",
"sum _{ k=1} ^{n }a_k = 1over2 sum _{ k=1} ^{n } LEFT ( 1over2k-1 - 1over2k+1 RIGHT )":"sum _{ k=1} ^{n }a_k = {1} over {2} sum _{ k=1} ^{n } LEFT ( {1} over {2k-1} - {1} over {2k+1} RIGHT )",
"= 1over2 LEFT { LEFT ( 1- 1over3 RIGHT )+ LEFT ( 1over3 - 1over5 RIGHT )+ LEFT ( 1over5 - 1over7 RIGHT )\r\n+ it CDOTS it + LEFT ( 1over2n-1 - 1over2n+1 RIGHT ) RIGHT }":"= {1} over {2} LEFT { LEFT ( 1- {1} over {3} RIGHT ) + LEFT ( {1} over {3} - {1} over {5} RIGHT ) + LEFT ( {1} over {5} - {1} over {7} RIGHT ) + it CDOTS it + LEFT ( {1} over {2n-1} - {1} over {2n+1} RIGHT ) RIGHT }",
"= 1over2 LEFT ( 1- 1over2n+1 RIGHT ) = n over2n+1":"= {1} over {2} LEFT ( 1- {1} over {2n+1} RIGHT ) = {n} over {2n+1}",
"= 2overn(n+1) =2 LEFT ( 1overn - 1overn+1 RIGHT )":"= {2} over {n(n+1)} =2 LEFT ( {1} over {n} - {1} over {n+1} RIGHT )",
" =2 sum _{ k=1} ^{n } LEFT ( 1overk - 1overk+1 RIGHT )":" =2 sum _{ k=1} ^{n } LEFT ( {1} over {k} - {1} over {k+1} RIGHT )",
"=2 LEFT ( 1- 1overn+1 RIGHT )":"=2 LEFT ( 1- {1} over {n+1} RIGHT )",
"= 2n overn+1":"= {2n} over {n+1}",
"= 1over{1+2+3+ it CDOTS it +n} ":"= {1} over {1+2+3+ it CDOTS it +n} ",
" = 1over{(2n)^2 -1} = 1over{(2n-1)(2n+1)}":" = {1} over {(2n)^2 -1} = {1} over {(2n-1)(2n+1)}",
})
def split187(x):
    k=x.find("<hp:t>  (주어진 수열의 일반항을 </hp:t>")
    if k<0: return x
    a=x.rfind("<hp:p ",0,k); hp=x[a:x.find(">",a)+1]
    ls=x.find("<hp:linesegarray>",k); le=x.find("</hp:linesegarray>",ls)+len("</hp:linesegarray>")
    seg=x[ls:le]; cnt["split"]=1
    return x[:k]+"</hp:run>"+seg+"</hp:p>"+hp+'<hp:run charPrIDRef="11"><hp:t>주어진 수열의 일반항을 </hp:t>'+x[k+len("<hp:t>  (주어진 수열의 일반항을 </hp:t>"):]
cnt={"cp":0,"eq":0,"w":0}
def endnote(m):
    s=m.group(0)
    i=s.find("<hp:p ",s.find("<hp:subList")); j=s.find("</hp:p>",i)
    a=s[i:j]; b=a.replace('charPrIDRef="39"','charPrIDRef="11"').replace('charPrIDRef="58"','charPrIDRef="11"')
    b2=re.sub(r"<hp:t>\s*답\.\s*","<hp:t> 정답 ",b,count=1); cnt["dap"]=cnt.get("dap",0)+(b2!=b); b=b2
    cnt["cp"]+=a!=b
    return s[:i]+b+s[j:]
for it in zi.infolist():
    d=zi.read(it.filename)
    if re.match(r"Contents/section\d+\.xml",it.filename):
        x=d.decode()
        x=re.sub(r"<hp:endNote\b.*?</hp:endNote>",endnote,x,flags=re.S)
        for k,v in EQ.items():
            n=x.count(html.escape(k,quote=False)); cnt["eq"]+=n
            x=x.replace(html.escape(k,quote=False),html.escape(v,quote=False))
        x=split187(x)
        cnt["w"]+=x.count("구하여라."); x=x.replace("구하여라.","구하시오.")
        d=x.encode()
    zo.writestr(it,d,compress_type=it.compress_type)
zo.close(); print(cnt)
