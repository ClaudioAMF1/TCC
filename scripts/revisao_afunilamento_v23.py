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
triagem por título e resumo (F1), em dois passos:

1. Continua no escopo o registro selecionado (I ou T) recuperado por pelo menos uma das
   strings S3, S4a ou S4b.
2. Como a origem da busca, sozinha, não garante que um registro seja irrelevante, os
   recuperados só pelas strings das questões retiradas foram conferidos pelo título e pelo
   resumo, com a definição das duas questões mantidas: QR4, o estudo examina aplicativos
   publicados por governos, inclusive os da COVID-19; QR3, o estudo confronta o que o
   aplicativo faz (código, manifesto ou tráfego) com a política de privacidade ou os
   rótulos da loja. Os que atendem a uma delas voltam ao escopo (CONFERIDOS, abaixo, com o
   motivo); os demais saem. Fora dos aplicativos de governo, estudos que analisam só
   documentos, só o consentimento ou só a prevalência de rastreadores ficam fora.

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

# Passo 2: registros recuperados só por strings das questões retiradas que, pelo título e
# pelo resumo, atendem a uma das questões mantidas (conferência de 01/12/2026)
CONFERIDOS = {
    "R0193": "QR4: revisão de 70 aplicativos de rastreamento de contatos da COVID-19",
    "R0668": "QR4: aplicativo oficial NZ COVID Tracer (Nova Zelândia)",
    "R0676": "QR4: aplicativos nacionais de rastreamento de contatos emitidos por governos",
    "R0681": "QR4: crítica dos aplicativos de rastreamento de contatos adotados em escala nacional",
    "R0699": "QR4: discurso político sobre o aplicativo nacional de rastreamento de contatos da França",
    "R0743": "QR4: aplicativo oficial Monitora Covid-19 (Brasil)",
    "R1239": "QR4: aplicativo oficial Conecte SUS (Brasil), termos, política e coleta de dados",
    "R0383": "QR3: análise estática do código confrontada com as políticas de privacidade",
    "R0337": "QR3: dados coletados pelas bibliotecas de análise de uso confrontados com as políticas dos aplicativos",
    "R0705": "QR3: manifesto e compartilhamento com terceiros confrontados com políticas e Segurança dos dados",
}


def strings(registro):
    return set(re.findall(r"(S\d+[a-z]?|BDTD\d*|SOL\d*)", registro["buscas"]))


def main():
    with open(ENTRADA, encoding="utf-8-sig", newline="") as f:
        linhas = list(csv.DictReader(f, delimiter=";"))
    campos = list(linhas[0].keys()) + ["escopo_v23", "motivo_v23"]
    removidos = []
    for r in linhas:
        r["motivo_v23"] = ""
        if r["decisao_f1"].strip() in ("I", "T"):
            if strings(r) & NO_ESCOPO:
                r["escopo_v23"] = "sim"
                r["motivo_v23"] = "recuperado por S3, S4a ou S4b"
            elif r["id"] in CONFERIDOS:
                r["escopo_v23"] = "sim"
                r["motivo_v23"] = "conferido pelo título e pelo resumo; " + CONFERIDOS[r["id"]]
            else:
                r["escopo_v23"] = "não"
                r["motivo_v23"] = ("recuperado só por strings de questões retiradas ("
                                   + ", ".join(sorted(strings(r)))
                                   + ") e, pelo título e pelo resumo, fora das duas questões mantidas")
                removidos.append(dict(r))
        else:
            r["escopo_v23"] = ""
    assert set(CONFERIDOS) <= {r["id"] for r in linhas}, "id conferido ausente da planilha"
    with open(SAIDA, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=campos, delimiter=";")
        w.writeheader()
        w.writerows(linhas)
    with open(REMOVIDOS, "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=campos, delimiter=";")
        w.writeheader()
        w.writerows(removidos)

    sel = [r for r in linhas if r["decisao_f1"].strip() in ("I", "T")]
    dentro = [r for r in sel if r["escopo_v23"] == "sim"]
    f1 = collections.Counter(r["decisao_f1"].strip() for r in linhas)
    c_dentro = collections.Counter(r["decisao_f1"].strip() for r in dentro)
    c_fora = collections.Counter(r["decisao_f1"].strip() for r in removidos)
    print(f"Triados: {len(linhas)}; excluídos na F1: {f1['E']}; revisões para a bola de neve: {f1['R']}")
    print(f"Selecionados na F1: {len(sel)} ({f1['I']} I, {f1['T']} T)")
    c_conf = collections.Counter(r["decisao_f1"].strip() for r in dentro if r["id"] in CONFERIDOS)
    print(f"Voltaram na conferência pelo conteúdo: {sum(c_conf.values())} ({c_conf['I']} I, {c_conf['T']} T)")
    print(f"Fora do escopo da 2.3: {len(removidos)} ({c_fora['I']} I, {c_fora['T']} T)")
    print(f"No escopo da 2.3: {len(dentro)} ({c_dentro['I']} I, {c_dentro['T']} T)")


if __name__ == "__main__":
    main()
