# Dotação de prevenção e tratamento da Fase 2: o que a regulação acrescenta

Nota de trabalho para a bead hal-bw5q. O capítulo 8 propõe €10-15M/ano nos anos 1-2 e €20-40M/ano depois para tratamento, prevenção nas escolas, investigação e formação de profissionais de saúde, sem conta nem fonte (cap. 8:655). Esta nota faz a conta de baixo para cima e pergunta só uma coisa: **quanta despesa nova a regulação causa?** O que for além disso é reforço geral do ICAD, que pode ser bom, mas é uma escolha separada da regulação. Data: 01-12-2026. Ainda não adoptada nos capítulos.

## Resumo

- **O que a regulação acrescenta: ~€2-10M/ano, central ~€4,6M** (realista), quase igual nos três cenários. Nos anos 1-2, ~€2-11M (central ~€5,1M): ainda não há referenciações dos clubes, mas há a campanha de lançamento.
- **Os €20-40M/ano são 4 a 9 vezes o central.** Por habitante (10,6M), a proposta actual dá €1,9-3,8; a conta dá ~€0,4. A Alemanha federal pôs €2M/ano em prevenção para 83M de habitantes (€0,02, sem os Länder); só o estado de Washington, que se paga com o imposto das vendas comerciais, chega perto dos €20-40M por habitante.
- **A maior linha é a prevenção nas escolas (~€2,2M no central), e não o tratamento (~€0,5M).** Os 2.853 utentes que já se tratam por canábis na rede pública (2024) já são pagos hoje e não entram. Só entra a procura nova: quem os oficiais de prevenção dos clubes referenciam, e uma subida pequena fora dos clubes.
- **De onde vinham os €20-40M:** do commit 5a241e7 (26-01-2026), como «50-70% para prevenção» das poupanças de enforcement então estimadas. Essas poupanças são hoje €0,7-2,4M/ano (cap. 8), e o número ficou sem base. O rótulo «decisão política» veio depois.
- **Quase tudo são pressupostos.** Não há custo publicado por utente de ambulatório em Portugal, nem custo por aluno de um programa escolar português. As contagens (utentes, alunos, membros) têm fonte; os preços não.

## O que conta e o que não conta

| Linha | Entra? | Porquê |
| :---- | :---- | :---- |
| Utentes que já se tratam por canábis (2.853 em ambulatório, 2024) | Não | Já são pagos pelo orçamento actual. A regulação não os cria |
| Procura nova de tratamento | Sim | Referenciação pelos oficiais de prevenção dos clubes (a função existe no modelo, cap. 8) e uma subida pequena fora dos clubes |
| Prevenção nas escolas | Sim | Um programa para uma coorte por ano (pressuposto) |
| Informação pública | Sim | Campanha de lançamento e manutenção |
| Investigação | Sim, só a que não é avaliação | A avaliação e os relatórios (€0,15-0,50M/ano) já estão nos custos regulatórios |
| Formação de profissionais de saúde | Sim | Rastreio e intervenção breve nos cuidados de saúde primários e nas urgências |
| Fiscalização, amostras de controlo, acreditação do curso de oficial de prevenção | Não | Custos regulatórios (`docs/base-custos-regulatorios.md`) |
| Formação dos oficiais de prevenção | Não | Paga pelos clubes (cap. 8; Anexo A) |

## Fontes

Legenda: **[P]** fonte primária aberta e lida a 01-12-2026; **[por confirmar]** lida só por extracção automática ou em fonte secundária; **pressuposto** é escolha dos autores, sem fonte.

| Fonte | O que dá | Valor | Estatuto |
| :---- | :---- | :---- | :---- |
| ICAD, Relatório Anual 2024, Anexo, Quadro 78 (p. 77) | Utentes em ambulatório na rede pública com canábis como substância principal, 2024 | 2.853 de 24.184 (11,8%); 807 novos e 420 readmitidos; 41 em unidades de desabituação; 412 em comunidades terapêuticas | [P] |
| Mesmo anexo, Quadro 79 (p. 78) | Novos utentes por canábis, 2015-2024 | 806 (2015), 1.016 (2019, máximo), 807 (2024); readmitidos 128 (2015) → 420 (2024) | [P] |
| DGEEC, Perfil do Aluno 2023/24, Tabela 1.1 | Alunos | 3.º ciclo 331.690; secundário 371.399 | [por confirmar] |
| Bundestag, Drucksache 20/8704, secção D (p. 2) | Verba federal alemã para prevenção (BZgA) | «im Jahr 2024 einmalig zusätzliche Ausgaben [...] in Höhe von 6 Millionen Euro [...] In den Folgejahren [...] je 2 Millionen Euro» | [P] |
| Health Canada, avaliação horizontal do Cannabis Act, Tabela 7 | Despesa federal em educação pública sobre canábis | CAD 5,28M (2018-19), 17,67M (2019-20), 19,60M (2020-21), 19,09M (2021-22) | [por confirmar] |
| RCW 69.50.540(1)(b) (Washington) | Verba do Department of Health | «$11,000,000 annually», para educação sobre canábis, vapor e tabaco | [por confirmar] |
| MaltaToday (06-11-2025) | Malta, educação sobre canábis no Orçamento de 2026 | €0,4M, à parte da ARUC (€1,1M) | [por confirmar] |
| Notas do PCP às propostas de OE | Orçamento total do ICAD | €58,4M (OE2025) e €72,9M (OE2026), propostas do Governo. O DN (12-08-2024) diz que o orçamento das unidades de tratamento vindas das ARS não foi transferido; por isso não se divide pelo número de utentes | [por confirmar] |
| RCM 115/2023 (PNRCAD 2030) | Orçamento do plano | Não tem: a execução «depende da existência de dotação orçamental por parte das entidades públicas competentes» | [por confirmar] |

Não encontrado: custo por utente ou por consulta de ambulatório de dependências em Portugal; custo por aluno do Unplugged ou de outro programa escolar em Portugal; a divisão do orçamento do ICAD por áreas; dados de procura de tratamento na Alemanha depois do KCanG (o cap. 5 cita uma subida de 7,1% para 19,9% dos casos entre 2001 e 2021, anterior à lei).

## A conta

**1. Tratamento (procura nova).** Utentes novos por ano = membros dos clubes × referenciação + 2.853 × subida fora dos clubes. Custo = utentes × custo por utente-ano.

| | Baixo | Central | Alto |
| :---- | :---- | :---- | :---- |
| Referenciação anual pelos oficiais de prevenção (pressuposto) | 1% | 2,5% | 5% |
| Subida da procura fora dos clubes (pressuposto) | 0% | 2,5% | 5% |
| Custo por utente-ano de ambulatório (pressuposto) | €1.000 | €1.500 | €2.500 |
| Membros 4.500 / 9.800 / 16.650 (cap. 8) → M€/ano | 0,04 / 0,10 / 0,17 | 0,28 / 0,47 / 0,73 | 0,92 / 1,58 / 2,44 |

O alto, com 16.650 membros, dá ~980 utentes novos por ano: mais do que todos os novos utentes por canábis de 2024 (807). É um tecto largo.

**2. Prevenção nas escolas.** Uma coorte do 3.º ciclo por ano (331.690 / 3 ≈ 110.600 alunos) × €10 / 20 / 30 por aluno (pressuposto) = **€1,1 / 2,2 / 3,3M/ano**.

**3. Informação pública.** €0,25 / 1,0 / 3,0M/ano (pressuposto). O baixo é a verba federal alemã à escala portuguesa; o alto, a canadiana de 2019-2022 por habitante. Nos anos 1-2, o dobro (a Alemanha pôs o triplo no primeiro ano).

**4. Investigação** (além da avaliação já contada): €0,3 / 0,6 / 1,0M/ano (pressuposto).

**5. Formação de profissionais de saúde:** €0,1 / 0,3 / 0,5M/ano (pressuposto).

### Total (M€/ano)

| | Baixo | Central | Alto |
| :---- | :---- | :---- | :---- |
| Anos 1-2 (sem referenciações, campanha a dobrar) | 2,0 | 5,1 | 10,8 |
| Ano 3 em diante, pessimista (4.500 membros) | 1,8 | 4,4 | 8,7 |
| Ano 3 em diante, realista (9.800) | 1,9 | 4,6 | 9,4 |
| Ano 3 em diante, optimista (16.650) | 1,9 | 4,8 | 10,3 |

Contra a proposta actual: €10-15M nos anos 1-2 (2 a 3 vezes o central) e €20-40M depois (4 a 9 vezes).

### Por habitante (€/ano)

| | €/hab. | Nota |
| :---- | :---- | :---- |
| Proposta actual, anos 3+ | 1,9-3,8 | 10,6M habitantes |
| Esta conta, central | ~0,4 | |
| Alemanha, federal | 0,02 | Sem os Länder nem os municípios, que pagam a maior parte da prevenção; subestima |
| Canadá, federal, 2019-2022 | ~0,3 | Sem as províncias; mercado comercial |
| Washington, Department of Health | ~1,2 | Tecto; pago pelo imposto das vendas comerciais; inclui vapor e tabaco |

## Limites

- **Os preços são todos pressupostos.** O custo por utente e o custo por aluno decidem mais de metade do total central. Uma auditoria do Tribunal de Contas ao ICAD, ou os montantes dos PRI, dariam o primeiro; um programa escolar português com custo publicado daria o segundo.
- **A referenciação pelos oficiais de prevenção não tem âncora.** Os 2,5% são escolha dos autores. Mesmo a 5%, o tratamento fica abaixo de €2,5M/ano.
- **A prevenção nas escolas pode ser mais do que uma coorte.** Se for todo o 3.º ciclo e o secundário (703.089 alunos), a linha sobe para €7-21M/ano. Isso já é uma política de prevenção geral, que se justifica sem a regulação.
- **Os €20-40M podem continuar a ser a proposta**, como reforço da resposta do ICAD a todas as substâncias. Mas então não são um custo da regulação, e o balanço da Fase 2 não os deve somar como tal.
- **Perguntas a fazer:** ao ICAD, o custo médio por utente-ano no ambulatório e o orçamento das respostas de tratamento; à DGE, o custo por aluno dos programas de prevenção em curso.

## Script

```python
membros = {"pess": 4500, "real": 9800, "opt": 16650}   # cap. 8
em_trat_canabis = 2853                                  # ICAD 2024, Quadro 78
coorte = 331690 / 3                                     # DGEEC 2023/24
r = (0.01, 0.025, 0.05); g = (0.0, 0.025, 0.05); c = (1000, 1500, 2500)
aluno = (10, 20, 30); info = (0.25, 1.0, 3.0); inv = (0.3, 0.6, 1.0); form = (0.1, 0.3, 0.5)
info12 = tuple(2*x for x in info)
def trat(m, i): return (m*r[i] + em_trat_canabis*g[i]) * c[i] / 1e6
def total(m, i, anos12=False):
    t = 0 if anos12 else trat(m, i)
    return t + coorte*aluno[i]/1e6 + (info12 if anos12 else info)[i] + inv[i] + form[i]
# pess 1,8 / 4,4 / 8,7; real 1,9 / 4,6 / 9,4; opt 1,9 / 4,8 / 10,3; anos 1-2: 2,0 / 5,1 / 10,8
```
