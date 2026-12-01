# Custos regulatórios da Fase 2: estimativa de baixo para cima

Nota de trabalho para a bead hal-k0gy (custos regulatórios de €15-20M/ano sem fonte). Refaz, a partir de actividades, pessoal e preços com fonte, o que o Estado gasta para licenciar, fiscalizar e acompanhar os clubes da Fase 2. Ainda não foi adoptada nos capítulos. Data: 01-12-2026.

## Resumo

- **Custos regulatórios em regime permanente: €0,3-1,3M/ano, central ~€0,7M**, com 18 a 37 clubes a funcionar. Os €15-20M/ano do capítulo 8 são 20 a 30 vezes este valor.
- **Quase todo o custo é uma equipa fixa mínima** (4-7 pessoas a tempo inteiro), não o trabalho por clube. Pela estimativa do governo alemão, fiscalizar um clube custa ~12 horas por ano.
- **Arranque (anos 1-2): €0,7-2,3M no total, central ~€1,4M**, contra os €20-30M actuais.
- **Efeito no balanço operacional** (poupanças de enforcement + IVA das entregas + taxas de licença − custos regulatórios): **+€0,6 / +€1,8 / +€3,7M/ano** no centro (pessimista / realista / optimista). Nos extremos plausíveis fica entre **cerca de −€2M e +€4M/ano**. O sinal deixa de ser claramente negativo: a Fase 2, sem a dotação de prevenção, fica perto do equilíbrio.
- **A dotação de prevenção e tratamento (€20-40M/ano) não muda**: é uma escolha de política, paga pelo Orçamento do Estado, e continua a ser o que torna a Fase 2 um gasto líquido.

## Porque é que os €15-20M não aguentam

| Linha actual (cap. 8, anos 1-2) | Valor | Problema |
| :---- | :---- | :---- |
| Licenciamento e fiscalização | €3-5M | Pela grelha de tempos do governo alemão, fiscalizar 46 clubes leva ~800 horas por ano, menos de meia pessoa a tempo inteiro. Mesmo com uma equipa dedicada, são €0,2-0,6M |
| Análises laboratoriais obrigatórias | €2-3M | As análises obrigatórias são pagas pelos clubes e já estão no Anexo A (€18-43 mil por clube por ano). Ao Estado cabem só as amostras de controlo: €0,01-0,12M |
| Formação de Oficiais de Prevenção | €2-3M | São 92 pessoas: dá €22-33 mil por pessoa e por ano, quase o salário delas. A formação contínua é paga pelo clube (cap. 8, «paga pelo clube»); propõe-se o mesmo para a inicial. Ao Estado cabe acreditar o curso |
| Sistemas de rastreabilidade | €3-4M | O software de rastreabilidade de cada clube está no Anexo A (€2-4 mil por clube). Ao Estado cabe a base de dados nacional de membros: €0,3-1,0M para construir, uma vez, e €0,05-0,2M/ano de manutenção |

Os três cenários dos anos 3-10 (€15 / 17 / 20M) somam a mesma lógica a uma escala maior e fazem o cenário optimista o mais caro. Com uma equipa fixa, o custo quase não cresce com o número de clubes, e o optimista passa a ser o mais barato por utilizador legal.

## Fontes

Legenda: **[P]** fonte primária aberta a 01-12-2026; **[imprensa]** só imprensa ou fonte secundária; **pressuposto** é escolha dos autores, sem fonte.

| Fonte | O que dá | Valor | Estatuto |
| :---- | :---- | :---- | :---- |
| Bundestag, Drucksache 20/8704 (projecto do governo do KCanG, Out. 2023), «Erfüllungsaufwand», Verwaltung, pp. 83-86 | Tempo de trabalho da administração dos Länder por clube, com 3.000 clubes de 500 membros e €43,80/hora | Licença: 468 min por clube, uma vez. Fiscalização anual: 707 min por clube (amostra 120, inspecção no local 207, protecção de menores e prevenção 90, avaliação de risco 60, peritos 60, medidas correctivas 80, aconselhamento 90). Formação do pessoal das autoridades: €140.000 uma vez, para toda a Alemanha. O total anual impresso (€1.908.000, ou €636 por clube) não bate com a soma das linhas (€1.547.000, ou €516 por clube) | [P] |
| Landtag de Baden-Württemberg, Drs. 17/7524 (09-10-2024) | Postos previstos para 60 pedidos de licença | 2 postos na autoridade de licença e 5 na fiscalização (estes ainda sem cobertura orçamental) | [P] |
| Governo da Baviera, comunicado n.º 84 (12-03-2024); Landtag, Drs. 19/2553 | Unidade central de controlo | 20 postos «im Endausbau»; «rund sechs Millionen Euro» para montar e operar (período não dito); uma inspecção por trimestre | [P] |
| Nordkurier (29-09-2024), a citar uma resposta parlamentar | Brandemburgo: 3 postos | €641.000/ano, com 10 pedidos | [imprensa] |
| MaltaToday (Orçamento 2026) | Autoridade maltesa (ARUC), toda a autoridade | €1,1M em 2026, com 22-23 associações licenciadas | [imprensa] |
| NRW, regulamento de taxas (GV. NRW. 2024 S. 702) | Taxas cobradas aos clubes | Licença €1.150; análise laboratorial €670 por amostra; inspecções cobradas ao tempo | [P] |
| Decreto-Lei n.º 29-A/2026, anexo (tabela remuneratória única) | Técnico superior | Níveis 16 / 21 / 26: €1.499,15 / €1.762,31 / €2.028,62 por mês. Com 14 meses, 23,75% de encargos e subsídio de refeição: ~€27-37 mil por ano ao empregador | [P] para a tabela; os encargos e o subsídio de refeição vêm de fontes secundárias |
| PJ, resposta de 25-11-2026 [@pj2026teorthc]; Portaria n.º 175/2011 | Preço de uma análise química | €71,30 a €326,40 por lote (quantitativa), segundo a PJ; 3,2 UC (€326,40) para GC-MS na Portaria | [P] |
| Anexo A deste documento | O que o clube já paga | Testes €18-43 mil, rastreabilidade €2-4 mil, licenças e taxas €2-3 mil por clube e por ano | — |

## A conta

O script está no fim. Três pontos por linha: baixo, central e alto.

**1. Equipa fixa mínima.** Quem licencia (jurista e técnico), quem fiscaliza e quem coordena. **4 / 6 / 7 pessoas a tempo inteiro.** Âncora: Baden-Württemberg previu 7 postos (2 + 5) para 60 pedidos [P]; Malta terá 2 inspectores para 23 associações [imprensa]. Custo por pessoa: €45 / 60 / 90 mil por ano. É o custo directo de um técnico superior (~€35-45 mil) mais 30% a 100% de encargos gerais (instalações, deslocações, chefia, informática) (**pressuposto**). **€0,18 / 0,36 / 0,63M/ano.** Somando a base de dados e a avaliação, o ponto alto dá ~€180 mil por posto, perto dos €214 mil de Brandemburgo.

**2. Trabalho por clube.** São os 707 minutos/ano do governo alemão. A isto somam-se as inspecções-surpresa do Anexo A (10% dos clubes por trimestre, ou 0,4 por clube e por ano, × 207 min) e a auditoria trimestral de preços contra custos declarados (4 × 60 min, **pressuposto**): **~1.030 min, ou ~17 horas por clube e por ano.** No ponto alto há uma inspecção por trimestre, como na Baviera: ~27 horas. O custo por hora é de €32 / 40 / 53 (**pressuposto**; a Drucksache usa €43,80). Dá **€0,01-0,05M/ano**. Este trabalho cabe na equipa fixa e conta-se à parte só para mostrar quanto pesa.

**3. Amostras de controlo do Estado.** **1 / 2 / 4 amostras por clube e por ano**, a €280 / 330 / 670 por amostra (pressuposto, entre o preço de laboratório e a taxa da NRW). Dá **€0,005-0,10M/ano**.

**4. Base de dados nacional de membros**, que impede a dupla filiação e controla o limite mensal (Anexo A). Construção: **€0,3 / 0,6 / 1,0M, uma vez** (pressuposto). Manutenção: **€0,05 / 0,10 / 0,20M/ano** (pressuposto, ~15-20% da construção por ano). Não se encontrou o custo de um sistema estatal destes em nenhum mercado pequeno. O KCanG não prevê sistema estatal: assenta na documentação que cada clube guarda.

**5. Avaliação e relatórios** (cap. 11: comissão técnica independente, relatórios públicos anuais, recolha de dados de 2029 a 2032). **€0,10 / 0,20 / 0,30M/ano** (pressuposto).

**6. Formação.** Inspectores: a Alemanha estimou €140 mil para todo o país. Em Portugal são poucas dezenas de horas, menos de €0,02M, uma vez. Oficiais de Prevenção: propõe-se que o clube pague a formação inicial, como já paga a contínua. Se for o Estado a pagá-la, são 92 cursos de 40 horas, menos de €0,1M, uma vez.

**Fica de fora, com razão dita:**
- A certificação de sementes (Anexo B): é uma proposta sem precedente e, como no cânhamo, seria paga por taxas de quem certifica.
- O policiamento de clubes que desviem produto: já está no gasto actual de repressão.
- A prevenção e o tratamento: estão na dotação.

### Custos por cenário (M€/ano, regime permanente)

| | Pessimista (18 clubes) | Realista (28) | Optimista (37) |
| :---- | :---- | :---- | :---- |
| Custos regulatórios (baixo / central / alto) | 0,34 / **0,68** / 1,20 | 0,35 / **0,70** / 1,25 | 0,36 / **0,71** / 1,28 |
| Custo por utilizador legal (central) | €72 | €40 | €22 |
| Taxas de licença (Anexo A, €2-3 mil por clube) | 0,04-0,05 | 0,06-0,08 | 0,07-0,11 |

### Balanço operacional (M€/ano)

Poupanças de enforcement e IVA das entregas como no capítulo 8 (€0,7 / 1,3 / 2,4M e €0,5 / 1,1 / 1,9M).

| | Pessimista | Realista | Optimista |
| :---- | :---- | :---- | :---- |
| Capítulo 8 hoje | −13,8 | −14,6 | −15,7 |
| **Com os custos desta nota (centrais) e as taxas** | **+0,6** | **+1,8** | **+3,7** |
| Pior caso: custos altos, IVA zero (a AT trata as entregas como isentas), taxas baixas | −0,5 | +0,1 | +1,2 |
| Pior caso e sem poupança em caixa (polícias e juízes redistribuídos, não despedidos) | −1,2 | −1,2 | −1,2 |
| Teste de esforço: custos de €2M/ano (Malta escalada, ou ~10 postos ao custo de Brandemburgo), IVA zero, sem poupança em caixa | −2,0 | −1,9 | −1,9 |

### Arranque (anos 1-2)

Dois anos de equipa fixa, a construção da base de dados, a apreciação das 46 licenças (46 × 468 min, ~€0,01-0,02M) e a formação dos inspectores: **€0,7 / 1,4 / 2,3M no total.** Não inclui o subsídio de arranque aos clubes (€2,3-4,6M, Anexo A), que fica à parte como já está.

### 10 anos (2029-2038)

Balanço operacional × 8 − arranque central (€1,4M): **+€3 / +€13 / +€28M** no centro, contra os −€135 / −€142 / −€151M de hoje. No pior caso sem poupança em caixa, ~−€11M. Sem a dotação de prevenção.

## O que muda no capítulo 8 e nos que dele derivam

- A frase «a regulação é um custo orçamental líquido, não uma poupança» deixa de valer para o modelo de clubes. Vale só se se contar a dotação de prevenção, e essa é uma escolha de política, não um custo do modelo.
- A conclusão «a justificação do modelo de clubes não é fiscal» mantém-se. A Fase 2 fica perto do equilíbrio e não dá ganho fiscal que se possa prometer.
- «Auditores e inspectores (ICAD/Infarmed): +20-40 postos» passa a 4-7.
- O cenário optimista deixa de ser o mais caro.
- O diagrama `balanco-fiscal` (fonte `.mmd` e imagem `.png`) muda.

## Limites

- A equipa fixa é a linha que manda, e não tem fonte portuguesa: assenta em Baden-Württemberg e em Malta. Se o regulador for o ICAD ou o Infarmed com pessoal que já existe, o custo em caixa desce. Se for uma entidade nova, com conselho directivo, sobe. Uma entidade nova com estrutura própria aproxima-se dos €2M do teste de esforço.
- Não há valor publicado para a base de dados nacional. O intervalo é um pressuposto.
- A Drucksache alemã é uma estimativa ex ante de um governo que defendia a lei. Os Länder críticos (Baviera) puseram mais pessoal. Por isso o ponto alto usa inspecções trimestrais e o custo por posto sobe até €90 mil.
- Perguntas a fazer: ao ICAD e ao Infarmed, o custo anual de uma equipa de inspecção e o seu número de inspecções por inspector; à ARUC (Malta), o relatório e contas.

## Script

```python
fte=(4,6,7); custo_fte=(0.045,0.060,0.090)
fixo=[f*c for f,c in zip(fte,custo_fte)]          # 0.18 / 0.36 / 0.63
min_clube=707+0.4*207+4*60                         # ~1030 min
min_alto=min_clube+3*207                           # inspecção trimestral
eur_h=(32,40,53); amostras=(1,2,4); preco=(280,330,670)
manut=(0.05,0.10,0.20); avaliacao=(0.10,0.20,0.30)
def custo(n,k):
    m=min_alto if k==2 else min_clube
    return fixo[k]+n*m/60*eur_h[k]/1e6+n*amostras[k]*preco[k]/1e6+manut[k]+avaliacao[k]
# n = 18 / 28 / 37 clubes
```
