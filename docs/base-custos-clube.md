# Custos anuais de um clube de 400 membros: fontes para as linhas do Anexo A

Nota de trabalho para a bead hal-y3v5. A tabela de custos do Anexo A (€280.600-407.200/ano a 400 membros) era estimativa dos autores sem fonte (revisão de 01-12-2026; `docs/TASKS.md`, ECON 3 e ECON 5). Esta nota dá fonte a cada linha que a tem, diz quais continuam a ser pressuposto e refaz o total. Data: 02-12-2026. Na mesma data foi revista onze vezes por um revisor adversarial e recebeu uma decisão dos autores sobre as análises (abaixo); esta versão incorpora tudo.

As contas estão em `docs/base-financiamento-clubes.py`, que passou a ter as linhas de custo uma a uma.
- `python3 docs/base-financiamento-clubes.py` dá os custos, o preço ao consumo, o ponto de equilíbrio e a caixa.
- `python3 docs/base-financiamento-clubes.py antes` reproduz a tabela anterior. A caixa difere em até €1 mil, por arredondamentos da versão anterior.

## Resumo

- **O custo anual passa a €262.500 / 320.200 / 436.300** (favorável / central / desfavorável), com a reserva de 10%, que só se cobra até ao tecto (sem ela, €238.600 / 291.100 / 396.600), contra €280.600 / 343.900 / 407.200.
  - O intervalo alarga-se para os dois lados e o centro desce 7%.
  - Por membro: €656-1.091/ano, ou €55-91/mês (central €67).
- **As análises passam a regime por risco** (decisão dos autores, 02-12-2026): potência e microbiologia em cada lote, e o painel de contaminantes (pesticidas, metais, micotoxinas) uma vez por mês.
  - Com o painel completo em cada lote, como está no capítulo 8, e lotes de 0,7-1 kg, as análises custariam €43-198 mil por ano. O total iria a €290 / 374 / 592 mil (€78/mês no central).
  - Os números do regime vêm da Baviera: a condição II.2.c) das licenças pedia potência e microbiologia por lote e contaminantes em pelo menos dois lotes por ano. O VG Würzburg anulou-a a 04-02-2026, e há recurso.
  - Berlim manda o clube fixar a frequência por risco, sem número. Malta testa a microbiologia em cada lote e a potência só periodicamente.
  - O painel mensal é escolha dos autores, mais apertada do que a condição bávara. Por lote, a nota não orça a actividade de água que a Baviera pedia.
- **O pessoal não muda.** Os 2 Oficiais de Prevenção a tempo inteiro são escolha do capítulo 8 e ficam.
  - O salário do Oficial (€28-35 mil) começa perto da 3.ª posição da carreira de técnico superior da Administração Pública (€28.401, a de entrada dos doutorados).
  - As fontes abertas não confirmam a crítica ECON 3 (salário subdimensionado). A carreira de técnico superior de saúde, que a crítica invoca, não foi vista.
- **O que muda:**
  - **Infra-estrutura.** €30-50 mil/ano passa a €12-18 mil, a amortização a cinco anos do equipamento de arranque.
  - **Energia.** Passa a vir de kWh por kg medidos e do preço da electricidade.
  - **Análises.** Ver acima.
  - **Renda.** Passa a vir das rendas de armazém publicadas.
- **A quota passa a ser a que cobre o custo**, como a opção 3 do anexo já define o preço por grama («o necessário para cobrir os custos não cobertos pela quota»). O €72 (€30 de quota e €2,10/g × 20 g) deixa de ser o preço da proposta. O exemplo da opção 3 a 20 g/mês passa a €30 + ~€1,84/g × 20 g ≈ €66,7 sem IVA (€75,1 com IVA na parte por grama; €82,0 se a AT tributar a quota), enquanto há dívida. Depois, com a reserva cheia, €30 + ~€1,53/g × 20 g ≈ €60,6 (€67,7 com IVA na parte por grama; €74,6 se a AT tributar a quota).
- **A caixa aperta.** A linha de infra-estrutura antiga era, no modelo de caixa, €30-50 mil por ano cobrados aos membros e não gastos. Com ela reduzida a €12-18 mil, e cada cenário a cobrar o seu custo:
  - o crédito de arranque sobe para €43 / 98 / 198 mil (era €16 / 70 / 142 mil);
  - sem subsídio, sobe para €118 / 173 / 273 mil (era €91 / 145 / 217 mil).
  - O crédito de €40 mil do mix do anexo deixa de chegar em todos os cenários: no favorável faltam €3 mil.
- **Ao consumo observado, enquanto paga a dívida de arranque, o clube custa o mesmo que o mercado ilegal, ou mais (€5,11-6,33/g a 14-11 g).** O consumo observado anda pelos 11-14 g/mês por membro inscrito: em Dortmund, 21,9 g entre os que levantam e ~14 g por membro.
  - A 14 g, o central cobre o custo com €63,7/mês: €30 de quota e €2,41 por grama, sem IVA. Com a quota e o IVA, o grama sai a €5,11.
  - Fica acima da mediana do mercado ilegal (€4,73) e abaixo da média (€5,33).
  - A 12 g, fica em €5,86/g, acima das duas.
  - No central, enquanto paga a dívida, a vantagem de preço só existe acima de ~15,3 g por membro, ou com menos pessoal. A vantagem que sobra é a qualidade testada e a segurança jurídica.
- **Depois da dívida e de encher a reserva, a quota desce.** A quota que cobre o custo leva a reserva de 10% (€24-40 mil por ano). Enquanto há dívida de arranque, essa parte paga-a. Depois, com a reserva no tecto do anexo («Acumulação máxima 10% custos anuais; excedente doado ICAD»), cobrá-la seria a transferência para o ICAD que esta nota recusa no €72. Por isso a reserva só se cobra até ao tecto.
  - Os números abaixo supõem que a amortização do equipamento (€12-18 mil por ano) vai para o fundo de renovação, ou paga o crédito das substituições, como se propõe em «O que fica para os autores», 3. Sem esse fundo, e lida a regra em caixa, a amortização passa também o tecto e vai para o ICAD: €0,27 / 0,42 / 0,56M por ano no central, que o balanço não conta.
  - Sem a reserva, o central fica em €57,9 a 14 g e €60,6 a 20 g.
  - A 14 g, com a quota e o IVA, o grama sai a €4,60, abaixo da mediana do mercado ilegal, e o limiar desce para ~13,6 g.
  - O IVA por membro desce para ~€77-85.
- **O IVA das entregas desce.** No capítulo 8 é ~€116 por membro e por ano (23% de €42/mês). Com o preço que cobre o custo, no central são ~€101 a 20 g e ~€93 a 14 g enquanto há dívida, e ~€85 e ~€77 depois.

## Tabela refeita (400 membros, € por ano)

| Linha | Antes | Agora (fav. / central / desf.) | Estatuto |
| :---- | :---- | :---- | :---- |
| Infra-estrutura | 30.000-50.000 | 12.000 / 15.000 / 18.000 | pressuposto: equipamento de arranque €60-90 mil (anexo) a 5 anos (juízo de Caulkins) |
| Energia | 15.000-25.000 | 17.951 / 23.935 / 60.192 | fonte (kWh/kg medido, preço) + pressuposto (produção; 2.000 kWh/kg no desfavorável) |
| Insumos | 8.000-12.000 | 8.000 / 10.000 / 12.000 | fonte para indoor (conta a partir do BOTEC) |
| Sementes | 3.000-5.000 | 3.000 / 4.000 / 5.000 | pressuposto |
| Manutenção | 4.000-6.000 | 4.000 / 5.000 / 6.000 | pressuposto |
| **Cultivo** | 60.000-98.000 | **44.951 / 57.935 / 101.192** | |
| Salários (4,5 FTE) | 120.500-149.500 | 120.500 / 135.000 / 149.500 | fonte para o Oficial; pressuposto para os outros |
| Encargos | 23,75% | 23,6% / 24,5% / 25,75% | fonte (TSU) + um exemplo (seguro de acidentes) |
| **Pessoal** | 149.100-185.000 | **148.938 / 168.075 / 187.996** | |
| Análises | 18.000-43.200 | 18.240 / 26.196 / 56.060 | fonte (preços) + pressuposto (lotes, Salmonella) |
| Auditoria | 3.000-5.000 | 3.000 / 4.000 / 5.000 | pressuposto |
| Software e rastreabilidade | 2.000-4.000 | 2.400 / 4.800 / 6.000 | fonte para o software de gestão; o seed-to-sale não tem preço; 6.000 é pressuposto |
| Seguros | 4.000-6.000 | 4.000 / 5.000 / 6.000 | pressuposto (na Markel, a RC não tem preço publicado — os clubes são tarifados por análise prévia — e a D&O parte de €680/ano líquidos para €100.000; referência de mercado, oeconomia: RC €161 + D&O €268) |
| **Conformidade** | 27.000-58.200 | **27.640 / 39.996 / 73.060** | |
| Renda | 12.000-18.000 | 10.080 / 16.050 / 23.400 | fonte (€/m²) + pressuposto (área) |
| Licenças, contabilidade, IT | 7.000-11.000 | 7.000 / 9.000 / 11.000 | contabilidade com fonte fraca; resto pressuposto |
| **Fixos** | 19.000-29.000 | **17.080 / 25.050 / 34.400** | |
| Reserva (10%) | 25.500-37.000 | 23.861 / 29.106 / 39.665 | regra do anexo |
| **Total** | **280.600-407.200** | **262.470 / 320.161 / 436.313** | |

O que cada coluna junta:
- **Favorável:** 15 g/mês por membro (72 kg/ano), indoor medido, electricidade sem IVA, lotes de 1 kg.
- **Central:** 20 g/mês (96 kg), o mesmo indoor e o mesmo preço, lotes de 1 kg. É o consumo do anexo, acima do observado (11-14 g). A 14 g, o central custa €305.900 (€63,7/mês) e pede €94 mil de crédito, pago no mês 48.
- **Desfavorável:** 30 g/mês (144 kg), 2.000 kWh/kg, electricidade com todos os impostos, lotes de 0,72 kg (Dortmund).

Não são limites. Nenhuma coluna usa o valor mais alto das fontes em todas as linhas: a energia não vai aos 2.600 kWh/kg, a renda não vai à de Lisboa e do Porto, e o rendimento é o de Caulkins. O que isso acrescentaria está em cada secção.

A produção só mexe na energia e nas análises. O preço ao consumo observado está em «Preço por grama e IVA».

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
- **Salário do Oficial (€28-35 mil).** Começa perto da 3.ª posição da carreira pública, a de entrada dos doutorados. Um licenciado entra na 1.ª (€21 mil). O capítulo 8 pede licenciatura e formação em adições e só prefere experiência. O intervalo fica como escolha dos autores.
- **Outros salários.** Os do cultivador, do gestor e do assistente ficam como estavam, por prudência. Os do gestor e do assistente estão acima do que as fontes mostram, e nenhuma fonte fixa o do cultivador.
  - Com os mesmos 4,5 FTE, o Oficial a €28-35 mil e os outros três nos valores das fontes, a linha seria ~€123-171 mil.
  - Com o Oficial também na 1.ª a 3.ª posição, ~€106-153 mil.
- **Encargos.** São TSU mais seguro de acidentes: 22,3% + 1,3% no favorável, 23,75% + 2,0% no desfavorável. Os 24,5% do central são o ponto médio, sem fonte própria.
- **Os clubes alemães funcionam quase só com voluntários.** A lei só deixa pagar a membros, com contrato de pequena dimensão, o trabalho ligado ao cultivo e à entrega (§17 KCanG). Os 4,5 FTE pagos são escolha da proposta portuguesa, e são o que mais separa este modelo dos clubes alemães.
- **Carga do Oficial de Prevenção.** A pesquisa estimou, com pressupostos, que as tarefas do capítulo 8 pedem ~0,2-0,6 FTE para a função inteira num clube de 400 membros. É entre um terço e um décimo dos dois postos a tempo inteiro. Fica como pergunta aos autores, não como correcção (ver «O que fica para os autores»).

### Cultivo

| Fonte | O que dá | Valor | Estatuto |
| :---- | :---- | :---- | :---- |
| Boulder County / ERS, *Cannabis Cultivator Energy Efficiency Assessments*, relatório de 04-05-2020, Tab. 1-4 | Energia medida por kg (9 instalações, Colorado, lâmpadas HPS), com electricidade e gás de aquecimento | Indoor: média 1.458 kWh/kg (1.013-2.902); estufa com luz suplementar: 1.274 kWh/kg | [P-resumo] |
| Caulkins, RAND WR-764 (2010), p. 3 | Rendimento e iluminação indoor | 513 g/m²/colheita, 4 colheitas/ano (~2 kg/m²/ano, de 77 operações ilegais nos Países Baixos); só a luz, 1.209 kWh/kg (conta a partir dos números da fonte); equipamento amortizado a 20%/ano, «grounded in judgment not data» | [P] |
| BOTEC, relatório 5c para o regulador de Washington (22-10-2013), Tab. V.1-V.3 | Investimento e insumos | Indoor US$68/sq ft de instalação (US$102.505 para 1.500 sq ft); estufa sem luz suplementar US$20,75/sq ft; insumos indoor ≈ US$5,5-10,9 mil a 72-144 kg (conta a partir dos números da fonte) | [P] |
| Hanf Magazin, calculadora de electricidade (2026) | Cultivo pequeno com LED | ~2.600 kWh/kg, com o pressuposto de 1 g/W | [P] (pressuposto da calculadora, não medição) |
| SWEEP, *A Budding Opportunity* | Média do Colorado | ~2.650 kWh/kg | [não aberto] |
| Eurostat, `nrg_pc_205`, Portugal, banda IB (20-499 MWh), 2025-S2 | Preço da electricidade não doméstica | €0,1337/kWh sem impostos; €0,171 sem IVA; €0,209 com todos os impostos | [P-resumo] |

Leitura:
- **Energia** = produção × kWh/kg × preço:
  - favorável: 72 kg × 1.458 kWh/kg (indoor medido) × €0,171 = €17.951;
  - central: 96 kg × 1.458 × €0,171 = €23.935;
  - desfavorável: 144 kg × 2.000 × €0,209 = €60.192.

  Os kWh/kg de Boulder incluem o gás de aquecimento, aqui cobrado a preço de electricidade. As medições são do Colorado, com HPS, e o LED gasta menos. Os 2.000 kWh/kg do desfavorável são pressuposto: ficam abaixo da calculadora para LED pequeno e do SWEEP. A 2.600, o desfavorável teria mais €18 mil.

  €0,171 é o preço sem IVA, e o clube só deduz o IVA na proporção das entregas tributadas (ver «Limites»). Por isso o desfavorável usa €0,209. O preço não tem o prémio do contrato 100% renovável que o capítulo 8 exige no indoor.
- **Infra-estrutura.** Ao rendimento de Caulkins, 72-144 kg pedem 35-70 m² de cultivo indoor. Pelo custo do BOTEC, isso dá US$30-60 mil em dólares de 2013, não actualizados: a ordem de grandeza dos €60-90 mil de equipamento e adaptações do anexo.
  - Amortizados a cinco anos, como faz Caulkins, dão **€12-18 mil/ano**.
  - A linha anterior, de €30-50 mil por ano, implicava uma vida de menos de dois anos ou um investimento de €150-250 mil.
  - Com 1 kg/m² em vez dos 2 kg/m² de Caulkins, o BOTEC dá até US$122 mil de 2013 a 144 kg (~€160 mil com uma inflação estimada, não verificada). A nota fica com o investimento do anexo e com o rendimento de Caulkins.
  - A substituição de lâmpadas já está na manutenção.
- **Substituição do equipamento.** O modelo de caixa não a tem. Na leitura principal, a amortização entra na quota e não sai em caixa: enquanto houver dívida de arranque, paga a dívida.
  - Na leitura B (`duplo`), a amortização fica guardada para substituir o equipamento e não paga dívida: crédito de €63 / 121 / 222 mil, pago nos meses 56 / 73 / 88.
  - Lidas em caixa, as regras do anexo deixam a amortização pagar a dívida de arranque, mas não a deixam guardar nem pagar um crédito para a substituição. Lidas em contas, deixam-na ficar no clube e pagar esse crédito, mas nada a reserva para isso (ver «O que fica para os autores», 3).
- **Insumos.** Os €8-12 mil batem com o BOTEC indoor.
- **Sementes e manutenção** ficam como pressuposto. O BOTEC trata a genética como investimento inicial, com propagação no próprio clube depois.

### Conformidade e fixos

| Fonte | O que dá | Valor | Estatuto |
| :---- | :---- | :---- | :---- |
| KCanG §18(2) | Frequência na lei alemã | «regelmäßig Stichproben», sem número | [P-resumo] |
| LAGeSo Berlim, *Merkblatt Qualitätssicherung* (06/2026), pp. 5-6 | O que é um lote e quantas análises | Lote é a colheita homogénea, nas mesmas condições e ao mesmo tempo. O clube fixa a frequência por «risikoorientierte Prüfverfahren», sem número | [P] |
| Baviera, LGL, condição II.2.c) das licenças | Regime com números | Potência e microbiologia (com Salmonella e actividade de água) em cada lote; contaminantes em pelo menos 2 lotes por ano, de ciclos de cultivo diferentes e não consecutivos. O VG Würzburg anulou-a a 04-02-2026, por razões que não se leram; há recurso | [P-resumo]; a anulação está por confirmar no texto integral |
| ARUC (Malta), regras de 23-05-2023, via Business of Cannabis | Regime maltês | Microbiologia, humidade e corpos estranhos em cada lote; potência periódica; nada sobre contaminantes | [imprensa] |
| Clube de Dortmund (dados do próprio clube, via pesquisa de comparação) | Tamanho do lote | 65,9 kg colhidos em 92 lotes testados: 0,72 kg por lote. Clube de 240 membros; metais e microbiologia antes da entrega só desde Fevereiro de 2026 | [imprensa] |
| Miraculix (lista de preços, 2026) | Preço por análise | Potência €65-80; microbiologia (germes totais, leveduras e bolores, E. coli) €80 (€95 na página de perguntas); metais €90; pesticidas €195; micotoxinas €125; pacote «Schadstoffe» (microbiologia, metais, pesticidas) €340; sem IVA. Sem Salmonella | [P] |
| Vericann, lista de preços de 01-12-2026 | Idem | Potência €100-150; metais €150; pesticidas €320; micotoxinas €285; sem microbiologia | [P] |
| Cannanas (preços, 2026); guia bessergrowen (Mar. 2026) | Software de gestão do clube | €1/membro/mês; €0,50 noutra aplicação; o seed-to-sale não tem preço | [P] / [imprensa] |
| oeconomia.de (corretor, ~Jan. 2025) | Seguro de uma associação alemã | RC €161/ano, D&O €268/ano (com IVA); produto e instalações sem preço publicado | [P] |
| MVGM (Q3 2025), Cushman & Wakefield (Q3 2026), JLL (Jan. 2026) | Renda de armazém em Portugal | Média nacional €4,2/m²/mês; prime €6,0-6,5; Lisboa e Porto €7,5-8,3 (no MVGM o período da renda não é dito) | [P-resumo] |
| Zaask (plataforma, sem data) | Contabilidade organizada | €2.760-5.520/ano para 10-30 trabalhadores | [P-resumo], fraco |
| Taxas dos Länder (NRW, 29-10-2024; MV, 11-12-2024; Baviera, 02-01-2025) | Licença | Por acto, não por ano: €500-3.500 | [P] |

Leitura:
- **Análises por risco.** Por risco quer dizer que a frequência sobe com o risco. O regulamento deve dizer quando um lote leva o painel inteiro:
  - falha na microbiologia;
  - mudança de substrato, de fertilizante ou de fornecedor;
  - tratamento contra pragas;
  - variedade nova;
  - pelo menos um lote por ciclo de cultivo.

  Deve dizer também o que acontece aos lotes entregues desde o último painel aprovado se um painel falhar: amostra de retenção de cada lote e retirada aos membros. A nota orça o painel uma vez por mês e não os gatilhos.
- **Conta das análises:** lotes × análise por lote + 12 painéis × preço do painel.
  - Lotes: 72 / 96 / 200 (lotes de 1 kg a 72 e 96 kg; os 0,72 kg de Dortmund a 144 kg). Dortmund entrega ~38 kg por ano, e a 96-144 kg as colheitas por variedade devem ser maiores. O lote de 1 kg é pressuposto.
  - Por lote: €185 / 200 / 235. É potência (Miraculix €65 ou €80; Vericann Basic €100) mais microbiologia (Miraculix €80, ou €95 da página de perguntas no desfavorável, porque a Vericann não a faz), mais ~€40 de Salmonella. A Salmonella é pressuposto: o capítulo 8 pede-a e nenhum preço se encontrou.
  - Painel de contaminantes, sem microbiologia: €410 (Miraculix: metais, pesticidas, micotoxinas), €583 (ponto médio) e €755 (Vericann).
  - Total: **€18.240 / 26.196 / 56.060**.
  - Com o painel completo em cada lote, seriam €42.840 / 75.168 / 198.000.
- **O tamanho do lote pesa.** No central, a parte por lote é ~73% da linha. Com lotes de 3 kg seria ~€13 mil, e com 0,72 kg ~€33 mil.
- **A tabela anterior** tinha €150-300 por lote e 120-144 lotes. O número de lotes era plausível. O preço pagava só potência e microbiologia, e não o painel inteiro que o capítulo 8 pedia.
- **Acreditação e preços em Portugal.** Nenhum dos dois laboratórios declara ISO 17025 em todo o painel, e não há preços de laboratórios portugueses.
- **Renda.** A 200-300 m², com €4,2 / 5,35 / 6,5 por m² e por mês, dá €10.080 / 16.050 / 23.400. Em Lisboa ou no Porto, a 300 m², seriam €27-30 mil. Os valores publicados são de grandes naves logísticas. Unidades de 200-300 m² costumam ser mais caras por m², mas para isso não há fonte.
- **Seguros (€4-6 mil)** ficam como pressuposto: na Markel, a RC não tem preço publicado (os clubes são tarifados por análise prévia) e a D&O parte de €680/ano líquidos para €100.000; como referência de mercado, a oeconomia.de publica RC €161/ano e D&O €268/ano com IVA — da soma dos dois (€429) vinha o antigo valor do conjunto RC+D&O.

### Verificação de cima para baixo: clubes que já funcionam

| Fonte | O que dá | Estatuto |
| :---- | :---- | :---- |
| Clubes alemães (Ganderkesee, GrowFarm, Anbauvereinigung SW, Tübingen, Soest; imprensa 2024-2026) | Quotas de €75-310/mês por 15-30 g; €5-12/g | [imprensa] |
| Alsdorfer Lunte (70 membros, só voluntários) | €53/membro/mês com IVA de 19% e sem contar as horas dos voluntários; €4-5/g se tivesse pessoal pago | [imprensa], a partir de um post que não foi aberto |
| Dortmund (240 membros) | Entrega ~38 kg/ano; 21,9 g/mês entre os que levantam, ~14 g por membro | [imprensa] |
| Barcelona (estudo 2017-2020) [não aberto]; Basileia [P] | ~11-14 g/mês; até ~11 g | |
| Malta, Espanha, Bélgica, Basileia | €4,5-15/g | [imprensa] / [P] |

Nenhum clube publica contas auditadas, e nenhum clube observado tem 400 membros com pessoal pago. Os €55-91/mês do modelo (€60-105 com IVA) ficam no fundo do que os clubes alemães cobram. O pessoal pago puxa o custo para cima e a escala para baixo, e os clubes alemães não têm nem uma coisa nem outra.

## Preço por grama e IVA

Os valores vêm de `python3 docs/base-financiamento-clubes.py`, na secção «ao consumo». A energia e as análises são refeitas à produção de cada consumo. A quota de €30 é isenta, e o resto paga-se por grama com IVA de 23%. A quota leva a reserva de 10%: são os preços enquanto o clube paga a dívida de arranque e enche a reserva. Os de depois estão no resumo.

| Consumo (g/mês por membro) | Quota que cobre o custo, central (com reserva) | Preço por grama, além dos €30 de quota, sem IVA | Custo por grama, com os €30 de quota e o IVA (fav. / central / desf.) | IVA por membro e por ano, central |
| :---- | :---- | :---- | :---- | :---- |
| 12 | €62,7 | €2,73 | 4,88 / **5,86** / 7,23 | €90 |
| 14 | €63,7 | €2,41 | 4,27 / **5,11** / 6,34 | €93 |
| 15 | €64,2 | €2,28 | 4,02 / **4,81** / 5,99 | €94 |
| 20 | €66,7 | €1,84 | 3,16 / **3,76** / 4,74 | €101 |

A comparação usa o custo por grama com os €30 de quota e o IVA: é o que o membro paga por mês, a dividir pelos gramas. O mercado ilegal custa €5,33 em média e €4,73 de mediana (2023, ICAD; anexo, «Comparação Preços»).
- A 14-15 g, o central fica entre as duas.
- A 12 g, fica acima das duas.
- Abaixo da mediana, só acima de ~15,3 g, enquanto há dívida (depois, acima de ~13,6 g).

O capítulo 8 conta ~€116 de IVA por membro e por ano (23% de €42/mês). Com o preço que cobre o custo, no central, são €93-101. É 13-20% menos, e o IVA das entregas do capítulo 8 (€0,5-1,9M) passa a €0,45 / 0,99 / 1,68M a 20 g (€0,42 / 0,91 / 1,55M a 14 g). Por coluna de custo, entre 14 e 20 g, o IVA por membro vai de €67 a €145. Depois da dívida, a €85: €0,38 / 0,83 / 1,42M.

Muda com ele o balanço fiscal. No central, a 20 g e enquanto há dívida, o operacional passa a +€0,0 / 1,2 / 3,0M e o só em caixa a −€0,7 / −0,1 / +0,6M. A 10 anos, só em caixa e com captura plena, o optimista passa de €0 a −€2M. O só em caixa do realista passa de €0,0 a −€0,1M (−€0,2M a 14 g). As contas são do script do `docs/base-custos-regulatorios.md`, só com o IVA por membro trocado:

| IVA por membro | Operacional | Só em caixa | 10 anos, plena, com poupanças | gradual, com poupanças | plena, só em caixa | gradual, só em caixa |
| :---- | :---- | :---- | :---- | :---- | :---- | :---- |
| €116 (hoje) | +0,11 / +1,34 / +3,25 | −0,59 / +0,04 / +0,85 | −4,2 / +4,9 / +19,6 | −8,4 / −3,6 / +4,4 | −9,8 / −5,5 / +0,4 | −11,6 / −9,4 / −6,4 |
| €101 (20 g) | +0,04 / +1,19 / +3,00 | −0,66 / −0,11 / +0,60 | −4,7 / +3,8 / +17,6 | −8,8 / −4,2 / +3,3 | −10,3 / −6,6 / −1,6 | −11,9 / −10,1 / −7,5 |
| €93 (14 g) | +0,00 / +1,11 / +2,87 | −0,70 / −0,19 / +0,47 | −5,0 / +3,1 / +16,5 | −8,9 / −4,6 / +2,7 | −10,6 / −7,3 / −2,7 | −12,1 / −10,4 / −8,1 |
| €85 (depois da dívida, 20 g) | −0,03 / +1,03 / +2,73 | −0,73 / −0,27 / +0,33 | −5,3 / +2,5 / +15,4 | −9,1 / −5,0 / +2,1 | −10,9 / −7,9 / −3,8 | −12,2 / −10,8 / −8,7 |
| €101 até 2035, €85 depois | (transição) | (transição) | −4,9 / +3,3 / +16,8 | −8,9 / −4,7 / +2,6 | −10,5 / −7,1 / −2,4 | −12,1 / −10,5 / −8,2 |
| €77 (depois da dívida, 14 g) | −0,07 / +0,96 / +2,60 | −0,77 / −0,34 / +0,20 | −5,6 / +1,9 / +14,4 | −9,2 / −5,3 / +1,5 | −11,2 / −8,5 / −4,8 | −12,4 / −11,2 / −9,3 |
| €93 até 2035, €77 depois | (transição) | (transição) | −5,2 / +2,7 / +15,7 | −9,1 / −5,0 / +2,0 | −10,8 / −7,7 / −3,5 | −12,3 / −10,9 / −8,8 |

Valores em €M por ano (operacional e caixa) e a 10 anos, nos cenários pessimista / realista / optimista do capítulo 8.

**Depois da dívida de cada clube**, sem a reserva na quota (ver abaixo) e a 20 g, o IVA por membro desce para ~€85. O operacional passa a −€0,03 / +1,03 / +2,73M e o só em caixa a −€0,73 / −0,27 / +0,33M: o pessimista fica em zero também com as poupanças (−€0,03M). A 14 g, o IVA desce para ~€77, e o só em caixa para −€0,77 / −0,34 / +0,20M. A dívida acaba no 4.º a 6.º ano de funcionamento, e a reserva enche no ano seguinte: com a primeira distribuição em 2031, a quota desce em 2035-2037, dentro da janela do balanço a 10 anos. Se a reserva continuasse a ser cobrada, iria para o ICAD (€24-40 mil por clube e por ano), e o balanço não a conta.

O balanço anual de regime permanente é o de €85, com o fundo de renovação («O que fica para os autores», 3), e é o que os capítulos levam. Sem o fundo, e lida a regra em caixa, há duas saídas. Ou a quota continua a cobrar a amortização, e esta vai para o ICAD (€0,27-0,56M por ano, que o balanço não conta), com o IVA nos €85. Ou a quota deixa de a cobrar, e o IVA desce para ~€76. Nos dois casos, o clube fica sem dinheiro para substituir o equipamento. Lida em contas, a primeira saída deixa a amortização no clube, mas nada a reserva para a substituição. Os números com €101 valem só enquanto cada clube paga a dívida e enche a reserva. A 10 anos, os capítulos levam a linha mista.

## O que isto faz ao €72

O capítulo 8 e o anexo usam €72/mês sem IVA como quota de referência: €30 de quota e €2,10/g × 20 g. A parte paga por grama é a base do IVA do capítulo 8. Antes, o €72 era o custo do clube central. Agora o central cobre o custo com €66,7 a 20 g enquanto paga a dívida, e €60,6 depois; menos com menos consumo.

| Quota | Crédito de arranque necessário (leitura principal) | Dívida paga no mês |
| :---- | :---- | :---- |
| Cada cenário cobra o seu custo (€55 / 67 / 91) | €43 / 98 / 198 mil | 38 / 48 / 61 |
| €30 + €2,10/g ao consumo de cada cenário (€61,5 / 72 / 93) | €2 / 74 / 189 mil | 16 / 32 / 52 |
| Antes (custos antigos, cada cenário cobra o seu) | €16 / 70 / 142 mil | 25 / 31 / 37 |

Manter o €72 não se aguenta, por duas razões:
- **Ao consumo observado não paga a dívida.** Com €2,10/g fixos e os custos centrais, a 14 g o clube precisa de ~€120 mil e só paga no mês 90. A 12 g não paga em dez anos (`a_consumo` no script).
- **Ao consumo de cada coluna, cobra acima do custo.** Os €30 + €2,10/g dão €10-33 mil por clube e por ano acima do custo nas três colunas. Acabada a dívida e cheia a reserva, o excedente sobe para €50-57 mil por clube e por ano, e iria para o ICAD: seria uma transferência dos membros para o Estado, que o capítulo 8 diz não haver («€0 impostos específicos»). A quota que cobre o custo faria o mesmo com a reserva de 10% depois de paga a dívida. Por isso a reserva só se cobra até ao tecto.

Por isso a quota de referência passa a ser **a que cobre o custo** (central: €63-67 entre 12 e 20 g enquanto há dívida; €57-61 depois), e o €72 sai do texto como preço da proposta.

## O que fica para os autores

1. **Os 2 Oficiais de Prevenção a tempo inteiro.** São €69-88 mil por ano com encargos, 20-26% do custo do clube. A lei alemã pede um, membro do clube, sem horas nem remuneração fixadas. As tarefas do capítulo 8 parecem caber em bem menos de dois postos. Com um só posto, o custo central desce ~€43 mil com a reserva, e a quota de equilíbrio para ~€58. Enquanto há dívida, a 13-14 g, é também o que devolve a vantagem de preço (€4,3-4,6 por grama, com os €30 de quota e o IVA); a 11-12 g, não chega (€4,9-5,3).
2. **Os gatilhos do regime por risco e a retirada de lotes** (ver «Conformidade e fixos»), que o capítulo 8 tem de escrever. Uma retirada pode levar até um mês de produção (~8 kg; ~€15 mil a devolver aos membros no central, sem IVA). Enquanto há dívida, a reserva está vazia: o regulamento tem de dizer se o lote retirado se repõe à custa do clube, dos membros ou de um seguro.
3. **A substituição do equipamento.** O anexo não diz se os «custos» da regra do excedente são em caixa ou em contas.
   - Em caixa, como no modelo, as regras não deixam pagá-la. A dívida não é de arranque. Depois da dívida, a reserva está no tecto (10% dos custos, €24-40 mil), e a amortização inteira (€12-18 mil por ano) vai para o ICAD.
   - Em contas, a amortização é custo e fica no clube. Paga o crédito da substituição como paga a dívida de arranque (`docs/base-financiamento-clubes.md`, ~74). Mas nenhuma regra a reserva para isso, e pode ir parar a despesa corrente.

   Proposta, que resolve as duas leituras: a amortização vai para um fundo de renovação à parte, fora do tecto da reserva, **e** a excepção da dívida alarga-se às substituições do equipamento. Lida a regra em caixa, o fundo sozinho não chega: o equipamento comprado à licença acaba no mês 54 da distribuição (com a vida de cinco anos de Caulkins), antes ou pouco depois de a dívida de arranque acabar (meses 38 / 48 / 61). Nessa altura o fundo tem €0-16 mil, contra €60-90 mil de equipamento. A primeira substituição paga-se com crédito, e a amortização da quota paga esse crédito. E não é só a primeira: a amortização junta exactamente um equipamento em cada ciclo de cinco anos, por isso o fundo chega a todas as substituições com os mesmos €0-16 mil, e cada uma pede um crédito de €44 / 67,5 / 90 mil. Em caixa, a excepção tem de valer para todas. Em contas, não faz falta, mas também não estorva. A segunda cai por volta de 2040, fora do balanço a 10 anos. Os números da nota para depois da dívida supõem as duas coisas.

## O que muda no texto

- **Anexo A:**
  - tabela de custos e as percentagens dos cabeçalhos das secções 1-4 (linhas ~195-256);
  - custo por membro (€702-1.018, €58-85);
  - exemplo da opção 2 (€344.000) e «Custos anuais: €344.000» (~313);
  - opção 3: «≈ €2,10/grama», «igual à quota necessária», o total de €72, €82 e €89;
  - comparação de preços (€1,95-5,66, €2,40-4,80) e o parágrafo da «vantagem competitiva»;
  - clubes de 200 e 500 membros (a 200, com 1,5 Oficiais, como no cap. 8:94: ~€277.700 no central, €116/mês);
  - «Quota necessária: €72» (~314) e a quota mensal necessária da tabela-resumo (€58,5-84,8, ~400);
  - membros para equilibrar (~325, a tabela por quota, com os números do script; ~399, a linha passa a «à quota que cobre o custo, 400 por definição; com €72, 294 / 367 / 539, acima do limite de 500 no desfavorável»);
  - caixa de arranque (pico, crédito, as duas leituras e os meses até pagar a dívida: ~339-345, ~402, ~519-528; em ~522, «Um crédito de €40.000 só chegaria no cenário favorável, e só se a infra-estrutura for amortização.» passa a «Um crédito de €40.000 não chega em nenhum cenário: no favorável faltam ~€3.000.», e «A leitura da infra-estrutura como amortização é a mais favorável: implica uma vida útil do equipamento abaixo de dois anos.» passa a «A infra-estrutura é a amortização do equipamento de arranque a cinco anos; os valores entre parênteses supõem que a amortização fica guardada para o substituir e não paga dívida.»).
- **A regra do preço e da reserva:** a opção 3 do Anexo A (~285) diz que, com a dívida paga e a reserva no tecto, o preço por grama deixa de cobrar a reserva; no Anexo A ~150 e ~243, no capítulo 8 ~284 e no Anexo D ~378, «reserva operacional 10%» passa a «reserva operacional acumulada até 10% dos custos anuais».
  - Se os autores aceitarem a proposta de «O que fica para os autores», 3, entram nos mesmos sítios o fundo de renovação, fora do tecto da reserva, e a excepção da dívida alargada à substituição do equipamento (Anexo A ~151).
  - Se não a aceitarem, os capítulos levam uma das duas saídas sem o fundo («Preço por grama e IVA», último parágrafo), e o balanço muda com ela.
- **Capítulo 8:**
  - testes (~395-405: «cada lote», €150-300/lote, €18-43 mil, 10-12 lotes por mês);
  - o IVA das entregas e todos os balanços que o somam (~649-671 e ~701-1032: tabelas por cenário, 10 anos, ROI, conclusões, e o «−€0,6M» do pessimista com custos altos);
  - o preço por grama (~1131, ~1153).
- **Capítulo 15 (Anexo C):** preço por grama (~146, ~180).
- **Balanço fiscal noutros capítulos:** sumário executivo (TL;DR, l.5, e ~128), capítulo 4 (~147-149, incluindo o IVA com quotas tributadas), capítulo 5 (~147), capítulo 10 (~150), Anexo D (~568-570), capítulo 12 (~26).
- **`docs/base-custos-repressao.md`:** o IVA das entregas e o balanço (~10, ~110, ~151).
- **Diagrama `balanco-fiscal`:** a fonte `assets/diagrams/balanco-fiscal.mmd` (IVA e balanço) e a imagem `.png`.
- **`docs/base-financiamento-clubes.md`:** as duas leituras (~22-25): a A deixa de implicar uma vida abaixo de dois anos e passa a ser a principal; o crédito de €40 mil, que deixa de chegar no favorável (~12, ~64); o resumo (pico, meses até pagar e crédito sem subsídio: ~11, ~13, ~17), os pressupostos, a caixa e a sensibilidade (~68), a reserva e o seu tecto (~74: €24-40 mil, 10% dos custos sem a reserva; e «a amortização da infra-estrutura é custo e fica no clube» passa a dizer que isso só vale com os custos lidos em contas, e remete para o fundo de renovação), o €72, o ponto de equilíbrio (~16, ~80-96, ~114), os juros e a metade dos fundadores (~102, ~106) e «Não mudam: o custo anual».
- **`docs/base-custos-regulatorios.md`:** testes e rastreabilidade por clube (~21, ~48); o IVA e o balanço (~10-14, ~99, ~103, as tabelas de balanço e de 10 anos, ~134), com o script no fim da nota.
- **`docs/registo-afirmacoes.md`.**

Os valores novos saem de `python3 docs/base-financiamento-clubes.py`, salvo os que pedem o módulo importado (o clube a 14 g, o €2,10/g a 12-14 g, os números de depois da dívida, a metade dos fundadores e os juros) e dois que o script dá de outra maneira: o clube de 200 membros (o script mantém 2 Oficiais; com 1,5, ~€277.700, €116/mês) e a sensibilidade de 340 membros (o script mantém a quota de 400; com a que cobre o custo a 340, €76,9/mês, crédito de €83 mil, pago no mês 44).

## Limites

- Não se acharam:
  - preços de laboratórios portugueses e da Eurofins;
  - um preço para a Salmonella;
  - o prémio do seguro de produto e de instalações;
  - honorários de um ROC;
  - rendas de unidades pequenas;
  - o prémio do contrato de electricidade 100% renovável;
  - um salário de anúncio de canábis medicinal em Portugal.
- Os dólares de 2013 do BOTEC não foram actualizados.
- **IVA.** O clube cobra IVA na parte paga por grama, por isso só deduz o IVA dos seus custos nessa proporção. A parte não dedutível fica de fora, como nas outras notas, salvo a electricidade do desfavorável. Na electricidade e nas análises soma ~€3-5 mil por ano. Nos outros custos tributados soma ~€3 mil, e no equipamento de arranque ~€6-9 mil, de uma vez. Um laboratório alemão cobra 19% e um português 23%.
- As medições de energia são de 9 instalações no Colorado.
