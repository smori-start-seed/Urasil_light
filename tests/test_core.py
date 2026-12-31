import json
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

from core.erfahrung import Erfahrung
from core.identity import Identity
from core.ininity import Ininity
from core.interpretation import Interpretation
from core.mandate import Mandate
from core.rueckmeldung import Rueckmeldung
from core.seed import Seed
from core.session_manager import SessionManager
from core.silky_edge import SilkyEdge
from core.zyklus import Zyklus


class ZyklusTests(unittest.TestCase):
    def test_fortschritt_und_speichern(self):
        identitaet = {"zyklus": {"sonne": 11, "mond": 11, "tag": 29}}
        zyklus = Zyklus(identitaet)
        zyklus.fortschritt()
        self.assertEqual(zyklus.als_dict(), {"sonne": 0, "mond": 0, "tag": 0})
        zyklus.speichern(identitaet)
        self.assertEqual(identitaet["zyklus"], zyklus.als_dict())

    def test_matrix(self):
        faelle = [
            (0, 0, 0, "klarheit", "neutral", "fokus"),
            (3, 4, 10, "kreativ", "warm", "variation"),
            (6, 8, 20, "resonanz", "intuitiv", "synthese"),
            (9, 0, 0, "tiefe", "neutral", "fokus"),
        ]
        for sonne, mond, tag, grund, stimmung, fokus in faelle:
            with self.subTest(sonne=sonne, mond=mond, tag=tag):
                zyklus = Zyklus({"zyklus": {"sonne": sonne, "mond": mond, "tag": tag}})
                self.assertEqual(
                    zyklus.matrix(),
                    {"grundmodus": grund, "stimmung": stimmung, "fokus": fokus},
                )

    def test_jetzt_iso(self):
        self.assertIsInstance(Zyklus({}).jetzt_iso(), str)


class InterpretationTests(unittest.TestCase):
    def make_interpretation(self, grundmodus):
        zyklus = SimpleNamespace(matrix=lambda: {"grundmodus": grundmodus})
        return Interpretation(SimpleNamespace(data={}), zyklus)

    def test_modi(self):
        faelle = [
            ("klarheit", "Text"),
            ("kreativ", "Kreativer Impuls: Text"),
            ("resonanz", "Gefühl dahinter: Text"),
            ("tiefe", "Tiefer Gedanke: Text"),
        ]
        for grundmodus, erwartet in faelle:
            with self.subTest(grundmodus=grundmodus):
                self.assertEqual(
                    self.make_interpretation(grundmodus).verarbeite(" Text "),
                    erwartet,
                )


class SeedTests(unittest.TestCase):
    def make_seed(self, fokus, korrektur="ok"):
        identitaet = SimpleNamespace(data={"letzte_korrektur": korrektur})
        zyklus = SimpleNamespace(matrix=lambda: {"fokus": fokus})
        with patch("core.seed.Mandate._lade_gold", return_value=[]):
            return Seed(identitaet, zyklus)

    def test_fokus_variation_synthese(self):
        self.assertEqual(self.make_seed("fokus").generiere("Bedeutung"), "Direkt: Bedeutung")
        self.assertEqual(
            self.make_seed("variation").generiere("Bedeutung"),
            "Alternative Sicht: Bedeutung",
        )
        self.assertEqual(
            self.make_seed("synthese").generiere("Bedeutung"),
            "Zusammenhang: Bedeutung",
        )

    def test_korrektur(self):
        self.assertEqual(
            self.make_seed("fokus", "gold").generiere("Bedeutung"),
            "Klarer: Direkt: Bedeutung",
        )


class SilkyEdgeTests(unittest.TestCase):
    def make_edge(self, stimmung):
        zyklus = SimpleNamespace(matrix=lambda: {"stimmung": stimmung})
        return SilkyEdge(SimpleNamespace(data={}), zyklus)

    def test_stimmung(self):
        self.assertEqual(self.make_edge("neutral").veredeln("Text", "Bedeutung"), "Text")
        self.assertEqual(
            self.make_edge("warm").veredeln("Text", "Bedeutung"),
            "Text — ich spüre da etwas Warmes.",
        )
        self.assertEqual(
            self.make_edge("intuitiv").veredeln("Text", "Bedeutung"),
            "Text — intuitiv betrachtet…",
        )


class ErfahrungTests(unittest.TestCase):
    def test_speichern_nur_reif(self):
        identitaet = SimpleNamespace(data={"erfahrung": []})
        erfahrung = Erfahrung(identitaet, SimpleNamespace())
        with patch.object(erfahrung.ininity, "ist_reif", return_value=True):
            erfahrung.speichern("reif")
        self.assertEqual(identitaet.data["erfahrung"], ["reif"])
        with patch.object(erfahrung.ininity, "ist_reif", return_value=False):
            erfahrung.speichern("unreif")
        self.assertEqual(identitaet.data["erfahrung"], ["reif"])


class RueckmeldungTests(unittest.TestCase):
    def make_rueckmeldung(self, passt):
        identitaet = SimpleNamespace(data={"reflexion": []})
        zyklus = SimpleNamespace(als_dict=lambda: {"sonne": 1, "mond": 1, "tag": 1})
        with patch("core.rueckmeldung.Mandate._lade_gold", return_value=[]):
            rueckmeldung = Rueckmeldung(identitaet, zyklus)
        with patch.object(rueckmeldung.mandate, "passt", return_value=passt):
            rueckmeldung.verarbeite("Antwort")
        return identitaet

    def test_gold_ok(self):
        identitaet = self.make_rueckmeldung(True)
        self.assertEqual(identitaet.data["letzte_korrektur"], "ok")
        self.assertTrue(identitaet.data["reflexion"][0]["gold_ok"])

    def test_nicht_gold(self):
        identitaet = self.make_rueckmeldung(False)
        self.assertEqual(identitaet.data["letzte_korrektur"], "gold")
        self.assertFalse(identitaet.data["reflexion"][0]["gold_ok"])


class IdentityTests(unittest.TestCase):
    def test_load_baseline_und_save(self):
        with tempfile.TemporaryDirectory() as tmp, patch("core.identity.DATA_PATH", tmp):
            Path(tmp, "baseline_identity.json").write_text(
                json.dumps({"zyklus": {"sonne": 1}, "erfahrung": []}),
                encoding="utf-8",
            )
            identitaet = Identity.load()
            self.assertEqual(identitaet.data["zyklus"]["sonne"], 1)
            Identity.save({"zyklus": {"sonne": 2}})
            self.assertEqual(
                json.loads(Path(tmp, "identity.json").read_text(encoding="utf-8")),
                {"zyklus": {"sonne": 2}},
            )
            self.assertEqual(Identity.load().data["zyklus"]["sonne"], 2)


class MandateTests(unittest.TestCase):
    def test_ideal_und_passt(self):
        with patch("core.mandate.Mandate._lade_gold", return_value=["Klarheit", "Harmonie"]):
            mandate = Mandate(SimpleNamespace())
        self.assertEqual(mandate.ideal(), ["Klarheit", "Harmonie"])
        self.assertTrue(mandate.passt("Das ist Klarheit"))
        self.assertFalse(mandate.passt("unrelated"))


class IninityTests(unittest.TestCase):
    def test_ist_reif(self):
        with patch("core.ininity.Ininity._lade_kriterien", return_value=["klar", "reif"]):
            ininity = Ininity()
        self.assertTrue(ininity.ist_reif("Das ist reif"))
        self.assertFalse(ininity.ist_reif("vage"))


class SessionManagerTests(unittest.TestCase):
    def test_start_und_end(self):
        identitaet = SimpleNamespace(data={})
        session = SessionManager(identitaet)
        session.start()
        self.assertTrue(identitaet.data["session_active"])
        session.end()
        self.assertFalse(identitaet.data["session_active"])


if __name__ == "__main__":
    unittest.main()
