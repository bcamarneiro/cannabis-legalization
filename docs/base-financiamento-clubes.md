# Financiamento de um clube: caixa até se pagar, quotas de fundadores e ponto de equilíbrio

Nota de trabalho para a bead hal-mzzm. Responde às críticas da revisão de 01-12-2026 ao Anexo A: o capital de giro ficava abaixo de meio ano de custos; o gap e o ponto de equilíbrio eram circulares; havia três modelos de quotas de fundadores. Data: 02-12-2026.

Não muda o custo anual do clube (€280.600-407.200, Anexo A), o subsídio de arranque (€50-100 mil, central €75 mil, que entra no balanço do capítulo 8) nem a quota de referência (€72/mês sem IVA, €30 de quota e ~€42 pagos por grama, que é a base do IVA no capítulo 8). Os custos são estimativa dos autores, sem fonte externa: os números abaixo herdam essa incerteza, e por isso vão em três cenários e não num número só.

As contas estão em `docs/base-financiamento-clubes.py`, que se corre com `python3 docs/base-financiamento-clubes.py` (leitura principal) ou com o argumento `duplo` (leitura alternativa da infra-estrutura, abaixo).

## Resumo

- **Um clube de 400 membros precisa de €200-300 mil de caixa** (central ~€246 mil) até a receita das quotas cobrir os custos do mês. O pico de necessidade chega 12-13 meses depois da primeira distribuição. O anexo dizia €168-252 mil, com um capital de giro de €100-150 mil abaixo de meio ano de custos.
- **Com o mix do anexo** (subsídio €75 mil, fundadores, crédito cooperativo €40 mil, crowdfunding €15 mil), **sobram ~€50 mil no cenário favorável, faltam ~€22 mil no central e ~€99 mil no desfavorável.** O subsídio de €50-100 mil desloca isto €25 mil para cada lado. O que falta é crédito, e paga-se com o excedente do clube em regime em 1-3 anos, se a lei deixar (ponto seguinte).
- **A regra do excedente impede hoje o clube de pagar a dívida de arranque.** O anexo manda doar ao ICAD tudo o que passe de custos mais uma reserva de 10%, e limita a reserva a 10% dos custos anuais. Amortizar um empréstimo não é custo. Propõe-se que o serviço da dívida de arranque, declarado no plano aprovado pelo ICAD, conte antes do excedente. Assim o preço não muda.
- **As quotas de fundadores são um só modelo**, o dos três escalões: 170-270 pessoas, €70.000-117.500, média ~€426. São pré-pagamentos a devolver em crédito de compra (€90.500-153.000), e esse crédito sai da receita dos primeiros 1-3 anos. O modelo de caixa já o desconta.
- **O ponto de equilíbrio passa a ser uma tabela custo × quota.** Com €72/mês, o clube equilibra com ~320, ~400 ou ~480 membros (custos baixos, centrais, altos). Um clube de 200 membros com a mesma equipa precisa de €111-160/mês, e não dos €83 do anexo.

## Pressupostos

| Pressuposto | Valor | De onde vem |
| :---- | :---- | :---- |
| Custo anual a 400 membros, com reserva | €280.600 / 343.900 / 407.200 | Anexo A, «Custo total clube»; o central é o ponto médio |
| Reserva (10%) | €25.500 / 31.250 / 37.000 | Anexo A |
| Linhas que crescem com os membros | energia, insumos e sementes: €26.000 / 34.000 / 42.000 a 400 membros | Anexo A, custos de cultivo. Os testes ficam fixos, o que pesa para o lado prudente |
| Infra-estrutura anual (€30.000 / 40.000 / 50.000) | Leitura principal: é a amortização ou renovação do equipamento comprado no arranque, e não sai em caixa nos primeiros anos | A linha descreve o mesmo equipamento que a tabela de arranque (iluminação, ventilação, irrigação, clima). Contá-la duas vezes subiria a necessidade de caixa em €44-63 mil (leitura `duplo`) |
| Investimento de arranque | adaptações €20-30 mil + equipamento €40-60 mil: **€60.000 / 75.000 / 90.000** | Tabela «Fase de Arranque» do anexo. A renda, as licenças e os seguros saem dos custos correntes, para não os contar duas vezes. A tabela do Passo 2 (instalações €25-40 mil, equipamento €30-50 mil) deixa de valer |
| Seis meses da licença à primeira distribuição | Salários (equipa reduzida) €40-50 mil; cultivo sem infra-estrutura, meio ano, €15-24 mil; custos fixos, meio ano, €9,5-14,5 mil; conformidade sem testes, meio ano, €4,5-7,5 mil. **Total €69.000 / 82.500 / 96.000** | Passo 2 do anexo para os salários (refeito: o cultivador e meio posto de gestão, meio ano, mais um Oficial de Prevenção nos dois últimos meses, com encargos de 23,75%, dão €39.500-49.000); o resto é metade das linhas anuais |
| Membros à abertura | os fundadores: 270 / 220 / 170 | Escalões de fundadores do anexo |
| Rampa até 400 membros | linear, em 12 / 15 / 18 meses | Pressuposto dos autores; é o «12-18 meses» do anexo |
| Quota | a que cobre o custo com reserva a 400 membros: €58,5 / 71,6 / 84,8 por mês; a parte por grama é a quota menos €30 | Anexo A («€58-85/mês») |
| Crédito dos fundadores | cada escalão gasta o crédito ao ritmo do quadro (€300 em 12 meses, €650 em 18, €1.400 em 24), mas nunca mais por mês do que a parte paga por grama | O Ouro daria €58/mês, mais do que os ~€42 pagos por grama no cenário central; o crédito dura mais, e o total não muda |

## Caixa até se pagar

| Cenário | Arranque + 6 meses | Pico da necessidade | Mês do pico (desde a 1.ª distribuição) | Excedente mensal em regime |
| :---- | :---- | :---- | :---- | :---- |
| Favorável | €129.000 | **€197.400** | 12 | €4.600 |
| Central | €157.500 | **€245.900** | 12 | €5.900 |
| Desfavorável | €186.000 | **€298.500** | 13 | €7.300 |

Em regime, o excedente mensal é a reserva mais a infra-estrutura, divididas por 12. É ele que paga o crédito. Na leitura `duplo`, os picos sobem para €241.200 / 294.200 / 361.700.

## Fontes e o que falta

| Fonte | Favorável | Central | Desfavorável | Devolve-se? |
| :---- | :---- | :---- | :---- | :---- |
| Subsídio de arranque | €75.000 | €75.000 | €75.000 | Não (se cumprir os objectivos) |
| Fundadores (pré-pagamentos) | €117.500 | €93.750 | €70.000 | Em crédito de compra, já descontado na caixa |
| Crédito cooperativo | €40.000 | €40.000 | €40.000 | Sim |
| Crowdfunding (donativo) | €15.000 | €15.000 | €15.000 | Não |
| **Total** | **€247.500** | **€223.750** | **€200.000** | |
| **Pico da necessidade** | €197.400 | €245.900 | €298.500 | |
| **Sobra (+) ou falta (−)** | **+€50.100** | **−€22.150** | **−€98.500** | |

Com subsídio de €50 mil ou de €100 mil, a sobra ou a falta desce ou sobe €25 mil. O que falta cobre-se com mais crédito (€62.150 no central e €138.500 no desfavorável, contando os €40 mil do mix). Ao ritmo do excedente em regime, isso paga-se em cerca de 11 meses no central (€62.150 a €71.250/ano) e em cerca de 19 meses no desfavorável (€138.500 a €87.000/ano), contados desde o fim da rampa (mês 15 e mês 18).

## A regra do excedente

O anexo diz: «Qualquer surplus financeiro (receitas > custos + reserva operacional 10%) é **automaticamente doado** ao ICAD» e «Acumulação máxima 10% custos anuais; excedente doado ICAD».

O reembolso de um empréstimo não é custo. Com a regra como está, um clube que deve €40-140 mil só pode pagá-lo com a reserva, e a reserva não pode passar de 10% dos custos anuais. Isso dá entre €28 mil e €41 mil por ano, se toda a reserva for para a dívida e nenhuma para imprevistos.

Correcção proposta: **o serviço da dívida de arranque (juros e capital), previsto no plano aprovado pelo ICAD e publicado nas contas, conta como custo para efeitos do excedente, até a dívida acabar.** Não muda a quota, e por isso não mexe no IVA do capítulo 8.

## Ponto de equilíbrio

Custo fixo (sem as linhas que crescem com os membros) e custo por membro, a partir do custo a 400 membros: €229.100 + €65 por membro e por ano; €278.650 + €85; €328.200 + €105. A reserva é 10% do custo de operação.

**Membros para equilibrar, por quota mensal (sem IVA):**

| Custos | €60 | €72 | €85 | €100 |
| :---- | :---- | :---- | :---- | :---- |
| Baixos | 389 | 318 | 266 | 223 |
| Centrais | 489 | 398 | 331 | 277 |
| Altos | 597 | 482 | 399 | 333 |

**Quota necessária por dimensão, com a mesma equipa de 4,5 FTE:**

| Membros | Custos baixos | Centrais | Altos |
| :---- | :---- | :---- | :---- |
| 200 | €111 | €136 | €160 |
| 300 | €76 | €93 | €110 |
| 400 | €58,5 | €71,6 | €84,8 |
| 500 | €48 | €59 | €70 |

Um clube de 200 membros só se aguenta com uma equipa mais pequena, o que o anexo não modela. A 500 membros, os custos centrais dão €353 mil e €59/mês, e não os €380 mil e €63 do anexo.

## O que muda no Anexo A

- Fase de Arranque: o capital de giro e o total passam a vir desta nota. A tabela do Passo 2 deixa de ter valores próprios.
- Gap e síntese: os três cenários acima, em vez de «€200k necessários» e «gap residual €0 a €52.000».
- Fundadores: um só modelo, o dos escalões. Saem os «200 × €200-250» do Passo 2 e os «200 × €350» da síntese.
- Ponto de equilíbrio: as duas tabelas acima. Os clubes pequeno (€200.000, €83) e grande (€380.000, €63) passam aos valores desta nota.
- Regra do excedente: a frase sobre o serviço da dívida de arranque.
- Não mudam: o custo anual, a quota de €72 e a opção 3, o subsídio e o cenário sem subsídio (a conclusão dele fica, porque a necessidade sobe).
