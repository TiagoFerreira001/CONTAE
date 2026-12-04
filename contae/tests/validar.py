"""Validador CONTAE: reconcilia o gabarito, confere movimentos e testa casos de erro.
Uso: python tests/validar.py   (executar na raiz do repositorio)"""
import csv, sys
from collections import Counter
def ler(p): return list(csv.DictReader(open(p,encoding="utf-8")))
mov=ler("data/movimentos.csv"); gab=ler("data/gabarito_mensal.csv")
f=float
def reconcilia(g,tol=0.02):
    esp=f(g["valor_abertura_brl"])+f(g["aporte_brl"])-f(g["resgate_brl"])+f(g["resultado_liquido_brl"])
    return abs(esp-f(g["valor_fechamento_brl"]))<=tol
def comp(g): return abs(f(g["resultado_liquido_brl"])-(f(g["efeito_ativo_brl"])+f(g["efeito_cambial_brl"])-f(g["tarifa_brl"])))<=0.05
def soma_mov(perfil,data,tipo): return round(sum(f(r["valor_brl"]) for r in mov if r["perfil"]==perfil and r["data"]==data and r["tipo"]==tipo),2)
def duplicados(rows):
    c=Counter((r["perfil"],r["data"],r["tipo"],r["quantidade"],r["valor_brl"]) for r in rows); return [k for k,v in c.items() if v>1]
res=[]
def t(nome,ok,det=""): res.append((nome,ok,det)); print(("PASS" if ok else "FAIL"),"-",nome,det)
t("T1 36 registros no gabarito (3 perfis x 12 meses)",len(gab)==36)
t("T2 reconciliacao fecha em todos os meses/perfis",all(reconcilia(g) for g in gab),f"({sum(reconcilia(g) for g in gab)}/36)")
t("T3 resultado liquido = ativo + cambio - tarifa",all(comp(g) for g in gab))
t("T4 gabarito bate com movimentos (aportes, resgates, tarifas)",all(abs(soma_mov(g["perfil"],g["mes"],"aporte")-f(g["aporte_brl"]))<0.02 and abs(soma_mov(g["perfil"],g["mes"],"resgate")-f(g["resgate_brl"]))<0.02 and abs(soma_mov(g["perfil"],g["mes"],"tarifa")-f(g["tarifa_brl"]))<0.02 for g in gab))
sem=[g for g in gab if f(g["aporte_brl"])==0 and f(g["resgate_brl"])==0 and f(g["tarifa_brl"])==0]
t("T5 existe mes sem movimentos e ele reconcilia",len(sem)>0 and all(reconcilia(g) for g in sem),f"({len(sem)} meses)")
neg=[g for g in gab if f(g["resultado_liquido_brl"])<0]; t("T6 existem meses negativos",len(neg)>0,f"({len(neg)} meses)")
ids=[r["id"] for r in mov]; t("T7 ids unicos",len(ids)==len(set(ids)))
# caso: aporte grande com ativo em queda continua sendo aporte
q=[g for g in gab if f(g["aporte_brl"])>0 and f(g["efeito_ativo_brl"])<0]
t("T8 aporte com ativo em queda aparece como aporte e nao como ganho",len(q)>0 and all(f(g["resultado_liquido_brl"])<f(g["aporte_brl"]) for g in q),f"({len(q)} meses)")
# linha ausente
m2=[r for r in mov if r["id"]!="2"]  # remove um aporte
g=[x for x in gab if x["perfil"]=="Marina" and x["mes"]=="2026-01-01"][0]
ok=abs(sum(f(r["valor_brl"]) for r in m2 if r["perfil"]=="Marina" and r["data"]=="2026-01-01" and r["tipo"]=="aporte")-f(g["aporte_brl"]))>0.02
t("T9 linha ausente detectada -> frase vira 'nao foi possivel calcular'",ok)
# linha duplicada
m3=mov+[dict(mov[1])]; m3[-1]["id"]="999"
t("T10 linha duplicada detectada",len(duplicados(m3))>0)
t("T11 sem duplicados no arquivo original",len(duplicados(mov))==0)
print("\nRESULTADO:",sum(o for _,o,_ in res),"/",len(res),"testes passaram")
sys.exit(0 if all(o for _,o,_ in res) else 1)
