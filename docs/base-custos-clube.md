# Custos anuais de um clube de 400 membros: fontes para as linhas do Anexo A

Nota de trabalho para a bead hal-y3v5. A tabela de custos do Anexo A (€280.600-407.200/ano a 400 membros) era estimativa dos autores sem fonte (revisão de 01-12-2026; `docs/TASKS.md`, ECON 3 e ECON 5). Esta nota dá fonte a cada linha que a tem, diz quais continuam a ser pressuposto e refaz o total. Data: 02-12-2026.

As contas estão em `docs/base-financiamento-clubes.py`, que passou a ter as linhas de custo uma a uma: `python3 docs/base-financiamento-clubes.py` dá os custos, o ponto de equilíbrio e a caixa; `python3 docs/base-financiamento-clubes.py antes` reproduz a tabela anterior (a diferença é de €1 mil na caixa, por arredondamentos da versão anterior).

## Resumo

- **O custo anual passa a €254.300 / 318.400 / 415.400** (favorável / central / desfavorável), contra €280.600 / 343.900 / 407.200. O intervalo alarga-se para os dois lados e o centro desce 7%. Por membro: €636-1.039/ano, €53-87/mês (central €66).
- **O pessoal não muda.** Os 2 Oficiais de Prevenção a tempo inteiro e o painel completo de análises em cada lote são escolhas do capítulo 8, não do anexo, e ficam. O salário do Oficial (€28-35 mil) bate com a 3.ª a 6.ª posição da carreira de técnico superior da Administração Pública; a crítica ECON 3 (salário subdimensionado) não se confirma.
- **O que muda:**
  - **Infra-estrutura.** €30-50 mil/ano passa a €12-18 mil, a amortização a cinco anos do equipamento de arranque (€60-90 mil).
  - **Energia.** €15-25 mil passa a €16-49 mil, medida em kWh por kg e por modo de cultivo.
  - **Análises.** €150-300 por lote, 120-144 lotes, passa a €545-1.000 por lote, 24-48 lotes. Lote de 3 kg.
  - **Renda.** Passa a vir das rendas de armazém publicadas.
- **A caixa aperta.** A linha de infra-estrutura antiga era, na leitura principal do modelo de caixa, €30-50 mil por ano cobrados aos membros e não gastos: uma folga escondida. Sem ela, o crédito de arranque sobe para €42 / 98 / 190 mil (era €17 / 71 / 143 mil), se cada cenário cobrar a quota que cobre o seu custo.
- **Com a quota de €72/mês, o clube central fica como estava.** Precisa de €73 mil de crédito e paga-o em 31 meses (era €71 mil e 31 meses). A €72 o central passa a ter ~€6/mês por membro acima do custo, e essa margem toma o lugar da folga antiga. Por isso o €72 fica e o IVA do capítulo 8 não mexe (ver «O que isto faz ao €72»).
- **O consumo observado nos clubes alemães anda pelos 14-22 g/mês por membro**, mais perto dos 15 g do que dos 30 g do anexo. A 15 g/mês, o custo por grama do clube é €3,53 / 4,42 / 5,77 sem IVA. O preço médio do mercado ilegal é €5,33 (mediana €4,73). No cenário desfavorável e com pouco consumo, o clube custa mais por grama do que o mercado ilegal.

## Tabela refeita (400 membros, € por ano, sem IVA)

| Linha | Antes | Agora (fav. / central / desf.) | Estatuto |
| :---- | :---- | :---- | :---- |
| Infra-estrutura | 30.000-50.000 | 12.000 / 15.000 / 18.000 | derivado: equipamento de arranque €60-90 mil a 5 anos |
| Energia | 15.000-25.000 | 15.685 / 23.935 / 49.248 | fonte (kWh/kg) + pressuposto (modo e produção) |
| Insumos | 8.000-12.000 | 8.000 / 10.000 / 12.000 | fonte para indoor; baixo para estufa |
| Sementes | 3.000-5.000 | 3.000 / 4.000 / 5.000 | pressuposto |
| Manutenção | 4.000-6.000 | 4.000 / 5.000 / 6.000 | pressuposto |
| **Cultivo** | 60.000-98.000 | **42.685 / 57.935 / 90.248** | |
| Salários (4,5 FTE) | 120.500-149.500 | 120.500 / 135.000 / 149.500 | fonte para o Oficial; pressuposto para os outros |
| Encargos | 23,75% | 23,6% / 24,5% / 25,75% | fonte (TSU) + um exemplo (seguro de acidentes) |
| **Pessoal** | 149.100-185.000 | **148.938 / 168.075 / 187.996** | |
| Análises | 18.000-43.200 | 13.080 / 24.640 / 48.000 | fonte (preço) + derivado (lotes) |
| Auditoria | 3.000-5.000 | 3.000 / 4.000 / 5.000 | pressuposto |
| Rastreabilidade | 2.000-4.000 | 2.400 / 4.800 / 6.000 | fonte |
| Seguros | 4.000-6.000 | 4.000 / 5.000 / 6.000 | pressuposto (só RC e D&O têm preço: ~€430) |
| **Conformidade** | 27.000-58.200 | **22.480 / 38.440 / 65.000** | |
| Renda | 12.000-18.000 | 10.080 / 16.050 / 23.400 | fonte (€/m²) + pressuposto (área) |
| Licenças, contabilidade, IT | 7.000-11.000 | 7.000 / 9.000 / 11.000 | contabilidade com fonte fraca; resto pressuposto |
| **Fixos** | 19.000-29.000 | **17.080 / 25.050 / 34.400** | |
| Reserva (10%) | 25.500-37.000 | 23.118 / 28.950 / 37.764 | regra do anexo |
| **Total** | **280.600-407.200** | **254.302 / 318.449 / 415.409** | |

Os três cenários juntam em cada coluna os pressupostos do mesmo lado: o favorável é estufa e 15 g/mês por membro (72 kg/ano); o central é indoor medido e 20 g/mês (96 kg); o desfavorável é indoor LED e 30 g/mês (144 kg). A produção entra na energia e no número de lotes.

## Fontes

Legenda: **[P]** fonte primária aberta a 02-12-2026; **[P-resumo]** aberta, lida através de um resumo automático; **[sec]** fonte secundária ou agregador; **pressuposto** é escolha dos autores. As notas de pesquisa completas, com o que não se encontrou, estão no repositório de trabalho (`custos-pessoal.md`, `custos-cultivo.md`, `custos-conformidade.md`, `custos-comparacao.md`).

### Pessoal

| Fonte | O que dá | Valor | Estatuto |
| :---- | :---- | :---- | :---- |
| Capítulo 8, «Rácio e carga de trabalho» | Quantos Oficiais de Prevenção | 2 por clube; acima de 300 membros, ambos a tempo inteiro | política da proposta |
| KCanG §23(4) | O que a lei alemã exige | Um responsável de prevenção, membro do clube, com certificado; sem horas nem rácio | [P] |
| Carreira de técnico superior da Administração Pública, 2026 (DL 13/2024 e actualização de 2026, via simula.pt) | Salário do Oficial de Prevenção | 1.ª posição €20.988/ano; 3.ª €28.401; 11.ª €53.583 (14 meses) | [sec]: o diploma e a tabela da DGAEP não foram abertos |
| CCT CNIS/FEPCES (BTE n.º 14, 08-07-2024, pp. 20-21) | Salários do sector social | Nível 1 €18.718/ano; enquadramento de um licenciado não encontrado | [P] |
| Contrato colectivo agrícola CAP/SETAAB 2025 | Piso de um técnico de produção | €14.378/ano | [sec] |
| Agregadores (Paylab, Worldsalaries, Payscale) | Cultivador e gestor | Cultivador €18-39 mil; gestor administrativo, média €20,6-25,7 mil | [sec], amostras pequenas |
| gov.pt, contribuições da entidade empregadora (actualizado 19-10-2026) | TSU | 23,75% em geral; 22,3% para entidades sem fins lucrativos | [P]; que um clube conte como tal é pressuposto |
| IGFSS, guia do FGCT v4.04 (13-08-2026), p. 4 | FGCT | Contribuições suspensas em 2026 | [P] |
| HR Portugal (um caso, 5 trabalhadores) | Seguro de acidentes de trabalho | 1,3-2,0% da massa salarial | [sec], exemplo isolado |
| Highlife CSC Soest (plano, Jan. 2025) | Pessoal de um clube alemão de 500 membros | 1 gestor pago, ~€3.000/mês | [imprensa] |

Leitura: o salário do Oficial (€28-35 mil) fica entre a 3.ª e a 6.ª posição da carreira pública. Um licenciado sem experiência entra abaixo (€21 mil), e o capítulo 8 pede experiência e formação em adições, por isso o intervalo fica. Os salários do cultivador, do gestor e do assistente ficam como estavam: as fontes não os contrariam, mas também não os fixam. Os encargos passam a TSU mais seguro de acidentes: 22,3% + 1,3% no favorável, 23,75% + 2,0% no desfavorável.

Os clubes alemães funcionam quase só com voluntários: a lei só deixa pagar a membros com contrato de pequena dimensão o trabalho ligado ao cultivo e à entrega (§17 KCanG). Os 4,5 FTE pagos são escolha da proposta portuguesa e são o que mais separa este modelo dos clubes alemães. A carga do Oficial de Prevenção que as tarefas do capítulo 8 descrevem foi estimada em ~0,2-0,6 FTE por pessoa (estimativa da pesquisa, com pressupostos), muito abaixo de dois postos a tempo inteiro. Isto é uma pergunta aos autores, não uma correcção: ver «O que fica para os autores».

### Cultivo

| Fonte | O que dá | Valor | Estatuto |
| :---- | :---- | :---- | :---- |
| Boulder County / ERS, *Cannabis Cultivator Energy Efficiency Assessments*, relatório de 04-05-2020, Tab. 1-4 | Energia medida por kg (9 instalações, Colorado, HPS) | Indoor: média 1.458 kWh/kg (1.013-2.902). Estufa: 1.274 kWh/kg | [P-resumo] |
| Caulkins, RAND WR-764 (2010), p. 3 | Rendimento e iluminação indoor | 513 g/m²/colheita, 4 colheitas/ano (~2 kg/m²/ano); só a luz, 1.209 kWh/kg; amortização do equipamento a 20%/ano («grounded in judgment not data») | [P] |
| BOTEC, relatório 5c para o regulador de Washington (22-10-2013), Tab. V.1-V.3 | Investimento e insumos | Indoor US$68/sq ft de instalação (US$102.505 para 1.500 sq ft), estufa US$20,75/sq ft; insumos indoor ≈ US$5,5-10,9 mil a 72-144 kg | [P] |
| Hanf Magazin, calculadora de electricidade (2026); SWEEP | Indoor LED | ~2.000-2.650 kWh/kg | [P] (pressuposto da calculadora) / [sec] |
| Eurostat, `nrg_pc_205`, Portugal, banda IB (20-499 MWh), 2025-S2 | Preço da electricidade não doméstica | €0,1337/kWh sem impostos; **€0,171 sem IVA**; €0,209 com tudo | [P-resumo] |

Leitura:
- **Energia** = produção × kWh/kg × €0,171:
  - favorável: 72 kg × 1.274 kWh/kg (estufa medida) = €15.700;
  - central: 96 kg × 1.458 kWh/kg (indoor medido) = €23.900;
  - desfavorável: 144 kg × 2.000 kWh/kg (indoor LED, pressuposto central das fontes) = €49.200.

  As medições são do Colorado, com lâmpadas HPS e aquecimento a gás no Inverno, e nenhuma mede uma estufa portuguesa. O preço não tem o prémio do contrato 100% renovável que o capítulo 8 exige no indoor.
- **Infra-estrutura.** Ao rendimento de Caulkins, 72-144 kg pedem 35-70 m² de cultivo indoor. Pelo custo do BOTEC, isso dá US$30-60 mil em dólares de 2013, não actualizados. É a ordem de grandeza dos €60-90 mil de equipamento e adaptações do anexo.
  - Amortizado a cinco anos, como faz Caulkins, dá **€12-18 mil/ano**.
  - A linha anterior, de €30-50 mil por ano, implicava uma vida de menos de dois anos ou um investimento de €150-250 mil, e nenhuma das fontes sustenta uma coisa nem outra.
  - A substituição de lâmpadas já está na linha da manutenção.
- **Insumos.** Os €8-12 mil batem com o BOTEC indoor. Numa estufa podem ser mais altos.
- **Sementes e manutenção** ficam como pressuposto. O BOTEC trata a genética como investimento inicial, com propagação no próprio clube depois.

### Conformidade e fixos

| Fonte | O que dá | Valor | Estatuto |
| :---- | :---- | :---- | :---- |
| Capítulo 8, «Testes obrigatórios» | O que se analisa | Cada lote antes da distribuição; potência, pesticidas, metais, micotoxinas, microbiologia; ISO 17025 | política da proposta |
| KCanG §18(2) | Frequência na lei alemã | «regelmäßig Stichproben», sem número | [P-resumo] |
| LAGeSo Berlim, *Merkblatt Qualitätssicherung* (06/2026), p. 5 | O que é um lote | Colheita homogénea, nas mesmas condições e ao mesmo tempo; frequência fixada pelo clube, por risco | [P] |
| Miraculix (lista de preços, 2026) | Preço por análise e tamanho da amostra | Potência €80; microbiologia €80; contaminantes (micro, metais, pesticidas) €340; micotoxinas €125. Painel completo €545 sem IVA. Amostras de lotes até 3 kg | [P] |
| Vericann, lista de preços de 01-12-2026 | Idem | Potência €150, metais €150, pesticidas €320, micotoxinas €285 (sem microbiologia): €905 sem IVA | [P] |
| Cannanas (preços, 2026); guia bessergrowen (Mar. 2026) | Software de gestão do clube | €1/membro/mês; €0,50 noutra aplicação; rastreabilidade sem preço | [P] / [imprensa] |
| oeconomia.de (corretor, ~Jan. 2025) | Seguro de uma associação alemã | RC €161/ano, D&O €268/ano (com IVA); produto e instalações sem preço publicado | [P] |
| MVGM (Q3 2025), Cushman & Wakefield (Q3 2026), JLL (Jan. 2026) | Renda de armazém em Portugal | Média nacional €4,2/m²/mês; prime €6,0-6,5; Lisboa e Porto até €7,5-8,3 | [P-resumo] |
| Zaask (plataforma, sem data) | Contabilidade organizada | €2.760-5.520/ano para 10-30 trabalhadores | [P-resumo], fraco |
| Taxas dos Länder (NRW 29-10-2024; MV 11-12-2024; Baviera 02-01-2025) | Licença | Por acto, não por ano: €500-3.500 | [P] |

Leitura:
- **Análises.** A tabela anterior tinha 120-144 lotes por ano, ou seja, lotes de 0,5-1,2 kg, e €150-300 por lote. Esse preço só paga potência e microbiologia, não o painel que o capítulo 8 exige.
  - Com lotes de 3 kg (o tamanho de amostra da Miraculix), 72-144 kg dão 24-48 lotes.
  - O painel completo custa €545 (Miraculix) a ~€1.000 (Vericann, com microbiologia).
  - Total: **€13.080 / 24.640 / 48.000**.
  - Nenhum dos dois laboratórios declara ISO 17025 em todo o painel, e não há preços de laboratórios portugueses. Um laboratório português cobraria IVA de 23%, que o clube não deduz.
  - Se a proposta adoptasse o regime por risco da Baviera (potência e microbiologia por lote, contaminantes duas vezes por ano), a linha cairia para €5-10 mil.
- **Renda.** A 200-300 m², com €4,2 / 5,35 / 6,5 por m² e por mês, dá €10.080 / 16.050 / 23.400. Os valores publicados são de grandes naves logísticas. Unidades de 200-300 m² costumam ser mais caras por m², mas não há fonte.
- **Seguros (€4-6 mil)** ficam como pressuposto. Só a responsabilidade civil e a dos dirigentes têm preço publicado (~€430/ano).

### Verificação de cima para baixo: clubes que já funcionam

| Fonte | O que dá | Estatuto |
| :---- | :---- | :---- |
| Clubes alemães (Ganderkesee, GrowFarm, Anbauvereinigung SW, Tübingen, Soest; imprensa 2024-2026) | Quotas de €75-310/mês por 15-30 g; preço por grama de €5-10 | [imprensa] |
| Alsdorfer Lunte (70 membros, só voluntários) | Custo real de €53/membro/mês; €4-5/g se tivesse pessoal pago | [imprensa], a partir de um post que não foi aberto |
| Dortmund, Soest, Barcelona | Consumo de ~11-22 g/mês por membro; Dortmund ~38 kg/ano com 240 membros | [imprensa] / estudos 2014-15 |
| Malta, Espanha, Bélgica, Basileia | €4,5-15/g | [imprensa] / [sec] |

Nenhum clube publica contas auditadas, e nenhum clube observado tem 400 membros com pessoal pago. Os €53-87/mês do modelo ficam no fundo do que os clubes alemães cobram. O pessoal pago puxa o custo para cima e a escala para baixo, e os clubes alemães não têm nem uma coisa nem outra.

## O que isto faz ao €72

O capítulo 8 e o anexo usam €72/mês sem IVA como quota de referência: €30 de quota e ~€42 pagos por grama, que é a base do IVA do capítulo 8. Antes, os €72 eram o custo do clube central. Agora o central custa €66,3, e o €72 deixa de ser «a quota necessária» e passa a ser uma quota que cobre o custo central com margem.

| Quota | Crédito de arranque necessário (leitura principal) | Dívida paga no mês |
| :---- | :---- | :---- |
| Cada cenário cobra o seu custo (€53 / 66 / 87) | €42 / 98 / 190 mil | 38 / 48 / 60 |
| €72 em todos | o favorável dispensa crédito (sobram ~€47 mil); o central precisa de €73 mil; o desfavorável nunca equilibra | 10 / 31 / nunca |
| Antes (custos antigos, cada cenário cobra o seu) | €17 / 71 / 143 mil | 25 / 31 / 38 |

Mantém-se o €72. No central, a margem de ~€6 por membro e por mês (~€27 mil por ano) paga a dívida de arranque ao mesmo ritmo que antes. Nos três cenários, a quota de equilíbrio passa a €53-87. O IVA do capítulo 8 assenta no €72 e não muda.

O que muda no texto é a razão do €72: deixa de ser «igual à quota necessária» e passa a ser «a quota de referência, ~9% acima do custo central, com a margem a pagar a dívida de arranque». Com o excedente doado ao ICAD acima da reserva, a margem só fica no clube enquanto houver dívida de arranque. Depois disso, ou a quota desce ou o ICAD recebe o excedente.

## O que fica para os autores

1. **Os 2 Oficiais de Prevenção a tempo inteiro.** São €69-88 mil por ano com encargos, 21-27% do custo do clube. A lei alemã pede um, voluntário. As tarefas do capítulo 8 parecem caber em bem menos de dois postos. Com um só posto, o custo central desce ~€43 mil com a reserva, e a quota de equilíbrio para ~€57.
2. **O painel completo em cada lote.** Com o regime por risco da Baviera, a linha das análises desce €10-40 mil.

Nenhuma das duas se muda aqui: são política do capítulo 8.

## Limites

- Não se acharam: preços de laboratórios portugueses e da Eurofins; o prémio do seguro de produto e de instalações; honorários de um ROC; rendas de unidades pequenas; o prémio do contrato de electricidade 100% renovável; nenhum salário de anúncio de canábis medicinal em Portugal.
- Os dólares de 2013 do BOTEC não foram actualizados.
- O IVA não dedutível fica de fora, como nas outras notas. Sobre a electricidade são mais 22% e sobre as análises de um laboratório português mais 23%: ~€7-22 mil por ano no total.
- As medições de energia são de 9 instalações no Colorado.
