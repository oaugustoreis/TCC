import json,subprocess,os
K6='/tmp/k6dl/k6-v2.0.0-linux-amd64/k6'
tok={('tradicional',3):(83930,27,32),('tradicional',2):(79306,25,27),('modular',3):(68378,16,22),('modular',2):(68509,16,21),('tradicional',1):(83598,25,28),('modular',1):(68179,16,18)}
out=[]
for s in ['tradicional','modular']:
  for r in (1,2,3):
    d=f'/tmp/m2/runs/M2-{s}-r{r}'
    p=subprocess.run(['diff','-ruN','/tmp/m/pristine/'+s,d+'/'+s],capture_output=True,text=True).stdout
    files=set();add=rem=0
    for l in p.splitlines():
        if l.startswith('diff '): files.add(l.split()[-1])
        elif l.startswith('+') and not l.startswith('+++'): add+=1
        elif l.startswith('-') and not l.startswith('---'): rem+=1
    v=subprocess.run(['node','/tmp/m/base/scripts/validacao/validar-manutencao.mjs','--raiz',d,'--tarefa','M2','--suite',s,'--k6',K6,'--api-base','/tmp/m/base/api/server.js'],capture_output=True,text=True)
    try: j=json.loads(v.stdout.strip().splitlines()[-1])
    except Exception: j={'erro':(v.stdout+v.stderr)[-300:]}
    t=tok[(s,r)]
    out.append(dict(suite=s,rep=r,arquivos=len(files),churn=add+rem,tokens=t[0],tool_uses=t[1],duracao_s=t[2],validacao=j))
    print(s,r,len(files),add+rem,t,json.dumps(j)[:260],flush=True)
json.dump(out,open('/tmp/m2/resultado.json','w'),indent=1,ensure_ascii=False)
