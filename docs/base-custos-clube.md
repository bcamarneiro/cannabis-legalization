# Custos anuais de um clube de 400 membros: fontes para as linhas do Anexo A

Nota de trabalho para a bead hal-y3v5. A tabela de custos do Anexo A (€280.600-407.200/ano a 400 membros) era estimativa dos autores sem fonte (revisão de 01-12-2026; `docs/TASKS.md`, ECON 3 e ECON 5). Esta nota dá fonte a cada linha que a tem, diz quais continuam a ser pressuposto e refaz o total. Data: 02-12-2026. Revista uma vez por um revisor adversarial na mesma data; esta versão incorpora a revisão e uma decisão dos autores sobre as análises (abaixo).

As contas estão em `docs/base-financiamento-clubes.py`, que passou a ter as linhas de custo uma a uma.
- `python3 docs/base-financiamento-clubes.py` dá os custos, o ponto de equilíbrio e a caixa.
- `python3 docs/base-financiamento-clubes.py antes` reproduz a tabela anterior. A caixa difere em até €1 mil, por arredondamentos da versão anterior.

## Resumo

- **O custo anual passa a €254.900 / 317.500 / 422.500** (favorável / central / desfavorável), contra €280.600 / 343.900 / 407.200.
  - O intervalo alarga-se para os dois lados e o centro desce 8%.
  - Por membro: €637-1.056/ano, ou €53-88/mês (central €66).
- **As análises passam a regime por risco** (decisão dos autores, 02-12-2026): potência e microbiologia em cada lote, e o painel de contaminantes (pesticidas, metais, micotoxinas) 2 a 6 vezes por ano.
  - Com o painel completo em cada lote, como estava no capítulo 8, e lotes de ~0,7-1 kg, as análises custariam €39-200 mil/ano. O total iria a €286 / 404 / 595 mil (€84/mês no central).
  - É o regime de Berlim (verificação «orientada pelo risco») e de Malta (microbiologia por lote, potência periódica).
- **O pessoal não muda.** Os 2 Oficiais de Prevenção a tempo inteiro são escolha do capítulo 8 e ficam.
  - O salário do Oficial (€28-35 mil) fica entre a 3.ª posição da carreira de técnico superior da Administração Pública (a de entrada dos doutorados) e uma posição estimada acima dela.
  - As fontes abertas não confirmam a crítica ECON 3 (salário subdimensionado). A carreira de técnico superior de saúde, que a crítica invoca, não foi vista.
- **O que muda:**
  - **Infra-estrutura.** €30-50 mil/ano passa a €12-18 mil, a amortização a cinco anos do equipamento de arranque.
  - **Energia.** Passa a vir de kWh por kg medidos e do preço da electricidade.
  - **Análises.** Ver acima.
  - **Renda.** Passa a vir das rendas de armazém publicadas.
- **A caixa aperta.** A linha de infra-estrutura antiga era, no modelo de caixa, €30-50 mil por ano cobrados aos membros e não gastos. Com ela reduzida a €12-18 mil, e se cada cenário cobrar só o seu custo, o crédito de arranque sobe para €43 / 97 / 193 mil (era €17 / 71 / 143 mil). Sem subsídio, para €118 / 172 / 268 mil (era €92 / 146 / 218 mil).
- **Com o €72 de referência, o clube central fica como estava.** O €72 é €30 de quota e €2,10/g. Ao consumo de cada cenário dá €61,5 / 72 / 93 por mês.
  - Com esses valores, o favorável dispensa crédito, o central precisa de €72 mil e paga-o no mês 31 (com os custos antigos, €69 mil e mês 30), e o desfavorável precisa de €173 mil e paga-o no mês 44.
  - No central, o €72 fica ~9% acima do custo. Propõe-se mantê-lo (ver «O que isto faz ao €72»).
- **O consumo observado anda pelos 11-14 g/mês por membro inscrito**, abaixo dos 15 g do cenário favorável. Em Dortmund são 21,9 g entre os que levantam e ~14 g por membro.
  - Se o clube produzir só 15 g/mês por membro (72 kg), o custo por grama é €3,54 / 4,24 / 5,11 sem IVA.
  - Com o IVA sobre a parte paga por grama, o central fica em ~€4,75/g, ao nível da mediana do mercado ilegal (€4,73; média €5,33).
  - A vantagem de preço do clube depende do consumo e é pequena.

## Tabela refeita (400 membros, € por ano)

| Linha | Antes | Agora (fav. / central / desf.) | Estatuto |
| :---- | :---- | :---- | :---- |
| Infra-estrutura | 30.000-50.000 | 12.000 / 15.000 / 18.000 | pressuposto: equipamento de arranque €60-90 mil (anexo) a 5 anos (juízo de Caulkins) |
| Energia | 15.000-25.000 | 17.951 / 23.935 / 60.192 | fonte (kWh/kg, preço) + pressuposto (produção) |
| Insumos | 8.000-12.000 | 8.000 / 10.000 / 12.000 | fonte para indoor |
| Sementes | 3.000-5.000 | 3.000 / 4.000 / 5.000 | pressuposto |
| Manutenção | 4.000-6.000 | 4.000 / 5.000 / 6.000 | pressuposto |
| **Cultivo** | 60.000-98.000 | **44.951 / 57.935 / 101.192** | |
| Salários (4,5 FTE) | 120.500-149.500 | 120.500 / 135.000 / 149.500 | fonte para o Oficial; pressuposto para os outros |
| Encargos | 23,75% | 23,6% / 24,5% / 25,75% | fonte (TSU) + um exemplo (seguro de acidentes) |
| **Pessoal** | 149.100-185.000 | **148.938 / 168.075 / 187.996** | |
| Análises | 18.000-43.200 | 11.370 / 23.773 / 43.530 | fonte (preços) + pressuposto (lotes, painéis por ano) |
| Auditoria | 3.000-5.000 | 3.000 / 4.000 / 5.000 | pressuposto |
| Software e rastreabilidade | 2.000-4.000 | 2.400 / 4.800 / 6.000 | fonte para o software de gestão; o seed-to-sale não tem preço; 6.000 é pressuposto |
| Seguros | 4.000-6.000 | 4.000 / 5.000 / 6.000 | pressuposto (só RC e D&O têm preço: ~€430) |
| **Conformidade** | 27.000-58.200 | **20.770 / 37.573 / 60.530** | |
| Renda | 12.000-18.000 | 10.080 / 16.050 / 23.400 | fonte (€/m²) + pressuposto (área) |
| Licenças, contabilidade, IT | 7.000-11.000 | 7.000 / 9.000 / 11.000 | contabilidade com fonte fraca; resto pressuposto |
| **Fixos** | 19.000-29.000 | **17.080 / 25.050 / 34.400** | |
| Reserva (10%) | 25.500-37.000 | 23.174 / 28.863 / 38.412 | regra do anexo |
| **Total** | **280.600-407.200** | **254.913 / 317.496 / 422.530** | |

O que cada coluna junta:
- **Favorável:** 15 g/mês por membro (72 kg/ano), indoor medido, electricidade sem IVA, lotes de 1 kg, dois painéis de contaminantes por ano.
- **Central:** 20 g/mês (96 kg), o mesmo indoor e o mesmo preço, lotes de 0,72 kg (Dortmund), quatro painéis.
- **Desfavorável:** 30 g/mês (144 kg), 2.000 kWh/kg, electricidade com todos os impostos, lotes de 0,72 kg, seis painéis.

Não são limites. Nenhuma coluna usa o valor mais alto das fontes em todas as linhas: a energia não vai aos 3.000 kWh/kg, a renda não vai à de Lisboa e do Porto, e o rendimento é o de Caulkins. O que isso acrescentaria está em cada secção.

## Fontes

Legenda:
- **[P]** fonte primária aberta a 02-12-2026;
- **[P-resumo]** aberta, mas lida através de um resumo automático;
- **[sec]** fonte secundária aberta;
- **[imprensa]** só imprensa;
- **[não aberto]** só vista em resultado de pesquisa;
- **pressuposto** é escolha dos autores.

As notas de pesquisa completas, com o que não se encontrou, estão no repositório de trabalho do HAL: `custos-pessoal.md`, `custos-cultivo.md`, `custos-conformidade.md` e `custos-comparacao.md`.

### Pessoal

| Fonte | O que dá | Valor | Estatuto |
| :---- | :---- | :---- | :---- |
| Capítulo 8, «Rácio e carga de trabalho» | Quantos Oficiais de Prevenção | 2 por clube; acima de 300 membros, ambos a tempo inteiro | política da proposta |
| KCanG §23(4) | O que a lei alemã exige | Um responsável de prevenção, membro do clube, com certificado; sem horas, rácio nem remuneração fixados | [P] |
| Carreira de técnico superior da Administração Pública, 2026 (DL 13/2024 e actualização de 2026, via simula.pt) | Salário do Oficial de Prevenção | 1.ª posição €20.988/ano; 3.ª (entrada de doutorados) €28.401; 11.ª €53.583 (14 meses) | [sec]: o diploma e a tabela da DGAEP não foram abertos |
| CCT CNIS/FEPCES (BTE n.º 14, 08-07-2024, pp. 20-21) | Salários do sector social | Nível 1, o mais alto da tabela: €18.718/ano; o nível de um licenciado não se encontrou | [P] |
| Contrato colectivo agrícola CAP/SETAAB 2025 | Piso de um técnico de produção | €14.378/ano | [sec] |
| Paylab, Worldsalaries, Payscale | Cultivador e gestor | Cultivador €18-39 mil; gestor administrativo, média €20,6-25,7 mil | [não aberto] |
| gov.pt, contribuições da entidade empregadora (actualizado 19-10-2026) | TSU | 23,75% em geral; 22,3% para entidades sem fins lucrativos | [P]; que um clube conte como tal é pressuposto |
| IGFSS, guia do FGCT v4.04 (13-08-2026), p. 4 | FGCT | Contribuições suspensas em 2026 | [P] |
| HR Portugal (um caso, 5 trabalhadores) | Seguro de acidentes de trabalho | 1,3-2,0% da massa salarial | [não aberto], exemplo isolado |
| Highlife CSC Soest (plano, Jan. 2025) | Pessoal de um clube alemão de 500 membros | 1 gestor pago, ~€3.000/mês | [imprensa] |

Leitura:
- **Salário do Oficial (€28-35 mil).** Começa na 3.ª posição da carreira pública, que é a de entrada dos doutorados. Um licenciado entra na 1.ª (€21 mil). O capítulo 8 pede licenciatura e formação em adições e só prefere experiência. O intervalo fica como escolha dos autores.
- **Outros salários.** Os do cultivador, do gestor e do assistente ficam como estavam, por prudência. As fontes põem o gestor e o assistente acima da média, e nenhuma fixa o salário do cultivador. Com os mesmos 4,5 FTE e os salários das fontes, a linha seria ~€106-153 mil.
- **Encargos.** São TSU mais seguro de acidentes: 22,3% + 1,3% no favorável, 23,75% + 2,0% no desfavorável. Os 24,5% do central são o ponto médio, sem fonte própria.
- **Os clubes alemães funcionam quase só com voluntários.** A lei só deixa pagar a membros, com contrato de pequena dimensão, o trabalho ligado ao cultivo e à entrega (§17 KCanG). Os 4,5 FTE pagos são escolha da proposta portuguesa, e são o que mais separa este modelo dos clubes alemães.
- **Carga do Oficial de Prevenção.** A pesquisa estimou, com pressupostos, que as tarefas do capítulo 8 pedem ~0,2-0,6 FTE para a função inteira num clube de 400 membros. É entre um terço e um décimo dos dois postos a tempo inteiro. Fica como pergunta aos autores, não como correcção (ver «O que fica para os autores»).

### Cultivo

| Fonte | O que dá | Valor | Estatuto |
| :---- | :---- | :---- | :---- |
| Boulder County / ERS, *Cannabis Cultivator Energy Efficiency Assessments*, relatório de 04-05-2020, Tab. 1-4 | Energia medida por kg (9 instalações, Colorado, lâmpadas HPS), com electricidade e gás de aquecimento | Indoor: média 1.458 kWh/kg (1.013-2.902); estufa com luz suplementar: 1.274 kWh/kg | [P-resumo] |
| Caulkins, RAND WR-764 (2010), p. 3 | Rendimento e iluminação indoor | 513 g/m²/colheita, 4 colheitas/ano (~2 kg/m²/ano, de 77 operações ilegais nos Países Baixos); só a luz, 1.209 kWh/kg; equipamento amortizado a 20%/ano, «grounded in judgment not data» | [P] |
| BOTEC, relatório 5c para o regulador de Washington (22-10-2013), Tab. V.1-V.3 | Investimento e insumos | Indoor US$68/sq ft de instalação (US$102.505 para 1.500 sq ft); estufa sem luz suplementar US$20,75/sq ft; insumos indoor ≈ US$5,5-10,9 mil a 72-144 kg | [P] |
| Hanf Magazin, calculadora de electricidade (2026) | Cultivo pequeno com LED | ~2.600 kWh/kg, com o pressuposto de 1 g/W | [P] (pressuposto da calculadora, não medição) |
| SWEEP, *A Budding Opportunity* | Média do Colorado | ~2.650 kWh/kg | [não aberto] |
| Eurostat, `nrg_pc_205`, Portugal, banda IB (20-499 MWh), 2025-S2 | Preço da electricidade não doméstica | €0,1337/kWh sem impostos; €0,171 sem IVA; €0,209 com todos os impostos | [P-resumo] |

Leitura:
- **Energia** = produção × kWh/kg × preço:
  - favorável: 72 kg × 1.458 kWh/kg (indoor medido) × €0,171 = €17.951;
  - central: 96 kg × 1.458 × €0,171 = €23.935;
  - desfavorável: 144 kg × 2.000 × €0,209 = €60.192.

  Os kWh/kg de Boulder incluem o gás de aquecimento, aqui cobrado a preço de electricidade. As medições são do Colorado, com HPS, e o LED gasta menos. Os 2.000 kWh/kg do desfavorável estão abaixo da calculadora para LED pequeno e do SWEEP. A 3.000 kWh/kg, o desfavorável teria mais €30 mil.

  €0,171 é o preço sem IVA. O clube só deduz o IVA na proporção das entregas tributadas (ver «Limites»). Por isso o desfavorável usa €0,209. O preço não tem o prémio do contrato 100% renovável que o capítulo 8 exige no indoor.
- **Infra-estrutura.** Ao rendimento de Caulkins, 72-144 kg pedem 35-70 m² de cultivo indoor. Pelo custo do BOTEC, isso dá US$30-60 mil em dólares de 2013, não actualizados: a ordem de grandeza dos €60-90 mil de equipamento e adaptações do anexo.
  - Amortizados a cinco anos, como faz Caulkins, dão **€12-18 mil/ano**.
  - A linha anterior, de €30-50 mil por ano, implicava uma vida de menos de dois anos ou um investimento de €150-250 mil.
  - Com 1 kg/m² em vez dos 2 kg/m² de Caulkins, o BOTEC actualizado dá até ~€160 mil a 144 kg. A nota fica com o investimento do anexo e com o rendimento de Caulkins.
  - A substituição de lâmpadas já está na manutenção.
- **Substituição do equipamento.** O modelo de caixa não a tem. Na leitura principal, a amortização entra na quota e não sai em caixa. Enquanto houver dívida de arranque, paga a dívida.
  - Na leitura B (`duplo`), a amortização fica guardada para substituir o equipamento e não paga dívida: crédito de €63 / 120 / 217 mil, pago nos meses 57 / 73 / 89.
  - Sem essa reserva, ao fim de cinco anos o clube terá juntado só parte dos €60-90 mil. A dívida de substituição não cabe na excepção da dívida de arranque.
- **Insumos.** Os €8-12 mil batem com o BOTEC indoor.
- **Sementes e manutenção** ficam como pressuposto. O BOTEC trata a genética como investimento inicial, com propagação no próprio clube depois.

### Conformidade e fixos

| Fonte | O que dá | Valor | Estatuto |
| :---- | :---- | :---- | :---- |
| KCanG §18(2) | Frequência na lei alemã | «regelmäßig Stichproben», sem número | [P-resumo] |
| LAGeSo Berlim, *Merkblatt Qualitätssicherung* (06/2026), pp. 5-6 | O que é um lote e quantas análises | Lote é a colheita homogénea, nas mesmas condições e ao mesmo tempo. O clube fixa a frequência por «risikoorientierte Prüfverfahren» | [P] |
| Baviera, LGL, condição II.2.c) das licenças | Regime por risco | Potência e microbiologia em cada lote; contaminantes em pelo menos 2 lotes por ano. O VG Würzburg anulou-a a 04-02-2026, por razões que não se leram; há recurso | [P-resumo]; a anulação está por confirmar no texto integral |
| ARUC (Malta), regras de 23-05-2023, via Business of Cannabis | Regime maltês | Microbiologia, humidade e corpos estranhos em cada lote; potência periódica | [imprensa] |
| Clube de Dortmund (dados do próprio clube, via pesquisa de comparação) | Tamanho do lote | 65,9 kg em 92 lotes: 0,72 kg por lote | [imprensa] |
| Miraculix (lista de preços, 2026) | Preço por análise | Potência €65-80; microbiologia €80 (€95 na página de perguntas); contaminantes (microbiologia, metais, pesticidas) €340; micotoxinas €125; sem IVA | [P] |
| Vericann, lista de preços de 01-12-2026 | Idem | Potência €100-150; metais €150; pesticidas €320; micotoxinas €285; sem microbiologia | [P] |
| Cannanas (preços, 2026); guia bessergrowen (Mar. 2026) | Software de gestão do clube | €1/membro/mês; €0,50 noutra aplicação; o seed-to-sale não tem preço | [P] / [imprensa] |
| oeconomia.de (corretor, ~Jan. 2025) | Seguro de uma associação alemã | RC €161/ano, D&O €268/ano (com IVA); produto e instalações sem preço publicado | [P] |
| MVGM (Q3 2025), Cushman & Wakefield (Q3 2026), JLL (Jan. 2026) | Renda de armazém em Portugal | Média nacional €4,2/m²/mês; prime €6,0-6,5; Lisboa e Porto €7,5-8,3 (no MVGM o período da renda não é dito) | [P-resumo] |
| Zaask (plataforma, sem data) | Contabilidade organizada | €2.760-5.520/ano para 10-30 trabalhadores | [P-resumo], fraco |
| Taxas dos Länder (NRW, 29-10-2024; MV, 11-12-2024; Baviera, 02-01-2025) | Licença | Por acto, não por ano: €500-3.500 | [P] |

Leitura:
- **Análises por risco.** São lotes × (potência + microbiologia) + painéis de contaminantes × preço.
  - Lotes: 72 / 133 / 200 (72 kg em lotes de 1 kg; 96 e 144 kg nos 0,72 kg de Dortmund).
  - Por lote: €145 (Miraculix, Basic e microbiologia), €160 (Advanced e microbiologia) e €195 (Vericann Basic e microbiologia a ~€95).
  - Painel de contaminantes: €465 (Miraculix, contaminantes €340 e micotoxinas €125), €610 e €755 (Vericann, metais, pesticidas e micotoxinas). Faz-se 2 / 4 / 6 vezes por ano.
  - Total: **€11.370 / 23.773 / 43.530**.
  - Com o painel completo em cada lote, seriam €39.240 / 102.667 / 200.000.
  - A tabela anterior tinha €150-300 por lote e 120-144 lotes. O número de lotes era plausível, mas o preço pagava só potência e microbiologia, não o painel inteiro que o capítulo 8 pedia.
  - Nenhum dos dois laboratórios declara ISO 17025 em todo o painel, e não há preços de laboratórios portugueses.
- **Renda.** A 200-300 m², com €4,2 / 5,35 / 6,5 por m² e por mês, dá €10.080 / 16.050 / 23.400. Em Lisboa ou no Porto, a 300 m², seriam €27-30 mil. Os valores publicados são de grandes naves logísticas, e unidades de 200-300 m² costumam ser mais caras por m², mas para isso não há fonte.
- **Seguros (€4-6 mil)** ficam como pressuposto. Só a responsabilidade civil e a dos dirigentes têm preço publicado (~€430/ano).

### Verificação de cima para baixo: clubes que já funcionam

| Fonte | O que dá | Estatuto |
| :---- | :---- | :---- |
| Clubes alemães (Ganderkesee, GrowFarm, Anbauvereinigung SW, Tübingen, Soest; imprensa 2024-2026) | Quotas de €75-310/mês por 15-30 g; €5-10/g | [imprensa] |
| Alsdorfer Lunte (70 membros, só voluntários) | €53/membro/mês com IVA de 19% e sem contar as horas dos voluntários; €4-5/g se tivesse pessoal pago | [imprensa], a partir de um post que não foi aberto |
| Dortmund (240 membros) | ~38 kg/ano; 21,9 g/mês entre os que levantam, ~14 g por membro | [imprensa] |
| Barcelona (estudo 2017-2020); Basileia | ~11-14 g/mês | [não aberto] |
| Malta, Espanha, Bélgica, Basileia | €4,5-15/g | [imprensa] / [não aberto] |

Nenhum clube publica contas auditadas, e nenhum clube observado tem 400 membros com pessoal pago.

Os €53-88/mês do modelo ficam no fundo do que os clubes alemães cobram. O pessoal pago puxa o custo para cima e a escala para baixo, e os clubes alemães não têm nem uma coisa nem outra. O modelo produz 72-144 kg/ano. Dortmund, com 240 membros, produz ~38 kg.

## O que isto faz ao €72

O capítulo 8 e o anexo usam €72/mês sem IVA como quota de referência: €30 de quota e €2,10/g × 20 g. A parte paga por grama é a base do IVA do capítulo 8. Antes, os €72 eram o custo do clube central. Agora o central custa €66,1.

| Quota | Crédito de arranque necessário (leitura principal) | Dívida paga no mês |
| :---- | :---- | :---- |
| Cada cenário cobra o seu custo (€53 / 66 / 88) | €43 / 97 / 193 mil | 38 / 48 / 60 |
| €72 de referência ao consumo de cada cenário (€61,5 / 72 / 93) | nenhum (sobram ~€6 mil) / €72 mil / €173 mil | 13 / 31 / 44 |
| Antes (custos antigos, cada cenário cobra o seu) | €17 / 71 / 143 mil | 25 / 31 / 37 |

Com €72 fixos, independentemente do consumo, o desfavorável precisaria de 518 membros para equilibrar, acima do limite legal de 500.

**Proposta aos autores: manter o €72.**
- No central, a margem de ~€6 por membro e por mês (~€28 mil por ano) paga a dívida de arranque ao mesmo ritmo que antes.
- Enquanto houver dívida de arranque, o IVA do capítulo 8 não muda.
- Depois, com o excedente acima da reserva doado ao ICAD (anexo, «Proibição de Retenção de Excedentes»), há dois caminhos:
  - o ICAD recebe a margem;
  - ou a quota desce ao custo, a parte paga por grama passa de ~€42 a ~€36, e o IVA a ~86% do valor do capítulo 8.

O texto tem de deixar de dizer que o €72 é «igual à quota necessária» ou «o custo por membro» (ver «O que muda no texto»).

## O que fica para os autores

1. **Os 2 Oficiais de Prevenção a tempo inteiro.** São €69-88 mil por ano com encargos, 21-27% do custo do clube. A lei alemã pede um, membro do clube, sem horas nem remuneração fixadas. As tarefas do capítulo 8 parecem caber em bem menos de dois postos. Com um só posto, o custo central desce ~€43 mil com a reserva, e a quota de equilíbrio para ~€57.
2. **O tamanho do lote.** Com o regime por risco, o custo das análises pouco depende dele. Se o regulamento definir o lote, deve fazê-lo com a definição de Berlim: a colheita homogénea.

## O que muda no texto

- **Anexo A:**
  - tabela de custos (linhas ~195-256);
  - custo por membro (€702-1.018, €58-85);
  - exemplo da opção 2 (€344.000);
  - opção 3, «igual à quota necessária»;
  - comparação de preços (€1,95-5,66, €2,40-4,80) e o parágrafo da «vantagem competitiva»;
  - clubes de 200 e 500 membros;
  - «Quota necessária: €72»;
  - membros para equilibrar;
  - caixa de arranque (pico, crédito, as duas leituras).
- **Capítulo 8:**
  - testes (linhas ~395-405: «cada lote», €150-300/lote, €18-43 mil, 10-12 lotes por mês);
  - «~€72/mês, o custo por membro do Anexo A» (~867).
- **`docs/base-financiamento-clubes.md`:** os pressupostos, a caixa e «Não mudam: o custo anual».
- **`docs/registo-afirmacoes.md`.**

Os valores novos saem de `python3 docs/base-financiamento-clubes.py`.

## Limites

- Não se acharam:
  - preços de laboratórios portugueses e da Eurofins;
  - o prémio do seguro de produto e de instalações;
  - honorários de um ROC;
  - rendas de unidades pequenas;
  - o prémio do contrato de electricidade 100% renovável;
  - um salário de anúncio de canábis medicinal em Portugal.
- Os dólares de 2013 do BOTEC não foram actualizados.
- **IVA.** O clube cobra IVA na parte paga por grama, por isso só deduz o IVA dos seus custos nessa proporção (~58% no central). A parte não dedutível fica de fora, como nas outras notas, salvo a electricidade do desfavorável. Na electricidade e nas análises soma ~€3-10 mil por ano. Um laboratório alemão cobra 19% e um português 23%.
- As medições de energia são de 9 instalações no Colorado.
