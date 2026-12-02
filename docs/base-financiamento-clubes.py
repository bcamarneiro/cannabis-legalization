# Caixa de um clube de 400 membros (Anexo A). Ver docs/base-financiamento-clubes.md.
# Uso: python3 docs/base-financiamento-clubes.py [duplo]
#   leitura principal: a linha anual «Infraestrutura» é a amortização do equipamento do arranque (não sai em caixa)
#   duplo: a linha anual também sai em caixa
import sys

CEN = {
    # C: custo anual com reserva; R: reserva; infra: linha anual de infra-estrutura;
    # var: energia + insumos + sementes a 400 membros; fund: (bronze, prata, ouro);
    # ramp: meses até 400 membros; capex: adaptações + equipamento;
    # pre: 6 meses até à 1.ª distribuição (salários, cultivo/2, fixos/2, conformidade sem testes/2, testes da 1.ª colheita)
    "favoravel":    dict(C=280600, R=25500, infra=30000, var=26000, fund=(150, 80, 40), ramp=12, capex=60000,
                         pre=(40000, 15000, 9500, 4500, 1500)),
    "central":      dict(C=343900, R=31250, infra=40000, var=34000, fund=(125, 65, 30), ramp=15, capex=75000,
                         pre=(45000, 19500, 12000, 6000, 2550)),
    "desfavoravel": dict(C=407200, R=37000, infra=50000, var=42000, fund=(100, 50, 20), ramp=18, capex=90000,
                         pre=(50000, 24000, 14500, 7500, 3600)),
}
FONTES_SEM_SUBSIDIO = 15000 + 40000  # crowdfunding + crédito cooperativo do mix do anexo
SUBSIDIO = 75000


def corre(c, duplo=False, ramp=None, alvo=400, quota=None, meses=120):
    nb, np_, no = c["fund"]
    F = nb + np_ + no
    p = quota if quota else c["C"] / 4800          # quota que cobre o custo com reserva a 400 membros
    infra_caixa = c["infra"] if duplo else 0
    fixo_m = (c["C"] - c["R"] - c["infra"] - c["var"] + infra_caixa) / 12
    ramp = ramp or c["ramp"]
    saldo = -(c["capex"] + sum(c["pre"]))
    serie = [saldo]
    restos = [nb * 300, np_ * 650, no * 1400]
    ritmo = [300 / 12, 650 / 18, 1400 / 24]          # o crédito paga a quota inteira, ao ritmo do quadro
    ns = [nb, np_, no]
    for m in range(1, meses + 1):
        N = min(alvo, F + (alvo - F) * m / ramp)
        cred = 0
        for i in range(3):
            u = min(ritmo[i] * ns[i], restos[i])
            restos[i] -= u
            cred += u
        saldo += N * p - cred - fixo_m - c["var"] * N / 400 / 12
        serie.append(saldo)
    fundadores_caixa = nb * 250 + np_ * 500 + no * 1000
    return dict(p=p, serie=serie, pico=-min(serie), mes_pico=serie.index(min(serie)),
                fund=fundadores_caixa, cred=nb * 300 + np_ * 650 + no * 1400, F=F)


def resumo(nome, c, r, subsidio=SUBSIDIO):
    nao_devolve = subsidio + 15000 + r["fund"]            # subsídio, crowdfunding, fundadores (devolvidos em crédito, já na série)
    falta = r["pico"] - nao_devolve                        # crédito necessário (inclui os 40 mil do mix)
    pago = next((m for m, s in enumerate(r["serie"]) if m > r["mes_pico"] and s + nao_devolve >= 0), None)
    print(f"{nome}: quota {r['p']:.1f} arranque+pre {c['capex'] + sum(c['pre']):,} pico {r['pico']:,.0f} (mês {r['mes_pico']}) "
          f"fundadores {r['fund']:,} crédito-compra {r['cred']:,} -> crédito necessário {falta:,.0f} "
          f"(sobra/falta face ao mix {40000 - falta:+,.0f}); dívida paga no mês {pago}")


if __name__ == "__main__":
    duplo = len(sys.argv) > 1 and sys.argv[1] == "duplo"
    print("== leitura", "duplo" if duplo else "principal")
    for k, c in CEN.items():
        resumo(k, c, corre(c, duplo))
    print("== sem subsídio")
    for k, c in CEN.items():
        resumo(k, c, corre(c, duplo), subsidio=0)
    print("== sensibilidade (central)")
    c = CEN["central"]
    resumo("rampa 24 meses", c, corre(c, duplo, ramp=24))
    resumo("só 340 membros (15% abaixo)", c, corre(c, duplo, alvo=340))
    resumo("quota €72 em todos: desfavorável", CEN["desfavoravel"], corre(CEN["desfavoravel"], duplo, quota=72))
