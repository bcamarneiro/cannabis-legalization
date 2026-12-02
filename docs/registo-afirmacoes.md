# Registo de afirmações

Este registo reúne as **afirmações em que o argumento assenta** — não todas as citações do documento, mas as que sustentam as conclusões. Para cada uma indica-se o estado da prova, para que qualquer leitor veja de imediato o que é facto com fonte, o que é cálculo e o que é pressuposto por confirmar.

É deliberado publicar aqui as fraquezas. Um pressuposto assinalado é honesto; um pressuposto escondido é um risco. As afirmações marcadas **pressuposto** ou **pendente** são as prioridades de validação (ver [docs/TASKS.md](TASKS.md) e os pedidos de dados ao abrigo da Lei 26/2016).

## Legenda do estado

- **confirmado** — fonte primária aberta e verificada.
- **secundária** — só confirmado por fonte secundária (a primária está inacessível).
- **derivado** — resulta de um cálculo a partir de pressupostos; a aritmética está verificada, as entradas não.
- **pressuposto** — assunção dos autores, sem fonte; declarada como tal no texto.
- **pendente** — à espera de dados oficiais (pedido Lei 26/2016).
- **especulativo** — cenário condicional (Fase 3), apresentado como hipótese.

## Economia (capítulo 8 — a base do argumento financeiro)

| Afirmação | Valor | Estado | Fonte / nota |
| :---- | :---- | :---- | :---- |
| Base de custos de repressão: gasto actual (base b) | €30-98M/ano (central ~€56M) | derivado + pressuposto | Estimativa de baixo para cima de 01-12-2026 (issue #64; método em `docs/base-custos-repressao.md`): volumes oficiais × custos unitários. Fontes: SPACE I [@aebi2026space; @aebi2025space], ICAD [@icad2024anexo; @icad2025anexo], INE [@ine2026reclusos], DGPJ [@dgpj2026estupefacientes; @dgpj2026consumocultivo], orçamentos da proposta do OE2025 (secundária) [@lusa2024oe2025mai; @executivedigest2024oe2025justica], COFOG [@eurostat2026cofog], Gonçalves et al. [@goncalves2015social], Portaria n.º 175/2011 [@portaria2011pericias]. Continuam pressupostos a parte da droga no orçamento das polícias (a PSP e a GNR não a contabilizam [@psp2026estupefacientes; @gnr2026resposta]) e o custo por processo (a DGPJ não o detém); o ICAD não tem estudos de custos [@icad2026resposta]. A DGRSP ainda não respondeu; os dados publicados sobre reclusos chegam, excepto a repartição por substância. Descreve o gasto actual e não entra na fórmula da poupança. Substitui o pressuposto de €40-80M (central €60M). |
| Base de custos que a captura pode tirar (base c) | €2-48M/ano (central €13,6M) | derivado + pressuposto | Base b × parte doméstica e retalhista × factor de custo marginal. As duas fracções são pressupostos, excepto 37% (menor gravidade nos processos, DGPJ) e 21% (menor gravidade nos reclusos de droga, ICAD). Usada na fórmula «captura × base» desde 01-12-2026 (antes, €60M). As poupanças independentes da captura já aconteceram com a Lei n.º 55/2023: 26 condenações por consumo e cultivo em 2025, contra 1.447 em 2019 [@dgpj2026consumocultivo] |
| Consumidores no último ano | ~180.000 (2%, 15-74) | confirmado | [@carapinha2024icad] (ICAD/INPG 2022) |
| Captura de mercado por cenário | 5,3 / 9,6 / 17,6% | pressuposto | Cenários dos autores (taxa operacional × clubes × membros + autocultivo) |
| Poupança de repressão | €0,7 / 1,3 / 2,4M/ano | derivado | captura × €13,6M (base c); actualizado a 01-12-2026 (antes, captura × €60M) |
| IVA das entregas (Fase 2) | €0,38 / 0,83 / 1,42M/ano em regime permanente (€85 por membro); €0,45 / 0,99 / 1,68M enquanto os clubes pagam a dívida de arranque (€101) | derivado | membros dos clubes (4.500 / 9.800 / 16.650) × IVA por membro e por ano, a 23% sobre a parte paga por grama, no preço que cobre o custo a 20 g/mês (`docs/base-custos-clube.md`, «Preço por grama e IVA»; antes, €116 por membro, €0,5 / 1,1 / 1,9M/ano); quotas isentas (leitura dos autores, salvo parecer da AT; art. 9.º n.º 19 do CIVA; se tributadas, IVA ≈ €0,75 / 1,6 / 2,8M/ano em regime permanente e €0,83 / 1,8 / 3,1M enquanto há dívida); actualizado a 02-12-2026 |
| Custos regulatórios | €0,7-1,9M/ano (central ~€1,2M); arranque €2,0-6,4M (central ~€3,7M) | derivado + pressuposto | Estimativa de baixo para cima de 01-12-2026 (`docs/base-custos-regulatorios.md`): equipa fixa de 8-12 pessoas, base de dados nacional, avaliação, amostras de controlo e apoio jurídico. A equipa, a base de dados e a avaliação são pressupostos sem valor publicado; as âncoras (Baden-Württemberg, Baviera, Malta, Infarmed) estão na nota. Substitui €15 / 17 / 20M/ano, sem fonte |
| Balanço operacional (perto do equilíbrio orçamental) | 0,0 / +€1,0 / +€2,7M/ano (só em caixa: −€0,7 / −€0,3 / +€0,3M) | derivado | poupança + IVA + taxas − custos; pior caso −€1,9M/ano; sem a dotação de prevenção; `docs/base-custos-regulatorios.md`; IVA a €85 por membro (regime permanente); actualizado a 02-12-2026 |
| Balanço a 10 anos | captura gradual: −€9M / −€5M / +€3M (só em caixa: −€12M / −€11M / −€8M); captura plena: −€5M / +€3M / +€17M (só em caixa: −€11M / −€7M / −€2M) | derivado | plena: soma dos balanços operacionais dos 8 anos − arranque central − subsídio de arranque (já incluídos); gradual: poupança e IVA a subir em linha recta de 1/8 em 2031 ao valor do cenário em 2038 (pressuposto prudente, mais lento do que as tabelas dos anos 3-10 e, no pessimista, do que o gap de mercado; no optimista coincide com ele, e aí o resultado provável é a gradual), taxas e custos inteiros; pior caso até ~−€25M; sem a dotação de prevenção; `docs/base-custos-regulatorios.md`; IVA da linha mista, €101 por membro até 2035 e €85 depois; actualizado a 02-12-2026 |
| Dotação de prevenção e tratamento | ~€5M/ano (€2-11M; com prevenção anual a todos os alunos do 7.º ao 12.º, ~€16,5M) | derivado + pressuposto | De baixo para cima: ~€2,4M causados pela regulação (tratamento da procura nova, ICAD 2024, Quadros 78-79 [P]) e ~€2,2M de um programa escolar uma vez por aluno do 3.º ciclo, informação pública, investigação e formação; os preços são pressupostos. Substitui €10-15M/€20-40M (Janeiro de 2026, 50-70% de poupanças que já não existem); `docs/base-dotacao-prevencao.md`; a Fase 2 é um gasto líquido do Orçamento de ~€2 a ~€5M/ano conforme o cenário e a leitura (no realista, ~€4M com as poupanças e ~€5M só em caixa); actualizado a 02-12-2026 |
| Arranque regulatório (2028-2030) | €2,0-6,4M (central ~€3,7M) | derivado + pressuposto | Dois anos de custos de regime permanente, construção da base de dados nacional e preparação (`docs/base-custos-regulatorios.md`) |
| Subsídio de arranque aos clubes | €1,35 / 2,1 / 2,8M nos três cenários | derivado | €75 mil (€50-100 mil, Anexo A) × clubes licenciados (18 / 28 / 37); já incluído nos balanços a 10 anos |
| Caixa de arranque de um clube (400 membros) | pico €251 / 282 / 358 mil (€271 / 304 / 382 mil se a amortização ficar guardada para substituir o equipamento); crédito necessário €43 / 98 / 198 mil (€63 / 121 / 222 mil), pago nos meses 38 / 48 / 61 (56 / 73 / 88) | derivado + pressuposto | Modelo de caixa de 02-12-2026 (`docs/base-financiamento-clubes.md` e `.py`): arranque, seis meses até à primeira distribuição, rampa de membros de 12-18 meses, crédito dos fundadores; subsídio central €75 mil. Os custos do Anexo A (`docs/base-custos-clube.md`, com a quota que cobre o custo), a rampa e o acesso ao crédito são pressupostos. O crédito de €40 mil do mix do anexo não chega em nenhum cenário (no favorável faltam €3 mil). Substitui €168-252 mil, «gap residual: €0 a €52.000» e, a 02-12-2026, pico de €224-303 mil e crédito de €17-143 mil; o crédito depende da excepção da dívida de arranque à regra do excedente (Anexo A) |
| Custo anual de um clube de 400 membros | €262.500 / 320.200 / 436.300 (favorável / central / desfavorável), com a reserva de 10% só até ao tecto; por membro €55-91/mês (central €67) | derivado + pressuposto | `docs/base-custos-clube.md` (linhas com fonte e linhas que continuam pressuposto; análises por risco, decisão dos autores de 02-12-2026; os 2 Oficiais de Prevenção ficam); `docs/base-financiamento-clubes.py`. Substitui €280.600-407.200, estimativa dos autores sem fonte; actualizado a 02-12-2026 |
| Preço do mercado ilegal | €5,33/g (2023) | confirmado | [@icad2024anexo] (Quadro 170; liamba, média) |
| Volume do mercado ilegal | 36-58 t/ano | secundária | [@ribeiro2024economic] (working paper, não revisto por pares) |
| Receita fiscal da Fase 3 | €37-60M/ano | especulativo | volume × €5,33 × captura 78% × taxa 25% |
| Custo por grama nos clubes | quota de €30 mais €1,84 por grama a 20 g/mês (€2,41 a 14 g; €2,73 a 12 g), sem IVA, no central e enquanto há dívida; com a quota e o IVA, €3,76 / 5,11 / 5,86 por grama (20 / 14 / 12 g); depois da dívida, €1,53 por grama a 20 g | derivado | `docs/base-custos-clube.md`, «Preço por grama e IVA»; a quota é a que cobre o custo (o €72, €30 + €2,10/g × 20 g, deixou de ser o preço da proposta). Ao consumo observado (11-14 g) fica a €5,11-6,33/g, ao nível do mercado ilegal (mediana €4,73, média €5,33) ou acima; substitui €2,40-4,80 |

## Pilar medicinal e cânhamo (Fase 1)

| Afirmação | Valor | Estado | Fonte / nota |
| :---- | :---- | :---- | :---- |
| Exportação de cannabis medicinal | 79.883 kg (2025); 31.188 kg (2024); 66.305 kg (1.º sem. 2026) | confirmado | [@infarmed2026atividade]; o ECO noticiou 32.558 kg para 2024 |
| Embalagens prescritas internamente | 7.023 (2025); 4.143 (2024); 1.157 (2023); 5.413 (1.º sem. 2026) | confirmado | [@infarmed2026atividade]; sem número de doentes |
| Comparticipação pelo SNS | 159 embalagens dispensadas com comparticipação em 2025: 146 extracto THC+CBD, 6 CBD, 7 flor (farmácias comunitárias do continente, sem hospitais) | confirmado | [@infarmed2026dispensasns]. Por esclarecer junto do Infarmed: que produtos são as linhas de CBD e de flor, que só aparecem em 2025, e em que regime. Os 37% do Sativex são de 2019 [@publico2019sativex]; o OPCM (Março de 2025) dizia que nenhuma preparação com ACM era comparticipada [@opcm2025comparticipacao]. Universo diferente das 7.023 embalagens prescritas: não dividir. |
| ACM de preparações e substâncias | 16 (2025); 1 (2023) | confirmado | [@infarmed2026atividade] |
| Hepatotoxicidade do CBD (Epidyolex) | ALT > 3×LSN em 12% (CBD, 10-25 mg/kg/dia, epilepsia grave) vs < 1% (placebo); 19-23% com valproato, cerca de 3% sem valproato nem clobazam; vigilância no 1.º, 3.º e 6.º mês e periodicamente depois; contra-indicado com transaminases > 3×LSN e bilirrubina > 2×LSN | confirmado | [@ema2024epidyolexrcm] (RCM, secções 4.3, 4.4 e 4.8; ensaios controlados em SLG, Dravet e CET, doentes pediátricos e adultos com epilepsia; não se extrapola a produtos de CBD sem receita) |
| Nota de fonte (Infarmed) | 2023: 11.973 kg (Quadro 3) vs 11.737 kg (total do Quadro 4) | nota | diferença de 236 kg no próprio relatório; usa-se o Quadro 3. Uma edição anterior referia 757 embalagens até ao 3.º trimestre de 2024; as posteriores dão 4.143 para o ano |
| "2.º maior exportador mundial" | — | secundária | Imprensa sectorial, sem ranking oficial [@eco2024; @cannareporter2024] |
| Rendimento de fibra de cânhamo | ~1,2 t/ha (usado); ~1,7 t/ha realizado em França | pressuposto (conservador) | Verificado em 2026-11-30: a FranceAgriMer [@franceagrimer2026chanvre] dá «rendement en paille [...] de 6 à 8 tonnes/ha avec une teneur en fibres avoisinant 25 %» (6–8 × 25 % = 1,5–2,0 t/ha de fibras na palha) e, em França, 140 000 t de palha desfibrada em 22 600 ha (2024), com 28 % de fibra na primeira transformação: ~1,7 t/ha de fibra já transformada. O 1,2 t/ha dos autores fica cerca de 30 % abaixo, por prudência; não é um valor publicado |
| THC ≤ 0,3 % no cânhamo elegível para a PAC | art. 4.º, n.º 4, 2.º parágrafo, Reg. (UE) 2021/2115 | confirmado | Verificado em 2026-11-30 no texto PT do EUR-Lex (CELEX 32021R2115): «As superfícies utilizadas para a produção de cânhamo só são hectares elegíveis se o teor de tetra-hidrocanabinol das variedades utilizadas não for superior a 0,3 %.» O n.º 4 do art. 4.º define «hectare elegível»; o n.º 8 habilita a Comissão a regular sementes certificadas e verificação do THC [@eurlex2021reg2115] |

## Enquadramento legal

| Afirmação | Estado | Fonte / nota |
| :---- | :---- | :---- |
| Lei 30/2000: proposta 1-6-2000, VFG 6-7-2000, veto, Decreto 39/VIII | confirmado | [@parlamento2000ppl31] |
| Lei 55/2023: detenção para consumo é contra-ordenação; cultivo é crime | confirmado | [@tc2025acordao347] |
| Processos CDT só com cannabis: 83% (2018), 75% (2021) | confirmado | [@icad2024anexo] (Quadro 132) |
| Condenados na categoria «consumo» (todas as substâncias; inclui cultivo, aquisição e detenção para consumo): 747 (2021), 525 (2023), 28 (2024), 26 (2025) | confirmado | [@dgpj2026estupefacientes], resposta da DGPJ de 15-10-2026. Cada condenado conta só pelo crime mais grave (nota c da folha 2): quem foi condenado também por um crime mais grave conta nesse e não aqui, pelo que o total de condenados por consumo é, no mínimo, este. Não distingue a substância nem separa o cultivo da detenção. O ICAD conta 475 condenados classificados como «consumidores» em 2021 (Quadro 196), a partir das decisões que deram entrada no ICAD; o total do ICAD (1.668) é inferior ao da DGPJ (3.120) [@icad2024anexo] |
| KCanG: residência ≥6 meses (§16); amostragem obrigatória (§18(2)) | confirmado | gesetze-im-internet.de |
| Condução: 3,5 ng/ml soro (Alemanha, §24a StVG) | confirmado | [@stvg2024para24a]; o limiar proposto para PT é dos autores |

## Experiência internacional e saúde

| Afirmação | Estado | Fonte / nota |
| :---- | :---- | :---- |
| Alemanha: 337 licenças / 759 pedidos (Out 2025) | confirmado | [@bcav2025] (captura de arquivo) |
| Uruguai: 557 clubes; 46% dos consumidores registados | confirmado | [@ircca2025resumen] |
| Colorado: consumo juvenil 19,7% (2013) → 12,8% (2023) | secundária | CDPHE bloqueado; confirmado por imprensa |
| Avaliação alemã: ainda não deslocou o mercado negro | confirmado | [@ekocan2025]; resultado preliminar, final em 2028 |
| Dependência: ~9% de quem experimenta; 22% CUD / 13% | confirmado | Lopez-Quintero 2011; Leung 2020 |
| Consumo juvenil após regulação: evidência mista | confirmado | assente em todo o documento |

## Como manter este registo

- Quando uma afirmação muda de estado (por exemplo, um pedido de dados responde à base de repressão), actualiza-se a linha e cita-se a fonte nova no capítulo, por *pull request*.
- As respostas dos partidos (anexo E) e dos pedidos Lei 26/2016 são registadas com a data, como aqui.
- Serve também de resposta rápida: perante uma afirmação pública sobre o tema, confronta-se com a linha correspondente.
