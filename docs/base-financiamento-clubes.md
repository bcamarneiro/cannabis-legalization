# Financiamento de um clube: caixa até se pagar, quotas de fundadores e ponto de equilíbrio

Nota de trabalho para a bead hal-mzzm. Responde às críticas da revisão de 01-12-2026 ao Anexo A: o capital de giro ficava abaixo de meio ano de custos; o gap e o ponto de equilíbrio eram circulares; havia três modelos de quotas de fundadores. Data: 02-12-2026. Revista três vezes na mesma data por um revisor adversarial; esta versão incorpora as três revisões e foi refeita com os custos de `docs/base-custos-clube.md` (bead hal-y3v5).

O custo anual do clube passa a €262.500 / 320.200 / 436.300 a 400 membros, com a reserva (o do Anexo A era €280.600-407.200); as linhas e as fontes estão em `docs/base-custos-clube.md`. O subsídio de arranque (€50-100 mil, central €75 mil, que entra no balanço do capítulo 8) não muda. A quota deixa de ser os €72/mês do anexo (€30 de quota e €2,10/g × 20 g) e passa a ser a que cobre o custo de cada cenário, como diz a opção 3 do anexo; o que acontece com €72 em todos vai na sensibilidade. Parte dos custos tem fonte e parte é estimativa dos autores: os números abaixo herdam essa incerteza, e por isso vão em três cenários e em duas leituras, e não num número só.

As contas estão em `docs/base-financiamento-clubes.py`: `python3 docs/base-financiamento-clubes.py` dá a leitura A e `python3 docs/base-financiamento-clubes.py duplo` a leitura B.

## Resumo

- **Um clube de 400 membros precisa de €251-382 mil de caixa** até a receita das quotas cobrir os custos do mês, conforme o cenário e a leitura da linha de infra-estrutura (abaixo). O pico chega 16 a 24 meses depois da primeira distribuição. O anexo dizia €168-252 mil, com um capital de giro de €100-150 mil abaixo de meio ano de custos.
- **O crédito de €40 mil do mix do anexo não chega em nenhum cenário.** Com o subsídio de €75 mil, o crowdfunding de €15 mil e os fundadores de cada cenário, o clube precisa de €43 / 98 / 198 mil de crédito (favorável, central, desfavorável) na leitura A, e de €63 / 121 / 222 mil na leitura B. No favorável da leitura A faltam €3 mil. O subsídio de €50-100 mil desloca isto €25 mil para cada lado. Cada cenário cobra a quota que cobre o seu custo (€54,7 / 66,7 / 90,9); com €72 em todos, o desfavorável precisa de €582 mil na leitura A e não paga a dívida.
- **Pago com todo o excedente em regime, esse crédito acaba 38 a 61 meses depois da primeira distribuição na leitura A e 56 a 88 meses na leitura B**, e só se a lei deixar (ponto seguinte). Nesses anos o clube não entrega excedente ao ICAD. Com 15% menos membros do que os 400 e a quota dos 400, o central não paga a dívida na leitura A (excedente de ~€2 mil por ano) e fica com um défice de cerca de €13 mil por ano na B.
- **A regra do excedente atrasa ou impede o pagamento da dívida de arranque.** O anexo manda doar ao ICAD tudo o que passe de custos mais uma reserva de 10%, e limita a reserva a 10% dos custos anuais. Amortizar um empréstimo não é custo. Propõe-se que o serviço da dívida de arranque, contratada com uma instituição de crédito autorizada, conte antes do excedente. O preço não muda.
- **As quotas de fundadores são um só modelo**, o dos três escalões: 170-270 pessoas, €70.000-117.500, média €412-435 (€426 no central). São pré-pagamentos a devolver em crédito no clube (€90.500-153.000), e esse crédito sai da receita dos primeiros dois anos. O modelo de caixa já o desconta.
- **O ponto de equilíbrio passa a ser uma tabela custo × quota.** Com €72/mês, o clube equilibra com ~290, ~370 ou ~540 membros (custos baixos, centrais, altos). Um clube de 200 membros com a mesma equipa precisa de €103-164/mês, e não dos €83 que o anexo tinha.
- **Sem subsídio, o crédito necessário sobe para €118-297 mil.** A conclusão do anexo sobre o cenário sem subsídio fica e reforça-se.

## A linha de infra-estrutura: duas leituras

O custo anual do anexo tinha «Infraestrutura €30.000-50.000» (instalações de cultivo, irrigação, ventilação, iluminação LED, controlo climático). A tabela de arranque tem «Equipamento cultivo €40.000-60.000» e «Instalações (arrendamento + adaptações) €20.000-30.000». Descrevem o mesmo equipamento, e o anexo não diz como se relacionam. A nota de custos reduz a linha anual a €12 / 15 / 18 mil, que é a amortização a cinco anos do equipamento de arranque (€60-90 mil).

- **Leitura A (a principal):** a linha anual é a amortização do equipamento comprado no arranque e não sai em caixa nos primeiros anos. Fica como margem para pagar dívida. Com €12-18 mil por ano para €60-90 mil de arranque, a vida útil que implica é de cinco anos, o juízo de amortização de Caulkins. A substituição do equipamento, ao fim desses cinco anos, não está nas contas: ver «A regra do excedente».
- **Leitura B:** a linha anual sai em caixa (renovação, manutenção pesada, aluguer de equipamento) além do que se compra no arranque.

O anexo não deixa escolher entre elas, e a nota dá as duas.

## Pressupostos

| Pressuposto | Valor | De onde vem |
| :---- | :---- | :---- |
| Custo anual a 400 membros, com reserva | €262.500 / 320.200 / 436.300 | `docs/base-custos-clube.md`, tabela refeita (o Anexo A tinha €280.600 / 343.900 / 407.200) |
| Reserva (10% dos custos sem ela) | €23.900 / 29.100 / 39.700 | `docs/base-custos-clube.md`; o modelo de caixa cobra-a sempre, porque só mede os anos da dívida; pela regra, só se cobra até ao tecto de 10% dos custos anuais |
| Linhas que crescem com os membros | energia, insumos e sementes: €29.000 / 37.900 / 77.200 a 400 membros | `docs/base-custos-clube.md`, custos de cultivo. Os testes ficam fixos, o que pesa para o lado prudente |
| Investimento de arranque | adaptações €20-30 mil + equipamento €40-60 mil: **€60.000 / 75.000 / 90.000** | Tabela «Fase de Arranque» do anexo. A linha «arrendamento + adaptações» conta-se aqui só pelas adaptações, ao contrário do rótulo do anexo: a renda, as licenças e os seguros saem dos custos correntes, para não os contar duas vezes. A tabela do Passo 2 (instalações €25-40 mil, equipamento €30-50 mil) deixa de valer |
| Seis meses da licença à primeira distribuição | salários (equipa reduzida) €39.400-49.800; cultivo sem infra-estrutura, meio ano, €16.500 / 21.500 / 41.600; custos fixos com a renda, meio ano, €8.500 / 12.500 / 17.200; conformidade sem testes, meio ano, €4.700 / 6.900 / 8.500; testes da primeira colheita, um mês, €1.500 / 2.200 / 4.700. **Total €70.700 / 87.600 / 121.700** | Passo 2 do anexo para os salários, refeitos: o cultivador (1,5 FTE) e meio posto de gestão durante seis meses, mais um Oficial de Prevenção nos dois últimos, com os encargos de cada cenário (23,6-25,75%). O resto é metade das linhas anuais, e os testes um duodécimo |
| Membros à abertura | os fundadores: 270 / 220 / 170 | Escalões de fundadores do anexo |
| Rampa até 400 membros | linear, em 12 / 15 / 18 meses | Pressuposto dos autores; é o «12-18 meses» do anexo |
| Quota | a que cobre o custo com reserva a 400 membros: €54,7 / 66,7 / 90,9 por mês | `docs/base-custos-clube.md` (€55-91/mês). É circular de propósito: mede a caixa de um clube cujo preço cobre os custos. Com €72 em todos os cenários, ver a sensibilidade |
| Crédito dos fundadores | cada escalão gasta o crédito ao ritmo do quadro (€300 em 12 meses, €650 em 18, €1.400 em 24) e paga com ele a quota inteira | Quadro de escalões do anexo |
| Juros, abandono, IVA | não contados | Ver «Limites» |

## Caixa até se pagar

| Cenário | Arranque + 6 meses | Pico, leitura A | Pico, leitura B | Quota |
| :---- | :---- | :---- | :---- | :---- |
| Favorável | €130.700 | **€250.700** (mês 18) | **€270.700** (mês 24) | €54,7 |
| Central | €162.600 | **€281.800** (mês 18) | **€304.300** (mês 18) | €66,7 |
| Desfavorável | €211.700 | **€357.700** (mês 16) | **€382.300** (mês 17) | €90,9 |

Os meses contam-se desde a primeira distribuição. Cada mês de atraso entre a licença e a primeira distribuição acrescenta cerca de €12.000-20.000 na leitura A e €13.000-22.000 na B.

## Fontes e o que falta

| Fonte | Favorável | Central | Desfavorável | Devolve-se? |
| :---- | :---- | :---- | :---- | :---- |
| Subsídio de arranque | €75.000 | €75.000 | €75.000 | Não (se cumprir os objectivos). O anexo paga-o de uma vez, quando o clube abre (licenciado e a operar), por volta da primeira distribuição e antes do pico; nada a reembolsar |
| Fundadores (pré-pagamentos) | €117.500 | €93.750 | €70.000 | Em crédito no clube, já descontado na caixa |
| Crowdfunding (donativo) | €15.000 | €15.000 | €15.000 | Não |
| **Crédito necessário, leitura A** | **€43.200** | **€98.000** | **€197.700** | Sim |
| **Crédito necessário, leitura B** | **€63.200** | **€120.500** | **€222.300** | Sim |
| Mês em que o crédito acaba, A / B | 38 / 56 | 48 / 73 | 61 / 88 | |

O mix do anexo tem €40 mil de crédito cooperativo: na leitura A faltam €3 mil no favorável, €58 mil no central e €158 mil no desfavorável. Que a banca empreste €43-222 mil a uma associação sem historial é pressuposto, e o mês em que o crédito acaba supõe que todo o excedente vai para a dívida e nada para imprevistos.

**Sem subsídio**, o crédito necessário é €118.200 / 173.000 / 272.700 na leitura A e €138.200 / 195.500 / 297.300 na leitura B.

**Sensibilidade** (central): com uma rampa de 24 meses, o crédito necessário sobe para €139 mil e acaba no mês 61 na leitura A, e para €165 mil e mês 92 na B. Se o clube ficar pelos 340 membros e mantiver a quota dos 400 (€66,7), não paga a dívida: na leitura A sobram só ~€2 mil por ano, e na B falta ~€13 mil por ano. Se a quota cobrir o custo a 340 membros (€76,9/mês), o crédito necessário é €83 mil e acaba no mês 44 na leitura A, e €105 mil e mês 67 na B. **Com €72 em todos os cenários**, o favorável não precisa de crédito; o desfavorável precisa de ~540 membros para equilibrar e, com 400, precisa de €582 mil de crédito (€762 mil na leitura B) e nunca o paga: fica com um défice de cerca de €33 mil por ano na leitura A e €51 mil na B.

## A regra do excedente

O anexo diz: «Qualquer surplus financeiro (receitas > custos + reserva operacional 10%) é **automaticamente doado** ao ICAD» e «Acumulação máxima 10% custos anuais; excedente doado ICAD». A mesma regra repete-se nos capítulos 5, 8 e 16.

O reembolso de um empréstimo não é custo. Na leitura A, a amortização da infra-estrutura (€12-18 mil por ano) é custo e fica no clube, e paga a dívida; mas isso só vale com os custos lidos em contas. Lida em caixa, a regra manda a amortização ao ICAD quando a reserva está no tecto, e nada a guarda para substituir o equipamento: a proposta de um fundo de renovação, fora do tecto da reserva, está em `docs/base-custos-clube.md`, «O que fica para os autores», 3. Na leitura B, a única margem é a reserva que se acumula em cada ano (€23.900-39.700), sem nada para imprevistos, e o saldo da reserva não pode passar de 10% dos custos anuais sem ela, €24-40 mil.

Correcção proposta: **o serviço da dívida de arranque (juros e capital), contratada com uma instituição de crédito autorizada, prevista no plano aprovado pelo ICAD e publicada nas contas, conta como custo para efeitos do excedente, até a dívida acabar. Empréstimos de membros, da direcção, de funcionários ou de partes relacionadas não contam.** O plano é o «plano de negócios validado» que o anexo já exige para o subsídio. A quota não muda, e por isso não mexe no IVA do capítulo 8. A nota de custos propõe ainda alargar a excepção à substituição do equipamento, e é proposta aos autores, não regra.

## Ponto de equilíbrio

Custo fixo (sem as linhas que crescem com os membros) e custo por membro, a partir do custo a 400 membros: €230.600 + €80 por membro e por ano; €278.400 + €104; €351.400 + €212. A reserva é 10% do custo de operação.

**Membros para equilibrar, por quota mensal (sem IVA):**

| Custos | €60 | €72 | €85 | €100 |
| :---- | :---- | :---- | :---- | :---- |
| Baixos | 360 | 294 | 245 | 206 |
| Centrais | 452 | 367 | 304 | 254 |
| Altos | 692 | 539 | 435 | 356 |

**Quota necessária por dimensão, com a mesma equipa de 4,5 FTE e as mesmas instalações:**

| Membros | Custos baixos | Centrais | Altos |
| :---- | :---- | :---- | :---- |
| 200 | €103 | €125 | €164 |
| 300 | €71 | €86 | €115 |
| 400 | €54,7 | €66,7 | €90,9 |
| 500 | €45 | €55 | €76 |

Um clube de 200 membros só se aguenta com uma equipa mais pequena. Com 1,5 Oficiais de Prevenção, como no capítulo 8 (~94), o central custa ~€277.700 e €116/mês (`docs/base-custos-clube.md`). A 500 membros com a mesma equipa e as mesmas instalações, os custos centrais dão €331 mil e €55/mês; se a equipa e a infra-estrutura crescerem com os membros, a quota sobe.

## Limites

- **Juros:** não contados. A 6% ao ano (hipótese de taxa, sem fonte), desde o arranque até a dívida acabar, seriam €4-43 mil na leitura A e €11-76 mil na B, e atrasariam o fim da dívida até 9 meses na A e 23 na B.
- **Abandono:** o anexo espera 15-25% de saída por ano. A rampa é líquida (entradas menos saídas); a sensibilidade de 340 membros mostra o efeito de não chegar aos 400.
- **IVA nos custos:** o anexo não diz se os custos incluem IVA. Na parte isenta (as quotas, na leitura dos autores), o clube não deduz o IVA que paga, o que pode subir os custos, a começar pelo arranque (23% de €60-90 mil são €13.800-20.700). Não está contado.
- **Fundadores:** com metade dos fundadores do cenário central (110 pessoas, €47.000), o crédito necessário sobe de €98 mil para €142 mil na leitura A (a dívida acaba no mês 57, e não no 48) e de €121 mil para €159 mil na B (mês 85, e não 73).
- **Passo 1** (constituição, candidatura, consultoria; €5.500-13.000): pago pelos fundadores antes da licença, fora desta conta.

## O que muda no Anexo A e nos outros capítulos

- Fase de Arranque: o capital de giro e o total passam a vir desta nota. A tabela do Passo 2 deixa de ter valores próprios.
- Gap e síntese: os três cenários e as duas leituras, em vez de «€200k necessários» e «gap residual €0 a €52.000».
- Fundadores: um só modelo, o dos escalões. Saem os «10-20 fundadores × €300-650» do Passo 1 como quota de fundador (são o custo do Passo 1, pago por um núcleo), os «200 × €200-250» do Passo 2, os «200 × €350» da síntese e a nota que dava as três hipóteses por reconciliar.
- Ponto de equilíbrio: as duas tabelas acima. Os clubes pequeno (€200.000 e €83, com a nota dos €255.100 e €106) e grande (€380.000, €63) passam aos valores desta nota, e os do clube de 200 membros também à nota de custos.
- Regra do excedente: a excepção para o serviço da dívida de arranque, no Anexo A e onde a regra se escreve por extenso, nos capítulos 8 e 16 (o capítulo 5 só a nomeia).
- Cenário sem subsídio: os números acima em vez da tabela de €200.000; a conclusão fica.
- Prazo até ao equilíbrio: o «12-18 meses após a primeira colheita» passa a 16-24 meses até ao pico da necessidade, e 38-88 meses até a dívida acabar.
- Mudam: o custo anual, que passa a €262.500 / 320.200 / 436.300 (tabela e fontes em `docs/base-custos-clube.md`), e a quota, que deixa de ser os €72 e passa a ser a que cobre o custo (opção 3 à letra). Não mudam: a opção 3 e o subsídio.
