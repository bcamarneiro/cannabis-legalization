# Caixa de um clube de 400 membros (Anexo A). Leitura principal: a linha anual
# «Infraestrutura» é a amortização/renovação do equipamento comprado no arranque.
import sys
LEITURA = sys.argv[1] if len(sys.argv)>1 else "amortizacao"   # ou "duplo"
cen = {
 "favoravel":    dict(C=280600, R=25500, infra=30000, var=26000, fund=(150,80,40), ramp=12, capex=60000, pre=(40000,15000,9500,4500)),
 "central":      dict(C=343900, R=31250, infra=40000, var=34000, fund=(125,65,30), ramp=15, capex=75000, pre=(45000,19500,12000,6000)),
 "desfavoravel": dict(C=407200, R=37000, infra=50000, var=42000, fund=(100,50,20), ramp=18, capex=90000, pre=(50000,24000,14500,7500)),
}
# capex = adaptações (20-30k) + equipamento (40-60k), tabela «Fase de Arranque»; renda, licenças e seguros vêm dos custos correntes
# pre = 6 meses até à 1.ª distribuição: salários equipa reduzida (Passo 2), cultivo sem infra/2, fixos/2, compliance sem testes/2
# var = energia + insumos + sementes (escalam com membros na rampa)
for k,c in cen.items():
    nb,np_,no = c["fund"]; F=nb+np_+no
    caixa_f = nb*250+np_*500+no*1000; cred_tot = nb*300+np_*650+no*1400
    p = c["C"]/4800; pg = p-30
    infra_caixa = c["infra"] if LEITURA=="duplo" else 0
    fixo_m = (c["C"]-c["R"]-c["infra"]-c["var"]+infra_caixa)/12
    saldo = -(c["capex"]+sum(c["pre"])); minimo=saldo; mmin=0
    restos=[nb*300, np_*650, no*1400]; ritmo=[300/12,650/18,1400/24]; ns=[nb,np_,no]
    for m in range(1,121):
        N=min(400, F+(400-F)*m/c["ramp"])
        cred=0
        for i in range(3):
            u=min(ritmo[i],pg)*ns[i]; u=min(u,restos[i]); restos[i]-=u; cred+=u
        fluxo = N*p - cred - fixo_m - c["var"]*N/400/12
        saldo+=fluxo
        if saldo<minimo: minimo,mmin=saldo,m
        if m in (12,18,24,36,60,120): print(f"  {k} m{m} N={N:.0f} saldo={saldo:,.0f} fluxo={fluxo:,.0f}")
    print(f"{k}: F={F} caixa_fund={caixa_f:,} cred={cred_tot:,} p={p:.1f} pg={pg:.1f} capex={c['capex']:,} pre={sum(c['pre']):,} PICO={-minimo:,.0f} no mes {mmin}")
