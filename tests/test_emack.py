import unittest

import emack_pulse as pulse


class EmackTests(unittest.TestCase):
    def test_mood(self):
        self.assertEqual(pulse.mood(0.5, 0.5, 0.5, 0.01, 0.0), "balanciert")
        self.assertEqual(pulse.mood(0.5, 0.6, 0.5, 0.01, 0.02), "neugierig")
        self.assertEqual(pulse.mood(0.1, 0.9, 0.1, 0.01, 0.0), "chaotisch")

    def test_resonance(self):
        self.assertEqual(pulse.resonance(0.5, 0.5, 0.5, 0.0, 0.0), 1)
        self.assertEqual(pulse.resonance(0.5, 0.5, 0.5, 0.1, 0.0), 2)
        self.assertEqual(pulse.resonance(0.5, 0.5, 0.5, 0.0, 0.05), 4)

    def test_bar(self):
        self.assertEqual(pulse.bar(0.5, 4), "██░░")
        self.assertEqual(pulse.bar(1.0, 4), "████")
        self.assertEqual(pulse.bar(0.0, 4), "░░░░")

    def test_trend_symbol(self):
        self.assertEqual(pulse.trend_symbol(0.01), "↑")
        self.assertEqual(pulse.trend_symbol(-0.01), "↓")
        self.assertEqual(pulse.trend_symbol(0.0), "→")

    def test_speak(self):
        self.assertEqual(pulse.speak("harmonize", 0.0), "Harmonie vertieft.")
        self.assertEqual(pulse.speak("explore", -0.1), "Exploration war riskant.")
        self.assertEqual(pulse.speak("stabilize", 0.1), "Stabilität trägt.")
        self.assertEqual(pulse.speak("unbekannt", 0.0), "")

    def test_echo(self):
        self.assertEqual(
            pulse.echo(0.5, 0.5, 0.5, 0.01, 0.0, "balanciert"),
            "Ich finde Stabilität.",
        )
        self.assertEqual(
            pulse.echo(0.5, 0.5, 0.5, 0.01, 0.02, "unbekannt"),
            "Ich wachse in Harmonie.",
        )

    def test_agent_b_react_clamping(self):
        af, pf, rf = pulse.agent_b_react("balanciert", "", 2.0, -1.0, 0.5)
        self.assertEqual((af, pf, rf), (1.0, 0.0, 0.5))


if __name__ == "__main__":
    unittest.main()
