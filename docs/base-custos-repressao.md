# Base de custos de repressão da canábis: fontes publicadas e estimativa de baixo para cima

Nota de trabalho para a issue #64. Diz o que as fontes publicadas permitem estimar. A base c foi adoptada no capítulo 8 e nos capítulos que dele derivam a 01-12-2026. Data: 30-11-2026.

## Resumo

- **Base b, o que o Estado gasta hoje com a canábis na polícia, tribunais, prisões e laboratório: €30-98M/ano, central ~€56M.** Os €40-80M sobrevivem como ordem de grandeza, mas as prisões pesam mais e os tribunais menos do que o assumido.
- **Base c, a parte que a captura pelos clubes pode deslocar: €2-48M/ano, central €13,6M.** A Lei n.º 55/2023 já tirou o consumo dos tribunais (26 condenações em 2025). O resto é sobretudo tráfico, e os clubes não o eliminam.
- **Recomendação:** na fórmula «captura × base» do capítulo 8, substituir o €60M por €13,6M, com sensibilidade de €2-48M. Os €40-80M ficam só para descrever o gasto actual.
- **Efeito:** as poupanças caem para €0,7-2,4M/ano e o balanço a 10 anos, com os custos regulatórios antigos (€15-20M/ano), para −€139 a −€166M (−€135 a −€151M com o IVA das entregas de então, €0,5-1,9M/ano). Com os custos regulatórios de baixo para cima (`docs/base-custos-regulatorios.md`), o capítulo 8 dá hoje, a 10 anos, −€9M a +€3M com captura gradual e −€5M a +€17M com captura plena (só em caixa, −€12M a −€8M e −€11M a −€2M), sem a dotação de prevenção. A justificação dos clubes não é fiscal, e esta base reforça essa leitura.

## Fontes abertas

Fontes abertas a 30-11-2026. As linhas marcadas «secundária» não foram abertas na fonte primária. As páginas são as da numeração impressa.

| Fonte | O que dá | Valor | Ano | Onde |
| :---- | :---- | :---- | :---- | :---- |
| SPACE I 2025, Conselho da Europa [@aebi2026space] | Custo médio por recluso e por dia, Portugal | **€61,23** | 2024 | Tabela 33 (variável 33A), p. 124. Total estimado: €280.568.718 (33D). O orçamento total (33G) e a separação entre preventivos e condenados estão «NA» |
| SPACE I 2025 | Condenados por crimes de droga | **1.919 de 9.645 (19,9%)** | A tabela diz 31-01-2025; o número coincide com o da DGRSP a 31-12-2024 | Tabela 9, p. 47 |
| SPACE I 2025 | Duração média: reclusão (todos) e condenados | 31,4 meses (31C); 57,2 meses (31K) | 2024 | Tabela 31, p. 119 |
| SPACE I 2025 | População prisional total; preventivos | 12.360; 2.715 | 31-01-2025 | Tabelas 3 e 8 |
| SPACE I 2024 [@aebi2025space] | Custo médio por recluso e por dia | €57,25 | 2023 | Tabela 33, p. 123 |
| SPACE I 2024 | Condenados por crimes de droga | 1.852 de 9.538 (19,4%) | 31-12-2023 | Tabela 9, p. 50 |
| ICAD, Relatório Anual 2023, Anexo [@icad2024anexo] | Reclusos condenados ao abrigo da Lei da Droga | 1.852 (1.432 tráfico; 406 menor gravidade ou tráfico-consumo; 14 outros) | 31-12-2023 | Quadros 221-222, p. 209 |
| ICAD 2023, Anexo | Traficantes condenados, por droga | 994 traficantes condenados: 361 só canábis (36%); mais 211 com canábis entre polidrogas (58% com alguma canábis) | 2023 | Quadros 205-206, p. 198 |
| ICAD 2023, Anexo | Presumíveis infractores, todas as forças (fonte PJ/UNCTE) | 9.001: 4.868 só canábis (54%); 6.066 com alguma canábis (67%). Traficantes: 818 de 2.387 só canábis (34%) | 2023 | Quadros 174-175, p. 169 |
| ICAD 2023, Anexo | Apreensões de canábis, todas as forças | 6.321 apreensões; 37.947 kg de haxixe; 1.549 kg de liamba | 2023 | Quadro 160, p. 149 |
| ICAD 2023, Anexo | Processos de contra-ordenação (CDT) | 10.614, dos quais 8.493 só canábis (80%) | 2023 | Quadro 132, p. 124 |
| ICAD, Relatório Anual 2024, Anexo [@icad2025anexo] | Reclusos ao abrigo da Lei da Droga | 1.919 (1.514 tráfico; 395 menor gravidade; 10 outros) | 31-12-2024 | Quadros 222-223, p. 210 |
| ICAD 2024, Anexo | Traficantes condenados, por droga | 1.141 traficantes condenados: 378 só canábis (33%); mais 253 com canábis entre polidrogas (55%) | 2024 | Quadros 212-213, p. 202 |
| ICAD 2024, Anexo | Presumíveis infractores | 6.871: 3.669 só canábis (53%); 4.581 com alguma canábis (67%). Traficantes: 695 de 1.981 só canábis (35%) | 2024 | Quadros 181-183, pp. 173-174 |
| ICAD 2024, Anexo | Processos de contra-ordenação | 7.506, dos quais 6.085 só canábis (81%) | 2024 | Quadro 135, p. 126 |
| INE, indicador 0000852 (dados da DGPJ) [@ine2026reclusos] | Condenados por crimes de estupefacientes a 31-12 | 1.852 (2023); 1.919 (2024); **1.950 (2025)**, de 9.956 | 2023-2025 | JSON conferido a 30-11-2026; 2023 e 2024 coincidem com o ICAD. O valor de 2025 tem só esta fonte |
| DGPJ, respostas de 15-10 e 20-10-2026 [@dgpj2026estupefacientes; @dgpj2026consumocultivo] | Processos-crime findos por estupefacientes; penas de prisão efectiva | Processos: 2.266 (2023), 1.921 (2024), 1.744 (2025), média de 1.977; tráfico e menor gravidade, média de 1.780. Prisão efectiva: 737/ano por tráfico e 132/ano por menor gravidade (2023-25). Consumo e cultivo: 26 condenados em 2025 | 2019-2025 | `docs/dados/` |
| PSP, resposta de 19-10-2026 [@psp2026estupefacientes] | Detidos por canábis; apreensões | 54% dos detidos em 2025 e 58% em 2023-25. 6.321 kg em 2025, dos quais ~5,8 t numa operação | 2019-2025 | `docs/dados/` |
| Eurostat, despesa das administrações públicas por função (COFOG) [@eurostat2026cofog] | Despesa total em polícia (GF0301) e em tribunais (GF0303), Portugal | Polícia: €2.431,1M (2023), €2.726,6M (2024). Tribunais: €783,2M (2023), €831,8M (2024) | 2023-2024 (2024 provisório) | API `gov_10a_exp`, conferida a 30-11-2026 |
| OE2025, proposta (Lusa, via Executive Digest) [@lusa2024oe2025mai] | Orçamento da PSP e da GNR | PSP €1.096,6M; GNR €1.047,8M | 2025 | Secundária: o relatório do OE não foi aberto. A soma bate com a COFOG, que também inclui a PJ e outras polícias |
| OE2025, Justiça (Executive Digest) [@executivedigest2024oe2025justica] | Medidas «sistema judiciário» e «investigação» | €581,2M e €282,9M | 2025 | Secundária. A «investigação» não pertence só à PJ |
| Gonçalves, Lourenço e Silva (2015) [@goncalves2015social] | Custo social das drogas em Portugal, sistema legal | Pressupostos dos autores para a polícia: 15% do orçamento da PJ, 1% do da GNR e 1% do da PSP. Em 2008 a GNR tinha 2,2% de ocorrências de droga. Orçamentos de 2008: PJ ~€104M, GNR ~€790M, PSP €611M. Sistema legal (polícia, tribunais, prisões), todas as drogas: ~€100M em 1999 e ~€64M em 2010, a preços de 1999 | 1999-2010 | Apêndice, pp. 207-208. As componentes em euros foram lidas por um verificador na Fig. 2, p. 205 (±10%) |
| Portaria n.º 175/2011 [@portaria2011pericias] | Taxas de perícias e exames (INMLCF, DGRS, PJ/LPC) | Sem linha própria para estupefacientes apreendidos. Toxicologia: rastreio imunológico 0,6 UC por amostra (abrange canabinóides); GC-MS 3,2 UC por amostra | 2011 | Secundária: texto consolidado na PGDL, lido por um verificador. A PJ remeteu para esta portaria na resposta de 25-11-2026 (pedido ao abrigo da Lei n.º 26/2016) [@pj2026teorthc] |
| RASI 2025 e relatório UNCTE 2025 (imprensa) | Haxixe apreendido, todas as forças; detidos por tráfico | 14.880 kg de haxixe (+103% face a 2024); 5.115 detidos (outra análise dá 4.619) | 2025 | Secundária (Lusa/CM, DN). Os PDF não foram abertos. Usado só como contexto |
| Haucap e Knoke (2021) [@haucap2021fiskalisch] | Método alemão, para comparação | Polícia: 4,1% das infracções × custo total da polícia, ≈ €4.986 por infracção de canábis. Tribunais e MP: ≈ €1.659 por infracção. Prisão: €131-136/dia | 2018-2020 | Cap. 4, pp. 46-52, lido por um verificador |

## Estimativa de baixo para cima

Os volumes usam a média de 2023-2025. Assim se evita o pico de 2025, causado por uma só operação de haxixe, e a quebra de 2023, causada pela Lei n.º 55/2023. Cada parâmetro está marcado como **fonte** ou **pressuposto**. Os valores estão em M€/ano, e o cálculo está reproduzido no fim da nota.

### Base b: custo actual atribuível à canábis

| Componente | Fórmula | Baixo | Central | Alto | Parâmetros |
| :---- | :---- | ---: | ---: | ---: | :---- |
| PSP + GNR | orçamento × parte da droga × parte da canábis | 7,3 | 18,2 | 31,6 | Orçamento: €2.144,4M (**fonte**, secundária, OE2025). Parte da droga: 1,0 / 1,6 / 2,2%. O 1% é o pressuposto de Gonçalves et al. e os 2,2% são a parte das ocorrências de droga na GNR em 2008 (**fonte** para os extremos; o central é **pressuposto**). Parte da canábis: 34 / 53 / 67%, respectivamente traficantes só de canábis, presumíveis infractores só de canábis e presumíveis infractores com alguma canábis, ICAD 2023-24 (**fonte**) |
| PJ | orçamento × 15% × parte da canábis | 10,2 | 15,5 | 22,1 | Orçamento: €200 / 240 / 282,9M. O alto é a medida «investigação» inteira do OE2025 (**fonte**, secundária); os outros dois são **pressuposto**. Os 15% são o pressuposto de Gonçalves et al. Canábis: 34 / 43 / 52% dos traficantes (**fonte**, ICAD) |
| Tribunais e Ministério Público | processos × parte da canábis × custo por processo | 1,2 | 4,4 | 11,2 | Processos: 1.780 / 1.977 / 1.977 (**fonte**, DGPJ, média de 2023-25). Canábis: 34,5 / 45 / 56,5% dos traficantes condenados (**fonte**, ICAD 2023-24). Custo por processo: €2.000 / €5.000 / €10.000 (**pressuposto**; a DGPJ diz que este número não existe, e Haucap e Knoke usam ≈ €1.659 por infracção na Alemanha) |
| Prisões (stock) | reclusos de droga × parte da canábis × 365 × €/dia | 10,7 | 16,8 | 30,8 | Condenados por droga a 31-12: 1.907 em média (**fonte**, DGRSP via ICAD, INE e SPACE). Preventivos por droga: mais 0 / 14 / 28% (**pressuposto**; o SPACE não divide os 2.715 preventivos por crime). Canábis: 25 / 34,5 / 56,5%. O baixo é **pressuposto**, porque a prisão concentra os casos de cocaína e de grande tráfico; o central (só canábis) e o alto (alguma canábis) são **fonte**, a partir dos traficantes condenados. Custo diário: €61,23 (**fonte**, SPACE I 2025) |
| Laboratório | apreensões de canábis × taxa por análise | 0,4 | 1,3 | 2,5 | Apreensões: 6.321 em 2023 (**fonte**, ICAD). Taxa: €61 / €200 / €388 por análise (**pressuposto**, ancorado na Portaria n.º 175/2011: 0,6 UC, ~2 UC e 3,8 UC; a UC a €102 é também **pressuposto**, não conferido no Regulamento das Custas Processuais). A taxa cobrada não é o custo, e a portaria não tem linha para droga apreendida |
| **Total b** | | **29,8** | **56,1** | **98,1** | |

**Verificação da prisão pelo fluxo.** A DGPJ regista em média 870 penas de prisão efectiva por ano em 2023-25 (737 por tráfico e 132 por menor gravidade). Com cerca de 1.907 condenados em stock, cada pena corresponde a ~2,2 anos de reclusão. É plausível para estas penas, tendo em conta a liberdade condicional. O stock e o fluxo não se contradizem. Os 57,2 meses do SPACE incluem as penas longas por homicídio e não servem de tecto para o tráfico.

**Verificação externa.** Gonçalves et al. chegam a ~€64M para o sistema legal em 2010, todas as drogas, a preços de 1999. A conta seguinte dá ~€54M, perto do central da base b:

- actualizados pelos preços com um factor de ~1,6 (**pressuposto**, não conferido no INE), são ~€100M;
- 53% desse valor é a parte da canábis, ~€54M.

Os dois métodos partilham os pressupostos da polícia (1% e 15%), por isso esta verificação não é independente nessa parte. A despesa COFOG em polícia (€2.727M em 2024) confirma que a soma PSP + GNR + PJ usada (€2.344-2.427M) está na ordem certa.

### Base c: a parte que a captura pelos clubes desloca

Cada componente leva duas fracções:

- **Parte doméstica e retalhista:** é a única que uma captura de consumidores reduz.
- **Factor de custo marginal:** no baixo, só uma parte do custo médio desaparece quando sai um caso, porque a polícia e os juízes são redistribuídos e não despedidos, e na prisão os custos fixos ficam. No alto, conta-se o custo médio inteiro.

| Componente | Parte doméstica/retalhista (baixo / central / alto) | Factor marginal | Base c (baixo / central / alto) |
| :---- | :---- | :---- | ---: |
| PSP + GNR | 30 / 50 / 70% (**pressuposto**). Em 2023, 83% dos presumíveis infractores de canábis eram traficantes-consumidores (ICAD), mas um caso de tráfico custa mais do que um de retalho | 0,5 / 0,75 / 1 (**pressuposto**) | 1,1 / 6,8 / 22,1 |
| PJ | 0 / 10 / 20% (**pressuposto**; a PJ trata sobretudo o grande tráfico e a importação de haxixe) | 0,5 / 0,75 / 1 | 0,0 / 1,2 / 4,4 |
| Tribunais e MP | 37 / 45 / 60%. Os 37% são a parte da menor gravidade e do tráfico-consumo nos processos de 2023-25 (**fonte**, DGPJ); o resto é **pressuposto** | 0,5 / 0,75 / 1 | 0,2 / 1,5 / 6,7 |
| Prisões | 21 / 30 / 40%. Os 21% são a parte da menor gravidade nos reclusos de droga a 31-12-2024, 395 em 1.919 (**fonte**, ICAD); o resto é **pressuposto** | 0,3 / 0,65 / 1 (**pressuposto**) | 0,7 / 3,3 / 12,3 |
| Laboratório | 50 / 65 / 80% (**pressuposto**) | 1 | 0,2 / 0,8 / 2,0 |
| **Total c** | | | **2,2 / 13,6 / 47,5** |

Os extremos põem todos os parâmetros do mesmo lado, pelo que são pouco prováveis. Usa-se o central (€13,6M) como base e o intervalo de €2-48M como sensibilidade.

**O que não entra em nenhuma base:**

- **Poupanças «independentes da captura»** (fim dos processos por consumo e autocultivo): já aconteceram com a Lei n.º 55/2023. Em 2025 houve 20 condenações por consumo e 6 por cultivo [@dgpj2026consumocultivo]; em 2019 tinham sido 1.447.
- **Processos de contra-ordenação nas CDT**: os custos das CDT foram fornecidos com a resposta de 10-12-2026, por CDT e por ano (2019-2025): as 18 CDT custaram €2,2M em 2019, €3,1M em 2024 e €3,2M em 2025, em custos com pessoal e custos gerais; em 2019 o mapa tem duas colunas de pessoal, «Custos com Pessoal» (€2.009.769,25 no ano) e «pessoal gerfip» (€1.441.337,56), sem dizer qual usar, e aqui usa-se a primeira (com a gerfip, o total de 2019 seria €1,6M) [@icad2026resposta2]. A parte dos processos de contra-ordenação nesses custos não vem separada; diminuiriam com a entrada de membros nos clubes. Quanto aos processos de 2024: com a canábis como substância foram instaurados 7.711, num total de 10.848 (as polidrogas, 1.758, vêm à parte) [@icad2026resposta2]; o 6.085 só de canábis (81% dos 7.506 processos de contra-ordenação) vem do Anexo do ICAD [@icad2025anexo], universo diferente do dos 10.848 instaurados.

## O que muda se a base c (central €13,6M) for adoptada

Os números derivados recalculam-se com a aritmética do capítulo:

- poupança = captura × base;
- balanço = poupança + IVA + taxas − custos regulatórios (a tabela abaixo foi feita com os custos antigos, €15 / 17 / 20M, hoje substituídos pelos de `docs/base-custos-regulatorios.md`);
- 10 anos = balanço × 8 − €25M (só na tabela abaixo, com os custos antigos; hoje, balanço × 8 − arranque − subsídio de arranque do cenário, ver `docs/base-custos-regulatorios.md`).

| Grandeza | Agora (base €60M) | Com a base c €13,6M | Com a base c alta €47,5M |
| :---- | :---- | :---- | :---- |
| Poupança/ano (5,3 / 9,6 / 17,6%) | €3,2 / 5,8 / 10,6M | €0,7 / 1,3 / 2,4M | €2,5 / 4,6 / 8,4M |
| Balanço operacional/ano (custos antigos) | −€11,8 / −11,2 / −9,4M | −€14,3 / −15,7 / −17,6M | −€12,5 / −12,4 / −11,6M |
| Balanço a 10 anos (custos antigos) | −€119 / −115 / −100M | −€139 / −151 / −166M | −€125 / −124 / −118M |
| Poupanças acumuladas em 8 anos | €26-85M | €6-19M | €20-67M |
| Hipótese alta de autocultivo (25,9%) | €15,5M; −€4,5M/ano; −€61M | €3,5M; −€16,5M/ano; −€157M | €12,3M; −€7,7M/ano; −€87M |
| Fase 2 + Fase 3 (combinado) | +€26 a +€51M/ano | +€19 a +€46M/ano | +€25 a +€48M/ano |

As linhas de balanço desta tabela usam os custos regulatórios antigos (€15 / 17 / 20M) e ficam só como registo da sensibilidade à base; não foram recalculadas com os custos de baixo para cima de `docs/base-custos-regulatorios.md`; com eles, o capítulo 8 dá os balanços da base c alta e baixa na sensibilidade à base de custos (01-12-2026). Com os custos antigos, a ordem dos cenários invertia-se (o «optimista» era o mais caro); com os novos, quase fixos, o optimista tem o melhor balanço.

A tabela não conta o IVA das entregas, que o capítulo 8 passou a incluir no balanço a 01-12-2026 (€0,5 / 1,1 / 1,9M/ano) e que a 02-12-2026 passou a €0,38 / 0,83 / 1,42M/ano (€85 por membro e por ano, depois da dívida de arranque; `docs/base-custos-clube.md`, «Preço por grama e IVA»). Com ele, a base c central e os custos regulatórios de baixo para cima (€0,7-1,9M/ano, central ~€1,2M; ver `docs/base-custos-regulatorios.md`), o balanço operacional é de 0,0 / +€1,0 / +€2,7M/ano (só em caixa: −€0,7 / −€0,3 / +€0,3M) e, a 10 anos, de −€9 / −€5 / +€3M com captura gradual e −€5 / +€3 / +€17M com captura plena (só em caixa: −€12 / −€11 / −€8M e −€11 / −€7 / −€2M; IVA de €101 até 2035 e €85 depois), já com o arranque e o subsídio de arranque e sem a dotação de prevenção. Em caixa, o resultado depende da equipa fixa de regulação, em parte pressuposto; com as poupanças, depende sobretudo da base c. O ponto de equilíbrio em captura saiu da tabela e do capítulo: dependia por inteiro dos custos antigos.

### Locais a alterar

Números de linha em `origin/main` a 30-11-2026.

**Capítulo 8** (`chapters/08-pilar-recreativa.md`):

- Linhas 618-632: o título «pressupostos dos autores», a lista das componentes e duas frases:
  - PSP/GNR €25-45M; judicial €10-20M, que passa a ~€1-11M; prisional €5-15M, que passa a ~€11-31M;
  - «a DGRSP ainda não respondeu» e «o intervalo fica como pressuposto».
- Linha 634: acrescentar os dados do ICAD por substância.
- Linhas 643 e 645: «poupanças €3,2-10,6M» e «parte das poupanças pode ocorrer com a alteração legal». Esta última deixou de valer depois da Lei n.º 55/2023.
- Linha 713: a legenda do diagrama.
- Linhas 717-725: a tabela «Situação Actual».
- Linhas 729, 748, 752-753 e 758-764: poupanças e balanços por fase (+€9,4 a +€11,8M; +€29 a +€52M).
- Linhas 770-791: poupanças acumuladas, balanços a 10 anos e ponto de equilíbrio (25-33% e 19-50%).
- Linha 793: a «Leitura» (€9,4-11,8M).
- Linhas 825-826 e 832-833: o cenário pessimista (€40-80M; «~€3M/ano»; ~€12M/ano) e o optimista (~€10,6M; ~€9,4M; 25-33%).
- Linha 836: a conclusão fiscal.
- Linhas 841-846: os pressupostos comuns (base de €60M).
- Linhas 860-862 e 875-917: a tabela de variáveis e os três cenários.
- Linhas 918-922: a sensibilidade (€80M → €14,1M; €40M → €2,1M), a hipótese alta de autocultivo (€15,5M; −€4,5M; −€61M; +€0,7M) e o equilíbrio.
- Linhas 924-938: a síntese e a leitura. Na 936: €119M, €128M e €145M. Na 938: «base acima de €60M» e «fim dos processos por cultivo e posse».
- Linhas 952-955, 975-979 e 989: a tabela da Fase 2, o balanço combinado e a estratégia fiscal (€9,4-11,8M).

**Outros capítulos:**

- Capítulo 1, linha 128: €9,4-11,8M/ano.
- Capítulo 4, linhas 145-149 (base, poupanças, balanços e equilíbrio) e linha 154.
- Capítulo 5, linha 146: −€9,4 a −€11,8M; −€100M a −€119M.
- Capítulo 6, linha 109: mudada a 01-12-2026 (as poupanças, com o IVA das entregas, chegam no centro para os custos regulatórios).
- Capítulo 12, linha 26: €3,2-10,6M/ano.
- Capítulo 13, linha 415: os 3-12% / 4-8% de um ano de gasto mantêm-se se a comparação for com a base b (€30-98M, central €56M: 2-15% / 4-8%). O texto deve dizer que é custo actual e não poupança.
- Capítulo 16, linhas 567 e 569.

**Outros ficheiros:**

- `docs/registo-afirmacoes.md`, linha 20: o estado e o texto. A frase «a DGRSP ainda não respondeu» perde peso, porque os dados publicados chegam. Também as linhas 23, 25 e 26.
- `assets/diagrams/balanco-fiscal.mmd`, linha 4: €3,2-15,5M; −€4,5 a −€11,8M. O PNG tem de ser regenerado.

A conclusão do capítulo não muda de sentido: o modelo de clubes é uma política de saúde pública. Com os custos regulatórios de baixo para cima (`docs/base-custos-regulatorios.md`), fica perto do equilíbrio orçamental: balanço operacional de 0,0 a +€2,7M/ano na base c central (só em caixa, de −€0,7 a +€0,3M/ano), sem a dotação de prevenção, e depende, em caixa, da equipa fixa de regulação, em parte pressuposto, e do IVA, e, com as poupanças, da base c.

## Lacunas

- **Orçamentos:** os da PSP, da GNR, da PJ e dos tribunais vêm de notícias sobre a proposta do OE2025. Falta abrir o Relatório do OE ou a Conta Geral do Estado. O da PJ é uma aproximação: no cenário alto usa-se a medida «investigação» inteira. A COFOG dá o total das polícias, mas não o divide por força.
- **Parte da droga no orçamento das polícias:** não há medida. A PSP e a GNR dizem que não a contabilizam [@psp2026estupefacientes; @gnr2026resposta]. É o parâmetro que mais pesa, e o intervalo de 1-2,2% assenta num estudo de 2015 com dados de 2008.
- **Custo por processo judicial:** a DGPJ diz que não existe [@dgpj2026consumocultivo]. A COFOG dá a despesa dos tribunais (€832M em 2024). O CEPEJ daria os processos penais resolvidos, mas devolveu 403. Sem esse denominador não há custo médio.
- **Reclusos por substância:** não existem; a DGRSP e o ICAD só dividem por tipo de crime. A parte da canábis nas prisões herda a das condenações por tráfico. Os preventivos por crime de droga também não constam do SPACE nem do ICAD.
- **Laboratório:** a Portaria n.º 175/2011 foi lida só no texto consolidado da PGDL, por um verificador, e não tem linha para droga apreendida. A resposta da PJ de 25-11-2026 ainda não está arquivada em `docs/`. Pesa menos de €3M em qualquer cenário.
- **RASI 2025 e relatório TCD 2025 da PJ/UNCTE:** os PDF não foram abertos (o RASI tem mais de 10 MB), e há números só da imprensa. Os dados por substância usados aqui são os do ICAD (2023 e 2024), cuja fonte policial é a PJ/UNCTE.
- **Despesa pública com drogas para Portugal (EUDA/EMCDDA):** as páginas devolveram 403. Um resumo de pesquisa indica ~0,03% do PIB, com 48% em redução da oferta e 52% em redução da procura (2013-16). Não está confirmado e não foi usado.
- **Gonçalves et al. (2015):** as componentes em euros lêem-se num gráfico, não numa tabela. O relatório completo da FFMS («Avaliação legislativa: a lei da droga e das propinas») não foi aberto.
- **CDT:** a resposta de 10-12-2026 forneceu os custos por CDT de 2019-2025, de €2,2M (2019) a €3,2M (2025) por ano nas 18 CDT, com a ressalva das duas colunas de pessoal de 2019 [@icad2026resposta2]; a parte dos processos de contra-ordenação nesses custos continua sem vir separada. Até 31-12-2023 as despesas das CDT estavam nos orçamentos do SICAD e das ARS [@icad2026resposta].

## Cálculo

Aritmética reproduzível (Python), com os parâmetros das tabelas acima:

```python
cs = [0.34, 0.53, 0.67]; cs_pj = [0.34, 0.43, 0.52]
cs_court = [0.345, 0.45, 0.565]; cs_prison = [0.25, 0.345, 0.565]
pol = [2144.4 * d * c for d, c in zip([0.010, 0.016, 0.022], cs)]
pj = [b * 0.15 * c for b, c in zip([200, 240, 282.9], cs_pj)]
ct = [p * c * k / 1e6 for p, c, k in zip([1780, 1977, 1977], cs_court, [2000, 5000, 10000])]
sent = (1852 + 1919 + 1950) / 3
pr = [sent * f * c * 365 * 61.23 / 1e6 for f, c in zip([1, 1.14, 1.28], cs_prison)]
lab = [6321 * t / 1e6 for t in (61, 200, 388)]
b = [sum(x) for x in zip(pol, pj, ct, pr, lab)]  # 29,8 / 56,1 / 98,1
# base c = soma de componente × parte doméstica × factor marginal (tabela acima)
```
