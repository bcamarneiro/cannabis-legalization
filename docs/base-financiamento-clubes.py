# Custos e caixa de um clube de 400 membros (Anexo A).
# Ver docs/base-custos-clube.md (linhas de custo e fontes) e docs/base-financiamento-clubes.md (caixa).
# Uso: python3 docs/base-financiamento-clubes.py [duplo] [antes]
#   leitura principal: a linha anual «Infraestrutura» é a amortização do equipamento do arranque (não sai em caixa)
#   duplo: a linha anual também sai em caixa
#   antes: as linhas do Anexo A até 02-12-2026 (para conferir que o modelo reproduz a versão anterior)
import sys

ESC = ("favoravel", "central", "desfavoravel")

# Linhas anuais a 400 membros, por cenário (favorável, central, desfavorável). Fontes: docs/base-custos-clube.md.
KWH_EUR = (0.171, 0.171, 0.209)  # €/kWh, PT não doméstico, banda IB, 2025-S2 (Eurostat nrg_pc_205): sem IVA; com todos os impostos
PRODUCAO = (72, 96, 144)   # kg/ano: 400 membros a 15 / 20 / 30 g/mês
KWH_KG = (1458, 1458, 2000)  # indoor medido (Boulder County 2020, inclui o gás) / idem / pressuposto, abaixo da calculadora LED (2.600) e do SWEEP
# Análises por risco (cap. 8, decisão de 02-12-2026): potência e microbiologia em cada lote; painel de contaminantes uma vez por mês
LOTE_KG = (1.0, 1.0, 0.72)   # kg por lote (colheita de uma variedade); 0,72 = Dortmund (65,9 kg em 92 lotes testados)
POR_LOTE = (185, 200, 235)   # € sem IVA: potência Basic/Advanced (Miraculix 65/80; Vericann Basic 100) + microbiologia (Miraculix 80, 95 na FAQ) + Salmonella ~40 (pressuposto, sem preço)
PAINEIS = (12, 12, 12)       # painéis de contaminantes por ano, um por mês (a condição bávara anulada pedia pelo menos 2)
PAINEL = (410, 583, 755)     # € sem IVA, sem microbiologia: Miraculix metais 90 + pesticidas 195 + micotoxinas 125; ponto médio; Vericann 150 + 320 + 285
LOTES = tuple(p / l for p, l in zip(PRODUCAO, LOTE_KG))
CAPEX = (60000, 75000, 90000)
VIDA = 5                   # anos de amortização do equipamento (Caulkins 2010: 20%/ano)

NOVO = {
    "cultivo": {
        "Infraestrutura (amortização)": tuple(c / VIDA for c in CAPEX),
        "Energia": tuple(p * k * e for p, k, e in zip(PRODUCAO, KWH_KG, KWH_EUR)),
        "Insumos agrícolas": (8000, 10000, 12000),
        "Sementes certificadas": (3000, 4000, 5000),
        "Manutenção equipamento": (4000, 5000, 6000),
    },
    "pessoal": {  # (salário anual a 14 meses, FTE)
        "Cultivador certificado": ((28000, 31500, 35000), 1.5),
        "Oficial de Prevenção": ((28000, 31500, 35000), 2.0),
        "Gestor administrativo": ((25000, 27500, 30000), 0.5),
        "Assistente distribuição": ((20000, 22000, 24000), 0.5),
    },
    "encargos": (0.236, 0.245, 0.2575),  # TSU 22,3% (s/ fins lucrativos) ou 23,75%, mais seguro de acidentes 1,3-2,0%
    "compliance": {
        "Testes laboratoriais": tuple(l * pl + n * pp for l, pl, n, pp in zip(LOTES, POR_LOTE, PAINEIS, PAINEL)),
        "Auditoria financeira": (3000, 4000, 5000),
        "Sistemas rastreabilidade": (2400, 4800, 6000),
        "Seguros": (4000, 5000, 6000),
    },
    "fixos": {
        "Renda instalações": (200 * 4.2 * 12, 250 * 5.35 * 12, 300 * 6.5 * 12),
        "Licenças e taxas": (2000, 2500, 3000),
        "Contabilidade e legal": (3000, 4000, 5000),
        "Comunicação e IT": (2000, 2500, 3000),
    },
}

ANTES = {
    "cultivo": {
        "Infraestrutura (amortização)": (30000, 40000, 50000),
        "Energia": (15000, 20000, 25000),
        "Insumos agrícolas": (8000, 10000, 12000),
        "Sementes certificadas": (3000, 4000, 5000),
        "Manutenção equipamento": (4000, 5000, 6000),
    },
    "pessoal": {
        "Cultivador certificado": ((28000, 31500, 35000), 1.5),
        "Oficial de Prevenção": ((28000, 31500, 35000), 2.0),
        "Gestor administrativo": ((25000, 27500, 30000), 0.5),
        "Assistente distribuição": ((20000, 22000, 24000), 0.5),
    },
    "encargos": (0.2375, 0.2375, 0.2375),
    "compliance": {
        "Testes laboratoriais": (18000, 30600, 43200),
        "Auditoria financeira": (3000, 4000, 5000),
        "Sistemas rastreabilidade": (2000, 3000, 4000),
        "Seguros": (4000, 5000, 6000),
    },
    "fixos": {
        "Renda instalações": (12000, 15000, 18000),
        "Licenças e taxas": (2000, 2500, 3000),
        "Contabilidade e legal": (3000, 4000, 5000),
        "Comunicação e IT": (2000, 2500, 3000),
    },
    "capex": (60000, 75000, 90000),
}


def custos(L):
    """Totais por cenário e o que o modelo de caixa usa."""
    out = {}
    for i, nome in enumerate(ESC):
        cult = sum(v[i] for v in L["cultivo"].values())
        sal = {k: s[i] * f for k, (s, f) in L["pessoal"].items()}
        enc = L["encargos"][i]
        pess = sum(sal.values()) * (1 + enc)
        comp = sum(v[i] for v in L["compliance"].values())
        fix = sum(v[i] for v in L["fixos"].values())
        base = cult + pess + comp + fix
        R = 0.10 * base
        infra = L["cultivo"]["Infraestrutura (amortização)"][i]
        var = sum(L["cultivo"][k][i] for k in ("Energia", "Insumos agrícolas", "Sementes certificadas"))
        testes = L["compliance"]["Testes laboratoriais"][i]
        # seis meses da licença à 1.ª distribuição: cultivador 1,5 FTE e meio gestor durante seis meses,
        # um Oficial de Prevenção nos dois últimos; metade das linhas anuais; testes da 1.ª colheita (um duodécimo)
        s_cul, f_cul = L["pessoal"]["Cultivador certificado"]
        s_ges, f_ges = L["pessoal"]["Gestor administrativo"]
        s_ofi, _ = L["pessoal"]["Oficial de Prevenção"]
        pre_sal = (s_cul[i] * f_cul / 2 + s_ges[i] * f_ges / 2 + s_ofi[i] / 6) * (1 + enc)
        pre = (pre_sal, (cult - infra) / 2, fix / 2, (comp - testes) / 2, testes / 12)
        out[nome] = dict(cultivo=cult, pessoal=pess, compliance=comp, fixos=fix, R=R, C=base + R,
                         infra=infra, var=var, testes=testes, pre=pre, capex=(L.get("capex") or CAPEX)[i])
    return out


FUND = {"favoravel": (150, 80, 40), "central": (125, 65, 30), "desfavoravel": (100, 50, 20)}
RAMPA = {"favoravel": 12, "central": 15, "desfavoravel": 18}
SUBSIDIO = 75000


def cenarios(L):
    return {k: dict(v, fund=FUND[k], ramp=RAMPA[k]) for k, v in custos(L).items()}


def custo_n(c, n):
    """Custo anual com n membros, mesma equipa e instalações: só as linhas variáveis (e a reserva delas) mudam."""
    return c["C"] - 1.1 * c["var"] * (1 - n / 400)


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
    print(f"{nome}: quota {r['p']:.1f} arranque+pre {c['capex'] + sum(c['pre']):,.0f} pico {r['pico']:,.0f} (mês {r['mes_pico']}) "
          f"fundadores {r['fund']:,} crédito-compra {r['cred']:,} -> crédito necessário {falta:,.0f} "
          f"(sobra/falta face ao mix {40000 - falta:+,.0f}); dívida paga no mês {pago}")


def tabela(CEN):
    print("== custos anuais (400 membros)")
    for k, c in CEN.items():
        print(f"{k}: cultivo {c['cultivo']:,.0f} pessoal {c['pessoal']:,.0f} compliance {c['compliance']:,.0f} "
              f"fixos {c['fixos']:,.0f} reserva {c['R']:,.0f} TOTAL {c['C']:,.0f} | /membro/ano {c['C'] / 400:,.0f} "
              f"/mês {c['C'] / 4800:.1f} | €/g a 15/20/30 g: " + " / ".join(f"{c['C'] / (400 * g * 12):.2f}" for g in (15, 20, 30))
              + f" | 200 membros {custo_n(c, 200):,.0f} ({custo_n(c, 200) / 2400:.0f}/mês) 500 membros {custo_n(c, 500):,.0f} ({custo_n(c, 500) / 6000:.0f}/mês)")
    print("== membros para equilibrar, por quota mensal (baixos / centrais / altos)")
    for q in (60, 72, 85, 100):
        ns = [(c["C"] - 1.1 * c["var"]) / (12 * q - 1.1 * c["var"] / 400) for c in CEN.values()]
        print(f"€{q}: " + " / ".join(f"{n:.0f}" for n in ns))
    print("== extremos €/g (custo baixo a 144 kg, alto a 72 kg): "
          f"{CEN['favoravel']['C'] / 144000:.2f} - {CEN['desfavoravel']['C'] / 72000:.2f}; "
          f"central {CEN['central']['C'] / 144000:.2f} - {CEN['central']['C'] / 72000:.2f}")


def a_consumo(g, base=None):
    """Custos com a produção de g gramas/mês por membro nas três colunas (energia e lotes refeitos)."""
    import copy
    L = copy.deepcopy(base or NOVO)
    prod = (400 * g * 12 / 1000,) * 3
    L["cultivo"]["Energia"] = tuple(p * k * e for p, k, e in zip(prod, KWH_KG, KWH_EUR))
    lotes = tuple(p / l for p, l in zip(prod, LOTE_KG))
    L["compliance"]["Testes laboratoriais"] = tuple(l * pl + n * pp for l, pl, n, pp in zip(lotes, POR_LOTE, PAINEIS, PAINEL))
    return custos(L)


def consumo():
    print("== ao consumo (preço que cobre o custo; €/g com IVA de 23% na parte paga por grama, quota de €30 isenta)")
    for g in (12, 14, 15, 20):
        out = []
        for k, c in a_consumo(g).items():
            q = c["C"] / 4800
            out.append(f"{k}: quota {q:.1f}, €/g {(q - 30) / g:.2f}, com IVA {(30 + (q - 30) * 1.23) / g:.2f}, IVA/membro/ano {0.23 * (q - 30) * 12:.0f}")
        print(f"{g} g: " + " | ".join(out))
    lotes = tuple(p / l for p, l in zip(PRODUCAO, LOTE_KG))
    full = tuple(l * (pl + pp) for l, pl, pp in zip(lotes, POR_LOTE, PAINEL))
    tot = [c["C"] - c["testes"] * 1.1 + f * 1.1 for c, f in zip(custos(NOVO).values(), full)]
    print("== painel completo em cada lote: análises " + " / ".join(f"{f:,.0f}" for f in full)
          + "; total " + " / ".join(f"{t:,.0f} ({t / 4800:.1f}/mês)" for t in tot))


if __name__ == "__main__":
    duplo = "duplo" in sys.argv[1:]
    CEN = cenarios(ANTES if "antes" in sys.argv[1:] else NOVO)
    tabela(CEN)
    if "antes" not in sys.argv[1:]:
        consumo()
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
    print("== €72 de referência (€30 + €2,10/g: €61,5 / 72 / 93 a 15 / 20 / 30 g)")
    for (k, c), q in zip(CEN.items(), (61.5, 72, 93)):
        resumo(k, c, corre(c, duplo, quota=q))
    print("== €72 fixos")
    for k, c in CEN.items():
        resumo(k, c, corre(c, duplo, quota=72))
