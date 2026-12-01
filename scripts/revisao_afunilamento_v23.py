"""Afunilamento da revisão sistemática, versão 2.3 do protocolo (01/12/2026).

Parte da versão 2.1 (scripts/revisao_afunilamento_v21.py) e restringe o escopo às
duas questões ligadas diretamente à hipótese do TCC:

- QR3 do protocolo (QR1 no texto): confronto entre o declarado e o detectado, string S3;
- QR4 do protocolo (QR2 no texto): aplicativos de governo, strings S4a e S4b.

Saem a QR2 do protocolo (prevalência de rastreadores, string S2), que dá só o contexto,
e a QR5 (Brasil, LGPD e transferência internacional: S5a, S5b, SOL3 e BDTD2), cuja
discussão se apoia na própria lei, nos guias da ANPD e nos estudos brasileiros citados
diretamente no TCC. A S1 já tinha saído na versão 2.1.

As buscas não são refeitas: a restrição vale para os registros já selecionados na
triagem por título e resumo (F1). Um registro selecionado (I ou T) continua no escopo se
foi recuperado por pelo menos uma das strings S3, S4a ou S4b; os demais saem, com o motivo.
As exclusões da F1 e as revisões reservadas para a bola de neve não mudam.

Uso:  python scripts/revisao_afunilamento_v23.py
Saída: dados/revisao/afunilamento_v23_20261201.csv (os 312 triados, com a coluna
       escopo_v23 nos selecionados), dados/revisao/afunilamento_v23_20261201_removidos.csv
       (selecionados que saem do escopo, com o motivo) e as contagens do fluxograma.
"""
import collections
import csv
import re
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
ENTRADA = RAIZ / "dados" / "revisao" / "afunilamento_v21_20261126.csv"
SAIDA = RAIZ / "dados" / "revisao" / "afunilamento_v23_20261201.csv"
REMOVIDOS = RAIZ / "dados" / "revisao" / "afunilamento_v23_20261201_removidos.csv"
NO_ESCOPO = {"S3", "S4a", "S4b"}


def strings(registro):
    return set(re.findall(r"(S\d+[a-z]?|BDTD\d*|SOL\d*)", registro["buscas"]))


def main():
    with open(ENTRADA, encoding="utf-8-sig", newline="") as f:
        linhas = list(csv.DictReader(f, delimiter=";"))
    campos = list(linhas[0].keys()) + ["escopo_v23"]
    removidos = []
    for r in linhas:
        if r["decisao_f1"].strip() in ("I", "T"):
            dentro = bool(strings(r) & NO_ESCOPO)
            r["escopo_v23"] = "sim" if dentro else "não"
            if not dentro:
                removidos.append({**r, "motivo_v23": "recuperado só por strings de questões retiradas: "
                                  + ", ".join(sorted(strings(r)))})
        else:
            r["escopo_v23"] = ""
    with open(SAIDA, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=campos, delimiter=";")
        w.writeheader()
        w.writerows(linhas)
    with open(REMOVIDOS, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=campos + ["motivo_v23"], delimiter=";")
        w.writeheader()
        w.writerows(removidos)

    sel = [r for r in linhas if r["decisao_f1"].strip() in ("I", "T")]
    dentro = [r for r in sel if r["escopo_v23"] == "sim"]
    f1 = collections.Counter(r["decisao_f1"].strip() for r in linhas)
    c_dentro = collections.Counter(r["decisao_f1"].strip() for r in dentro)
    c_fora = collections.Counter(r["decisao_f1"].strip() for r in removidos)
    print(f"Triados: {len(linhas)}; excluídos na F1: {f1['E']}; revisões para a bola de neve: {f1['R']}")
    print(f"Selecionados na F1: {len(sel)} ({f1['I']} I, {f1['T']} T)")
    print(f"Fora do escopo da 2.3: {len(removidos)} ({c_fora['I']} I, {c_fora['T']} T)")
    print(f"No escopo da 2.3: {len(dentro)} ({c_dentro['I']} I, {c_dentro['T']} T)")


if __name__ == "__main__":
    main()
