"""Números-chave do balanço e dos custos: mesmo valor em todos os sítios.

Cada entrada de NUMEROS_CHAVE tem o valor canónico (string exacta como está no
texto, formato português) e a lista de sítios onde deve aparecer, como
(ficheiro, frase): a frase basta conter o valor. Um número só entra na lista se
aparece em ≥2 ficheiros (chapters/ + docs/base-*.md). Normalizam-se espaços
não-separáveis e aspas curvas antes de procurar.
"""
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent


def normaliza(texto):
    texto = texto.replace("\xa0", " ")
    for aberta, direita in (("\u201c", '"'), ("\u201d", '"'), ("\u2018", "'"), ("\u2019", "'")):
        texto = texto.replace(aberta, direita)
    return texto


_FICHEIROS = sorted((RAIZ / "chapters").glob("*.md")) + sorted(
    (RAIZ / "docs").glob("base-*.md")
)
TEXTO = {f.relative_to(RAIZ).as_posix(): normaliza(f.read_text(encoding="utf-8")) for f in _FICHEIROS}

# valor canónico -> sítios onde deve aparecer (ficheiro, frase)
NUMEROS_CHAVE = [
    # base c: o que a captura pelos clubes pode tirar ao enforcement (central)
    ("€13,6M", [
        ("chapters/04-ciencia.md", "(valor central €13,6M)"),
        ("chapters/08-pilar-recreativa.md", "€2-48M/ano, valor central **~€13,6M/ano**"),
        ("chapters/16-anexo-d-argumentacao.md", "€2-48M (valor central €13,6M)"),
    ]),
    # base c: intervalo do mesmo
    ("€2-48M", [
        ("chapters/04-ciencia.md", "€2-48M/ano (valor central €13,6M)"),
        ("chapters/08-pilar-recreativa.md", "€2-48M/ano, valor central **~€13,6M/ano**"),
        ("chapters/16-anexo-d-argumentacao.md", "€2-48M (valor central €13,6M)"),
        ("docs/base-custos-repressao.md", "€2-48M/ano, central €13,6M"),
    ]),
    # base b: gasto actual com enforcement (intervalo e central)
    ("€30-98M", [
        ("chapters/04-ciencia.md", "€30-98M/ano (valor central ~€56M/ano)"),
        ("chapters/08-pilar-recreativa.md", "(base b, €30-98M/ano)"),
        ("chapters/16-anexo-d-argumentacao.md", "€30-98M/ano (valor central ~€56M)"),
    ]),
    ("~€56M", [
        ("chapters/04-ciencia.md", "€30-98M/ano (valor central ~€56M/ano)"),
        ("chapters/08-pilar-recreativa.md", "€30-98M/ano, central ~€56M"),
        ("chapters/16-anexo-d-argumentacao.md", "€30-98M/ano (valor central ~€56M)"),
    ]),
    # custos regulatórios: intervalo e central
    ("€0,7-1,9M", [
        ("chapters/01-sumario-executivo.md", "(~€1,2M/ano; €0,7-1,9M/ano, estimativa"),
        ("chapters/08-pilar-recreativa.md", "+€0,7-1,9M (central ~€1,2M)"),
        ("docs/base-custos-regulatorios.md", "€0,7-1,9M/ano, central ~€1,2M"),
    ]),
    ("~€1,2M", [
        ("chapters/01-sumario-executivo.md", "(~€1,2M/ano; €0,7-1,9M/ano, estimativa"),
        ("chapters/08-pilar-recreativa.md", "+€0,7-1,9M (central ~€1,2M)"),
        ("docs/base-custos-regulatorios.md", "€0,7-1,9M/ano, central ~€1,2M"),
    ]),
    # IVA das entregas aos membros
    ("€0,4-1,4M", [
        ("chapters/01-sumario-executivo.md", "o IVA das entregas (€0,4-1,4M/ano; se a AT"),
        ("chapters/08-pilar-recreativa.md", "o IVA das entregas aos membros (€0,4-1,4M/ano)"),
    ]),
    # poupanças de enforcement (intervalo)
    ("€0,7-2,4M", [
        ("chapters/01-sumario-executivo.md", "as poupanças de enforcement (€0,7-2,4M/ano)"),
        ("chapters/08-pilar-recreativa.md", "custo evitado, não é caixa) | -€0,7-2,4M |"),
    ]),
    # balanço operacional Fase 2 e o mesmo só em caixa
    ("0,0 a +€2,7M", [
        ("chapters/01-sumario-executivo.md", "balanço operacional de 0,0 a +€2,7M/ano com as poupanças de enforcement (só em caixa, de −€0,7 a +€0,3M/ano)"),
        ("chapters/08-pilar-recreativa.md", "0,0 a +€2,7M/ano (só em caixa, de −€0,7 a +€0,3M/ano)"),
        ("chapters/12-conclusao.md", "vai de 0,0 a +€2,7M/ano (só em caixa, de −€0,7 a +€0,3M/ano)"),
    ]),
    ("−€0,7 a +€0,3M", [
        ("chapters/01-sumario-executivo.md", "balanço operacional de 0,0 a +€2,7M/ano com as poupanças de enforcement (só em caixa, de −€0,7 a +€0,3M/ano)"),
        ("chapters/08-pilar-recreativa.md", "0,0 a +€2,7M/ano (só em caixa, de −€0,7 a +€0,3M/ano)"),
        ("chapters/12-conclusao.md", "vai de 0,0 a +€2,7M/ano (só em caixa, de −€0,7 a +€0,3M/ano)"),
    ]),
    # consumidores de cannabis no último ano (denominador da captura)
    ("~180.000", [
        ("chapters/04-ciencia.md", "dos ~180.000 consumidores no último ano"),
        ("chapters/08-pilar-recreativa.md", "e ~180.000 consumidores no último ano em Portugal"),
        ("chapters/13-anexo-a-clubes.md", "~180.000 pessoas de 15-74 anos consumiram cannabis no último ano"),
        ("docs/base-dotacao-prevencao.md", "em ~180.000 consumidores no último ano (cap. 8"),
    ]),
    # dotação de prevenção e tratamento: central e intervalo
    ("~€5M", [
        ("chapters/01-sumario-executivo.md", "(~€5M/ano, €2-11M)"),
        ("chapters/08-pilar-recreativa.md", "Propõe-se **~€5M/ano** (entre €2M e €11M"),
        ("docs/base-custos-regulatorios.md", "~€5M/ano (€2-11M), paga pelo Orçamento do Estado"),
    ]),
    ("€2-11M", [
        ("chapters/01-sumario-executivo.md", "(~€5M/ano, €2-11M)"),
        ("chapters/08-pilar-recreativa.md", "| **Dotação prevenção** | +~€5M (€2-11M) |"),
        ("docs/base-custos-regulatorios.md", "~€5M/ano (€2-11M), paga pelo Orçamento do Estado"),
    ]),
    # escala: clubes previstos na primeira vaga
    ("46 clubes", [
        ("chapters/05-modelos-internacionais.md", "46 clubes previstos na primeira vaga"),
        ("chapters/06-principios-orientadores.md", "a capacidade directa dos 46 clubes limita-se a 12,8%"),
        ("chapters/08-pilar-recreativa.md", "a dos 46 clubes é 23.000 / 180.000"),
        ("chapters/13-anexo-a-clubes.md", "46 clubes previstos (projecção); só 18 / 28 / 37 operam"),
    ]),
    # quota mensal por membro (central e favorável)
    ("€66,7", [
        ("chapters/08-pilar-recreativa.md", "€66,7/mês (€30 de quota e ~€1,84/g)"),
        ("chapters/13-anexo-a-clubes.md", "€66,7/mês/membro (central; €54,7-90,9)"),
        ("docs/base-custos-clube.md", "€30 + ~€1,84/g × 20 g ≈ €66,7 sem IVA"),
        ("docs/base-financiamento-clubes.md", "| 400 | €54,7 | €66,7 | €90,9 |"),
    ]),
    ("€54,7", [
        ("chapters/13-anexo-a-clubes.md", "€66,7/mês/membro (central; €54,7-90,9)"),
        ("docs/base-financiamento-clubes.md", "| 400 | €54,7 | €66,7 | €90,9 |"),
    ]),
    # validade da licença
    ("7 anos", [
        ("chapters/11-cronograma.md", "até ao fim do seu prazo (7 anos, Anexo A)"),
        ("chapters/13-anexo-a-clubes.md", "Licença válida por 7 anos, renovável"),
    ]),
    # energia por cenário (favorável / central / desfavorável)
    ("€17.951", [
        ("chapters/13-anexo-a-clubes.md", "| **Energia** | €17.951 / €23.935 / €60.192 |"),
        ("docs/base-custos-clube.md", "× €0,171 = €17.951"),
    ]),
    ("€23.935", [
        ("chapters/13-anexo-a-clubes.md", "| **Energia** | €17.951 / €23.935 / €60.192 |"),
        ("docs/base-custos-clube.md", "× €0,171 = €23.935"),
    ]),
    ("€60.192", [
        ("chapters/13-anexo-a-clubes.md", "| **Energia** | €17.951 / €23.935 / €60.192 |"),
        ("docs/base-custos-clube.md", "× €0,209 = €60.192"),
    ]),
    # captura directa máxima dos clubes (23.000/180.000)
    ("12,8%", [("chapters/08-pilar-recreativa.md", "a captura directa máxima dos clubes é 12,8%")]),
    # prazo da dívida de arranque, em meses desde a primeira distribuição
    ("38-88", [("chapters/11-cronograma.md", "A dívida paga-se em 38-88 meses contados da primeira distribuição")]),
]


class NumerosChaveTest(unittest.TestCase):
    def test_sitios_conteem_o_valor(self):
        for valor, sitios in NUMEROS_CHAVE:
            with self.subTest(valor=valor):
                for ficheiro, frase in sitios:
                    self.assertIn(valor, normaliza(frase), f"frase sem o valor: {ficheiro}: {frase}")
                    self.assertIn(normaliza(frase), TEXTO[ficheiro], f"frase não está em {ficheiro}")
                print(f"{valor}: {', '.join(f for f, _ in sitios)}")

    def test_valor_em_pelo_menos_dois_ficheiros(self):
        for valor, _ in NUMEROS_CHAVE:
            with self.subTest(valor=valor):
                onde = [f for f, texto in TEXTO.items() if valor in texto]
                self.assertGreaterEqual(len(onde), 2, f"{valor} aparece só em {onde}")


if __name__ == "__main__":
    unittest.main()
