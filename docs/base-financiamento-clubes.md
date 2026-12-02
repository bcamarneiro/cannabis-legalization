# Financiamento de um clube: caixa até se pagar, quotas de fundadores e ponto de equilíbrio

Nota de trabalho para a bead hal-mzzm. Responde às críticas da revisão de 01-12-2026 ao Anexo A: o capital de giro ficava abaixo de meio ano de custos; o gap e o ponto de equilíbrio eram circulares; havia três modelos de quotas de fundadores. Data: 02-12-2026. Revista três vezes na mesma data por um revisor adversarial; esta versão incorpora as três revisões.

Não muda o custo anual do clube (€280.600-407.200, Anexo A), o subsídio de arranque (€50-100 mil, central €75 mil, que entra no balanço do capítulo 8) nem a quota de referência do clube central (€72/mês sem IVA, €30 de quota e ~€42 pagos por grama, que é a base do IVA no capítulo 8). Nos cenários favorável e desfavorável usa-se a quota que cobre o custo de cada um; o que acontece com €72 em todos vai na sensibilidade. Os custos são estimativa dos autores, sem fonte externa: os números abaixo herdam essa incerteza, e por isso vão em três cenários e em duas leituras, e não num número só.

As contas estão em `docs/base-financiamento-clubes.py`: `python3 docs/base-financiamento-clubes.py` dá a leitura A e `python3 docs/base-financiamento-clubes.py duplo` a leitura B.

## Resumo

- **Um clube de 400 membros precisa de €224-366 mil de caixa** até a receita das quotas cobrir os custos do mês, conforme o cenário e a leitura da linha de infra-estrutura (abaixo). O pico chega 12 a 24 meses depois da primeira distribuição. O anexo diz €168-252 mil, com um capital de giro de €100-150 mil abaixo de meio ano de custos.
- **O crédito de €40 mil do mix do anexo não chega, salvo no cenário favorável da leitura A.** Com o subsídio de €75 mil, o crowdfunding de €15 mil e os fundadores de cada cenário, o clube precisa de €17 / 71 / 143 mil de crédito (favorável, central, desfavorável) na leitura A, e de €63 / 122 / 206 mil na leitura B. O subsídio de €50-100 mil desloca isto €25 mil para cada lado. Cada cenário cobra a quota que cobre o seu custo (€58,5 / 71,6 / 84,8); com €72 em todos, o desfavorável precisa de €199 mil na leitura A e não recupera na B.
- **Pago com todo o excedente em regime, esse crédito acaba 25 a 38 meses depois da primeira distribuição na leitura A e 54 a 88 meses na leitura B**, e só se a lei deixar (ponto seguinte). Nesses anos o clube não entrega excedente ao ICAD. Com 15% menos membros do que os 400, o central na leitura B fica com um défice de cerca de €15 mil por ano e não paga a dívida.
- **A regra do excedente atrasa ou impede o pagamento da dívida de arranque.** O anexo manda doar ao ICAD tudo o que passe de custos mais uma reserva de 10%, e limita a reserva a 10% dos custos anuais. Amortizar um empréstimo não é custo. Propõe-se que o serviço da dívida de arranque, contratada com uma instituição de crédito autorizada, conte antes do excedente. O preço não muda.
- **As quotas de fundadores são um só modelo**, o dos três escalões: 170-270 pessoas, €70.000-117.500, média €412-435 (€426 no central). São pré-pagamentos a devolver em crédito no clube (€90.500-153.000), e esse crédito sai da receita dos primeiros dois anos. O modelo de caixa já o desconta.
- **O ponto de equilíbrio passa a ser uma tabela custo × quota.** Com €72/mês, o clube equilibra com ~320, ~400 ou ~480 membros (custos baixos, centrais, altos). Um clube de 200 membros com a mesma equipa precisa de €111-160/mês, e não dos €83 do anexo.
- **Sem subsídio, o crédito necessário sobe para €92-281 mil.** A conclusão do anexo sobre o cenário sem subsídio fica e reforça-se.

## A linha de infra-estrutura: duas leituras

O custo anual do anexo tem «Infraestrutura €30.000-50.000» (instalações de cultivo, irrigação, ventilação, iluminação LED, controlo climático). A tabela de arranque tem «Equipamento cultivo €40.000-60.000» e «Instalações (arrendamento + adaptações) €20.000-30.000». Descrevem o mesmo equipamento, e o anexo não diz como se relacionam.

- **Leitura A:** a linha anual é a amortização do equipamento comprado no arranque e não sai em caixa nos primeiros anos. Fica como margem para pagar dívida. O problema desta leitura é a vida útil que implica: €30-50 mil por ano para €60-90 mil de arranque dá menos de dois anos a um equipamento que dura mais.
- **Leitura B:** a linha anual sai em caixa (renovação, manutenção pesada, aluguer de equipamento) além do que se compra no arranque.

O anexo não deixa escolher entre elas, e a nota dá as duas.

## Pressupostos

| Pressuposto | Valor | De onde vem |
| :---- | :---- | :---- |
| Custo anual a 400 membros, com reserva | €280.600 / 343.900 / 407.200 | Anexo A, «Custo total clube»; o central é o ponto médio |
| Reserva (10%) | €25.500 / 31.250 / 37.000 | Anexo A |
| Linhas que crescem com os membros | energia, insumos e sementes: €26.000 / 34.000 / 42.000 a 400 membros | Anexo A, custos de cultivo. Os testes ficam fixos, o que pesa para o lado prudente |
| Investimento de arranque | adaptações €20-30 mil + equipamento €40-60 mil: **€60.000 / 75.000 / 90.000** | Tabela «Fase de Arranque» do anexo. A linha «arrendamento + adaptações» conta-se aqui só pelas adaptações, ao contrário do rótulo do anexo: a renda, as licenças e os seguros saem dos custos correntes, para não os contar duas vezes. A tabela do Passo 2 (instalações €25-40 mil, equipamento €30-50 mil) deixa de valer |
| Seis meses da licença à primeira distribuição | salários (equipa reduzida) €40-50 mil; cultivo sem infra-estrutura, meio ano, €15-24 mil; custos fixos com a renda, meio ano, €9,5-14,5 mil; conformidade sem testes, meio ano, €4,5-7,5 mil; testes da primeira colheita, um mês, €1.500-3.600. **Total €70.500 / 85.050 / 99.600** | Passo 2 do anexo para os salários, refeitos: o cultivador (1,5 FTE) e meio posto de gestão durante seis meses, mais um Oficial de Prevenção nos dois últimos, com encargos de 23,75%, dão €39.500-49.000. O resto é metade das linhas anuais, e os testes um duodécimo |
| Membros à abertura | os fundadores: 270 / 220 / 170 | Escalões de fundadores do anexo |
| Rampa até 400 membros | linear, em 12 / 15 / 18 meses | Pressuposto dos autores; é o «12-18 meses» do anexo |
| Quota | a que cobre o custo com reserva a 400 membros: €58,5 / 71,6 / 84,8 por mês | Anexo A («€58-85/mês»). É circular de propósito: mede a caixa de um clube cujo preço cobre os custos. Com €72 em todos os cenários, ver a sensibilidade |
| Crédito dos fundadores | cada escalão gasta o crédito ao ritmo do quadro (€300 em 12 meses, €650 em 18, €1.400 em 24) e paga com ele a quota inteira | Quadro de escalões do anexo |
| Juros, abandono, IVA | não contados | Ver «Limites» |

## Caixa até se pagar

| Cenário | Arranque + 6 meses | Pico, leitura A | Pico, leitura B | Quota |
| :---- | :---- | :---- | :---- | :---- |
| Favorável | €130.500 | **€224.200** (mês 18) | **€270.400** (mês 24) | €58,5 |
| Central | €160.050 | **€254.500** (mês 12) | **€305.800** (mês 18) | €71,6 |
| Desfavorável | €189.600 | **€303.000** (mês 13) | **€366.500** (mês 17) | €84,8 |

Os meses contam-se desde a primeira distribuição. Cada mês de atraso entre a licença e a primeira distribuição acrescenta cerca de €11.500-16.000 na leitura A e €14.000-20.000 na B.

## Fontes e o que falta

| Fonte | Favorável | Central | Desfavorável | Devolve-se? |
| :---- | :---- | :---- | :---- | :---- |
| Subsídio de arranque | €75.000 | €75.000 | €75.000 | Não (se cumprir os objectivos). O anexo paga-o em duas metades, na aprovação e seis meses depois; a segunda chega por volta da primeira distribuição, antes do pico |
| Fundadores (pré-pagamentos) | €117.500 | €93.750 | €70.000 | Em crédito no clube, já descontado na caixa |
| Crowdfunding (donativo) | €15.000 | €15.000 | €15.000 | Não |
| **Crédito necessário, leitura A** | **€16.700** | **€70.700** | **€143.000** | Sim |
| **Crédito necessário, leitura B** | **€62.900** | **€122.000** | **€206.500** | Sim |
| Mês em que o crédito acaba, A / B | 25 / 54 | 31 / 69 | 38 / 88 | |

O mix do anexo tem €40 mil de crédito cooperativo: na leitura A sobram €23 mil no favorável e faltam €31 mil no central e €103 mil no desfavorável. Que a banca empreste €71-206 mil a uma associação sem historial é pressuposto, e o mês em que o crédito acaba supõe que todo o excedente vai para a dívida e nada para imprevistos.

**Sem subsídio**, o crédito necessário é €91.700 / 145.700 / 218.000 na leitura A e €137.900 / 197.000 / 281.500 na leitura B.

**Sensibilidade** (central, leitura A): com uma rampa de 24 meses, o crédito necessário sobe para €107 mil e acaba no mês 40; se o clube ficar pelos 340 membros, sobe para €105 mil e acaba no mês 74. Na leitura B, com 340 membros, o clube fica com um défice de cerca de €15 mil por ano e não paga a dívida. **Com €72 em todos os cenários**, o favorável não precisa de crédito; o desfavorável precisa de ~480 membros para equilibrar e, com 400, precisa de €199 mil de crédito e só o paga no mês 116 (leitura A) ou fica com um défice de cerca de €25 mil por ano (leitura B).

## A regra do excedente

O anexo diz: «Qualquer surplus financeiro (receitas > custos + reserva operacional 10%) é **automaticamente doado** ao ICAD» e «Acumulação máxima 10% custos anuais; excedente doado ICAD». A mesma regra repete-se nos capítulos 5, 8 e 16.

O reembolso de um empréstimo não é custo. Com a regra como está, na leitura A a amortização da infra-estrutura é custo e fica no clube, e paga a dívida mais devagar (no central, cerca de um ano mais tarde). Na leitura B, a única margem é a reserva que se acumula em cada ano (€25.500-37.000), sem nada para imprevistos, e o saldo da reserva não pode passar de €28-41 mil.

Correcção proposta: **o serviço da dívida de arranque (juros e capital), contratada com uma instituição de crédito autorizada, prevista no plano aprovado pelo ICAD e publicada nas contas, conta como custo para efeitos do excedente, até a dívida acabar. Empréstimos de membros, da direcção, de funcionários ou de partes relacionadas não contam.** O plano é o «plano de negócios validado» que o anexo já exige para o subsídio. A quota não muda, e por isso não mexe no IVA do capítulo 8.

## Ponto de equilíbrio

Custo fixo (sem as linhas que crescem com os membros) e custo por membro, a partir do custo a 400 membros: €229.100 + €65 por membro e por ano; €278.650 + €85; €328.200 + €105. A reserva é 10% do custo de operação.

**Membros para equilibrar, por quota mensal (sem IVA):**

| Custos | €60 | €72 | €85 | €100 |
| :---- | :---- | :---- | :---- | :---- |
| Baixos | 389 | 318 | 266 | 223 |
| Centrais | 489 | 398 | 331 | 277 |
| Altos | 597 | 482 | 399 | 333 |

**Quota necessária por dimensão, com a mesma equipa de 4,5 FTE e as mesmas instalações:**

| Membros | Custos baixos | Centrais | Altos |
| :---- | :---- | :---- | :---- |
| 200 | €111 | €136 | €160 |
| 300 | €76 | €93 | €110 |
| 400 | €58,5 | €71,6 | €84,8 |
| 500 | €48 | €59 | €70 |

Um clube de 200 membros só se aguenta com uma equipa mais pequena, o que o anexo não modela. A 500 membros com a mesma equipa e as mesmas instalações, os custos centrais dão €353 mil e €59/mês; se a equipa e a infra-estrutura crescerem com os membros, a quota sobe.

## Limites

- **Juros:** não contados. A 6% ao ano (hipótese de taxa, sem fonte), desde o arranque até a dívida acabar, seriam €1-19 mil na leitura A e €10-70 mil na B, e atrasariam o fim da dívida até 22 meses.
- **Abandono:** o anexo espera 15-25% de saída por ano. A rampa é líquida (entradas menos saídas); a sensibilidade de 340 membros mostra o efeito de não chegar aos 400.
- **IVA nos custos:** o anexo não diz se os custos incluem IVA. Na parte isenta (as quotas, na leitura dos autores), o clube não deduz o IVA que paga, o que pode subir os custos, a começar pelo arranque (23% de €60-90 mil são €13.800-20.700). Não está contado.
- **Fundadores:** com metade dos fundadores do cenário central (110 pessoas, €47.000), o crédito necessário sobe de €71 mil para €123 mil na leitura A e de €122 mil para €165 mil na B.
- **Passo 1** (constituição, candidatura, consultoria; €5.500-13.000): pago pelos fundadores antes da licença, fora desta conta.

## O que muda no Anexo A e nos outros capítulos

- Fase de Arranque: o capital de giro e o total passam a vir desta nota. A tabela do Passo 2 deixa de ter valores próprios.
- Gap e síntese: os três cenários e as duas leituras, em vez de «€200k necessários» e «gap residual €0 a €52.000».
- Fundadores: um só modelo, o dos escalões. Saem os «10-20 fundadores × €300-650» do Passo 1 como quota de fundador (são o custo do Passo 1, pago por um núcleo), os «200 × €200-250» do Passo 2, os «200 × €350» da síntese e a nota que dava as três hipóteses por reconciliar.
- Ponto de equilíbrio: as duas tabelas acima. Os clubes pequeno (€200.000 e €83, com a nota dos €255.100 e €106) e grande (€380.000, €63) passam aos valores desta nota.
- Regra do excedente: a excepção para o serviço da dívida de arranque, no Anexo A e onde a regra se escreve por extenso, nos capítulos 8 e 16 (o capítulo 5 só a nomeia).
- Cenário sem subsídio: os números acima em vez da tabela de €200.000; a conclusão fica.
- Prazo até ao equilíbrio: o «12-18 meses após a primeira colheita» passa a 12-24 meses até ao pico da necessidade, e 25-88 meses até a dívida acabar.
- Não mudam: o custo anual, a quota de €72 e a opção 3, e o subsídio.
