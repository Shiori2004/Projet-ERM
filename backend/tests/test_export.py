import json

from export_statique import PAR_PERIMETRE, exporter
from erm.perimetres import PERIMETRES


def test_export_statique_complet(tmp_path):
    nombre = exporter(tmp_path)
    attendu = 2 + sum(len(PAR_PERIMETRE) + len(p.registre) for p in PERIMETRES.values())
    assert nombre == attendu
    perimetres = json.loads((tmp_path / "perimetres.json").read_text(encoding="utf-8"))
    assert {p["id"] for p in perimetres["perimetres"]} == set(PERIMETRES)
    for pid, p in PERIMETRES.items():
        code = p.registre[0]["code"]
        fiche = json.loads((tmp_path / pid / "risques" / f"{code}.json").read_text(encoding="utf-8"))
        assert fiche["code"] == code
        assert (tmp_path / pid / "cartes" / "nette.json").exists()
