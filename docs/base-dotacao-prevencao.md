# Dotação de prevenção e tratamento da Fase 2: conta de baixo para cima

Nota de trabalho para a bead hal-bw5q. O capítulo 8 propõe €10-15M/ano nos anos 1-2 e €20-40M/ano depois para tratamento, prevenção nas escolas, investigação e formação de profissionais de saúde, sem conta nem fonte (cap. 8:655). Esta nota faz a conta de baixo para cima e separa duas perguntas: **quanta despesa nova a regulação causa**, e **quanto custa a prevenção escolar, conforme quantos alunos se quiser abranger**. Data: 01-12-2026. Revista cinco vezes por um revisor adversarial; a quinta ronda já não teve objecções que mudassem números. Ainda não adoptada nos capítulos.

## Resumo

- **De onde vinham os €20-40M:** do commit 5a241e7 (26-01-2026), como «50-70% para prevenção» das poupanças de enforcement então estimadas. Essas poupanças são hoje €0,7-2,4M/ano (cap. 8), e o número ficou sem base. O rótulo «decisão política» veio depois.
- **Núcleo** (tratamento da procura nova, informação pública, investigação, formação de profissionais): **~€2,4M/ano no central** (€0,7-7,3M entre o baixo e o alto), no cenário realista, quando o tratamento chegar ao regime (com a captura gradual do cap. 8, só perto de 2038). Nos anos 1-2, ~€2,9M (€0,9-7,5M).
- **A prevenção nas escolas decide o total, e é uma escolha de dose:**
  - um programa dado uma vez a cada aluno, no 3.º ciclo (uma coorte por ano, ~110.600 alunos): total **~€4,7M/ano no central** (€1,9-10,6M);
  - sessões todos os anos para todos os alunos do 3.º ciclo e do secundário (703.089): **~€16,5M** (€7,8-28,4M). Nos anos 1-2, ~€17,0M, acima do tecto de €15M hoje proposto.
- **Os €20-40M só se aproximam com sessões anuais para todos os alunos e com os preços altos; os €40M não se alcançam com nenhuma combinação desta nota.** Com o programa uma vez por aluno, os €20-40M são 4 a 9 vezes o central. Sessões anuais para todos os alunos já são uma política de prevenção geral, que se justifica com ou sem a regulação.
- **Por habitante (10,6M), a proposta actual dá €1,9-3,8/ano; o central com o programa uma vez por aluno, ~€0,4.** Os comparadores com valor são verbas federais de informação e prevenção, sem tratamento nem a despesa das províncias e dos Länder: Alemanha €0,02, Canadá ~€0,3, Washington ~€1,2 (Department of Health). No mesmo âmbito, a informação pública desta conta dá ~€0,09 no central.
- **A preparação de 2028** (desenho do programa escolar, primeira campanha, formação) não está nos totais.
- **Todos os preços são pressupostos**, tal como os €20-40M. As contagens de utentes têm fonte primária. Os alunos vêm da DGEEC, por confirmar, e os membros são resultado do modelo do cap. 8. A diferença para os €20-40M está em a conta ser visível e poder ser trocada linha a linha.

## O que conta e o que não conta

| Linha | Entra? | Porquê |
| :---- | :---- | :---- |
| Utentes que já se tratam por canábis (2.853 em ambulatório na rede pública, Portugal Continental, 2024) | Não | Já são atendidos hoje, pelo orçamento do ICAD ou das ULS. A regulação não os cria. Se esse orçamento já não chega (o DN, 12-08-2024, diz que o das unidades vindas das ARS não foi transferido para o ICAD), é um défice anterior à regulação e não custo dela |
| Procura nova de tratamento | Sim | Referenciação pelos oficiais de prevenção dos clubes (cap. 8) e uma subida fora dos clubes |
| Prevenção nas escolas | Sim, em duas doses | Um programa uma vez por aluno (uma coorte por ano), ou sessões todos os anos para todo o 3.º ciclo e o secundário |
| Informação pública | Sim | Campanha de lançamento e manutenção |
| Investigação | Sim, só a que não é avaliação | A avaliação e os relatórios (€0,15-0,50M/ano) já estão nos custos regulatórios |
| Formação de profissionais de saúde | Sim | Rastreio e intervenção breve nos cuidados de saúde primários e nas urgências |
| Fiscalização, amostras de controlo, acreditação do curso de oficial de prevenção | Não | Custos regulatórios (`docs/base-custos-regulatorios.md`) |
| Formação dos oficiais de prevenção | Não | Paga pelos clubes (cap. 8; Anexo A) |
| Urgências, intoxicações (incluindo pediátricas), saúde mental fora da rede de dependências | Não estimado | Pagos pelo SNS conforme a procura, sem dotação própria. Se a regulação os fizer subir, é custo da regulação que esta nota não conta |
| Redução de riscos | Não estimado | Não há base para um valor |
| Testagem rodoviária e formação da PSP e da GNR | Não estimado | Também sem número nos custos regulatórios (`base-custos-regulatorios.md`). Não está em nenhuma das duas notas |
| Menos processos de contra-ordenação nas CDT | Não | É poupança, não dotação; o cap. 8 trata-a no lado das poupanças |

## Fontes

Legenda: **[P]** fonte primária aberta e lida a 01-12-2026; **[por confirmar]** lida só por extracção automática ou em fonte secundária; **pressuposto** é escolha dos autores, sem fonte.

| Fonte | O que dá | Valor | Estatuto |
| :---- | :---- | :---- | :---- |
| ICAD, Relatório Anual 2024, Anexo, Quadro 78 (p. 77), https://www.icad.pt/DocumentList/GetFile?id=1292&languageId=1 | Utentes com canábis como substância principal, Portugal Continental, 2024 | Ambulatório da rede pública: 2.853 de 24.184 (11,8%); 807 novos e 420 readmitidos. Unidades de desabituação: 35 públicas e 6 licenciadas. Comunidades terapêuticas: 4 públicas e 408 licenciadas | [P] |
| Mesmo anexo, Quadro 79 (p. 78) | Novos utentes e readmitidos por canábis, 2015-2024 | Novos: 806 (2015), 1.016 (2019, máximo), 807 (2024). Readmitidos: 128 (2015), 420 (2024) | [P] |
| DGEEC, Perfil do Aluno 2023/24, Tabela 1.1, https://www.dgeec.medu.pt/api/ficheiros/68c42991c94dd8ed9f2a46e0 | Alunos | 3.º ciclo 331.690; secundário 371.399 | [por confirmar] |
| Bundestag, Drucksache 20/8704, secção D (p. 2), https://dserver.bundestag.de/btd/20/087/2008704.pdf | Verba federal alemã para prevenção (BZgA) | «im Jahr 2024 einmalig zusätzliche Ausgaben [...] in Höhe von 6 Millionen Euro [...] In den Folgejahren [...] je 2 Millionen Euro» | [P] |
| Health Canada, avaliação horizontal do Cannabis Act, Tabela 7, https://www.canada.ca/en/health-canada/corporate/transparency/corporate-management-reporting/evaluation/horizontal-evaluation-legalization-strict-regulation-cannabis-2017-2018-2021-2222.html | Despesa federal em educação pública sobre canábis | CAD 5,28M (2018-19), 17,67M (2019-20), 19,60M (2020-21), 19,09M (2021-22) | [por confirmar] |
| RCW 69.50.540(1)(b) (Washington), https://app.leg.wa.gov/RCW/default.aspx?cite=69.50.540 | Verba do Department of Health | «$11,000,000 annually», para educação sobre canábis, vapor e tabaco | [por confirmar] |
| MaltaToday (06-11-2025), https://www.maltatoday.com.mt/news/national/137947/budget_2026_titbits_of_income_and_expenditure | Malta, educação sobre canábis no Orçamento de 2026 | €0,4M, à parte da ARUC (€1,1M) | [por confirmar] |
| Notas do PCP às propostas de OE, https://www.pcp.pt/sites/default/files/documentos/oe2026propostaalteracao1732c.pdf (e a de 2025) | Orçamento total do ICAD | €58,4M (OE2025) e €72,9M (OE2026), propostas do Governo. Não se divide pelo número de utentes, porque o orçamento do tratamento vindo das ARS pode não estar lá | [por confirmar] |
| RCM 115/2023 (PNRCAD 2030), https://vlex.pt/vid/resolucao-do-conselho-ministros-951212196 | Orçamento do plano | Não tem: a execução «depende da existência de dotação orçamental por parte das entidades públicas competentes» | [por confirmar] |
| DN (12-08-2024), https://www.dn.pt/sociedade/com-orcamento-a-conta-gotas-instituto-de-combate-as-drogas-resiste-e-mantem-apoios | Orçamento do tratamento vindo das ARS | Não transferido para o ICAD (só o título e o início lidos) | [por confirmar] |

Não encontrado:
- custo por utente ou por consulta de ambulatório de dependências em Portugal;
- custo por aluno do Unplugged ou de outro programa escolar em Portugal;
- divisão do orçamento do ICAD por áreas;
- procura de tratamento na Alemanha depois do KCanG. O cap. 5 cita uma subida de 7,1% para 19,9% dos casos entre 2001 e 2021, anterior à lei.

Câmbios usados: USD 0,86 e CAD 0,62 por euro.

## A conta

**1. Tratamento (procura nova).**
- Entradas novas por ano = membros dos clubes × referenciação + 1.227 entradas actuais × subida fora dos clubes.
- Custo, em regime = entradas × permanência média em anos × custo por utente-ano.
- Permanência: os 2.853 «em tratamento no ano» incluem os 1.227 que entraram nesse ano. Em regime estável, a permanência média é ~2.853 / 1.227 − 1 ≈ 1,3 anos (leitura dos autores; os Quadros 78 e 79 não a dão).
- Calibração: hoje, 1.227 entradas por ano (807 novos e 420 readmitidos) em ~180.000 consumidores no último ano (cap. 8, `@carapinha2024icad`) dão ~0,7% ao ano. As entradas são só de Portugal Continental e os consumidores do país inteiro, por isso a taxa real é um pouco maior.
  - A referenciação central (2,5% dos membros por ano) é ~3,7 vezes essa taxa. O baixo (1%) é ~1,5 vezes.
  - Os membros consomem mais do que a média, e o oficial de prevenção procura-os.

| | Baixo | Central | Alto |
| :---- | :---- | :---- | :---- |
| Referenciação anual pelos oficiais de prevenção (pressuposto) | 1% | 2,5% | 5% |
| Subida das entradas fora dos clubes (pressuposto) | 0% | 2,5% | 5% |
| Permanência média em tratamento, anos (pressuposto à volta dos ~1,3) | 1,0 | 1,3 | 2,0 |
| Custo por utente-ano de ambulatório (pressuposto) | €1.000 | €1.500 | €2.500 |
| M€/ano com 4.500 / 9.800 / 16.650 membros (cap. 8) | 0,04 / 0,10 / 0,17 | 0,28 / 0,54 / 0,87 | 1,43 / 2,76 / 4,47 |

O alto com 16.650 membros dá ~890 entradas novas por ano, mais do que os novos utentes por canábis de 2024 (807), e +73% sobre as 1.227 entradas actuais. Os readmitidos por canábis já subiram de 128 (2015) para 420 (2024), sem regulação.

**2. Informação pública:** €0,25 / 1,0 / 3,0M/ano (pressuposto).
- O baixo é um chão: a verba federal alemã à escala portuguesa.
- O alto é a verba canadiana de 2019-2022 por habitante.
- Nos anos 1-2, o dobro (a Alemanha pôs o triplo no primeiro ano).

**3. Investigação** (além da avaliação já contada): €0,3 / 0,6 / 1,0M/ano (pressuposto).

**4. Formação de profissionais de saúde:** €0,1 / 0,3 / 0,5M/ano (pressuposto).

**5. Prevenção nas escolas:** €10 / 20 / 30 por aluno e por dose anual (pressuposto; uma dose é um programa de um ano lectivo). É dinheiro novo bruto: não desconta a prevenção escolar que já existe, cujo custo não se encontrou.
- Uma dose por aluno, no 3.º ciclo, isto é, uma coorte por ano (331.690 / 3 ≈ 110.600 alunos): **€1,1 / 2,2 / 3,3M/ano**.
- Uma dose todos os anos para todos os alunos do 3.º ciclo e do secundário (703.089): **€7,0 / 14,1 / 21,1M/ano**. São seis doses por aluno ao longo da escola.

### Total, cenário realista (M€/ano)

| | Baixo | Central | Alto |
| :---- | :---- | :---- | :---- |
| Núcleo (1 a 4), tratamento em regime | 0,7 | 2,4 | 7,3 |
| Núcleo + escolas, uma dose por aluno | 1,9 | 4,7 | 10,6 |
| Núcleo + escolas, uma dose por ano para todos | 7,8 | 16,5 | 28,4 |
| Anos 1-2: núcleo (sem referenciações, campanha a dobrar) | 0,9 | 2,9 | 7,5 |
| Anos 1-2: + escolas, uma dose por aluno | 2,0 | 5,1 | 10,8 |
| Anos 1-2: + escolas, uma dose por ano para todos | 7,9 | 17,0 | 28,6 |

Os cenários só mexem no tratamento, uma das linhas mais pequenas: o núcleo vai de 2,2 (pessimista) a 2,8 (optimista) no central. O tratamento só chega ao regime quando os membros chegarem ao valor do cenário (com a captura gradual do cap. 8, perto de 2038). O baixo e o alto juntam os extremos de todas as linhas ao mesmo tempo e são, por isso, largos. Os anos 1-2 não contam a subida fora dos clubes (€0-0,3M). A preparação de 2028 (desenho do programa escolar, primeira campanha, formação) não está nos totais.

### Por habitante (€/ano)

| | €/hab. | Nota |
| :---- | :---- | :---- |
| Proposta actual, anos 3+ | 1,9-3,8 | 10,6M habitantes |
| Esta conta, central com uma dose por aluno | ~0,4 | |
| Esta conta, central com uma dose por ano para todos | ~1,6 | |
| Esta conta, só informação pública, central | ~0,09 | O âmbito mais parecido com o dos comparadores abaixo |
| Alemanha, federal | 0,02 | ~83M habitantes; sem os Länder nem os municípios; subestima |
| Canadá, federal, 2019-2022 | ~0,3 | Sem as províncias; mercado comercial; ~38M habitantes (não verificado) |
| Washington, Department of Health | ~1,2 | Inclui vapor e tabaco; pago pelo imposto das vendas comerciais; sem a verba da Health Care Authority (por confirmar); 8,1M habitantes (não verificado) |

## Limites

- **Os preços são todos pressupostos.** No total central com uma dose por aluno (€4,7M), as escolas pesam ~48%, a informação pública ~22%, a investigação ~13%, o tratamento ~12% e a formação ~6%. Um programa escolar português com custo publicado resolveria a maior linha; o custo por utente (uma auditoria do Tribunal de Contas ao ICAD, ou os montantes dos PRI) resolve pouco. Com uma dose por ano para todos, as escolas pesam ~85%.
- **A dose da prevenção escolar é a maior escolha,** e é política: com uma dose por aluno ou uma por ano para todos, o total vai de ~€5M para ~€16,5M no central. E é bruta: o que já se gasta hoje em prevenção escolar não está descontado.
- **A referenciação conta-se bruta**, sem descontar a taxa de entrada que os membros já teriam (~0,7% ao ano): os membros já são consumidores, e parte deles entraria em tratamento sem clube. Isto sobrestima o tratamento. Fica por contar a perda de entradas que hoje chegam pelas CDT, se os membros deixarem de ser autuados; o cap. 8 só trata as CDT como poupança.
- **A referenciação e a permanência não têm âncora** fora das taxas actuais. No alto (5%, 2 anos, €2.500), o tratamento chega a €2,8M/ano no realista e a €4,5M no optimista.
- **A preparação de 2028 não está nos totais.**
- **Se a rede actual já não chega** (DN), a procura nova entra numa capacidade curta, e o custo marginal pode ser maior do que o médio.
- **Fica de fora o que o SNS paga conforme a procura** (urgências, intoxicações, saúde mental), e a testagem rodoviária. Se a regulação os fizer subir, a conta sobe.
- **Perguntas a fazer:**
  - ao ICAD: o custo médio por utente-ano no ambulatório, e o orçamento das respostas de tratamento;
  - à DGE: o custo por aluno dos programas de prevenção em curso;
  - ao ICAD: quanto gasta hoje em campanhas de informação e em investigação.

## Script

```python
membros = {"pess": 4500, "real": 9800, "opt": 16650}   # cap. 8
entradas = 1227; coorte = 331690/3; todos = 331690 + 371399   # ICAD 2024 Q78 (807 + 420); DGEEC 2023/24
r = (0.01, 0.025, 0.05); g = (0.0, 0.025, 0.05); c = (1000, 1500, 2500); d = (1.0, 1.3, 2.0)
aluno = (10, 20, 30); info = (0.25, 1.0, 3.0); inv = (0.3, 0.6, 1.0); form = (0.1, 0.3, 0.5)
def trat(m, i): return (m*r[i] + entradas*g[i]) * d[i] * c[i] / 1e6
def nucleo(m, i, a12=False):  # anos 1-2: sem tratamento novo, informação a dobrar
    return (0 if a12 else trat(m, i)) + (2 if a12 else 1)*info[i] + inv[i] + form[i]
# realista: núcleo 0,748 / 2,44 / 7,26; + coorte 1,85 / 4,65 / 10,57; + todos 7,78 / 16,50 / 28,35
# anos 1-2: núcleo 0,90 / 2,90 / 7,50; + coorte 2,01 / 5,11 / 10,82; + todos 7,93 / 16,96 / 28,59
# núcleo central por cenário: 2,18 / 2,44 / 2,77; tratamento alto: 1,43 / 2,76 / 4,47
```
