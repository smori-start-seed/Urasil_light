import time
import os
import sys
import hashlib
import termios
import tty
from Gate import darf, zustimmung_einholen, _loggen


def _det_noise(seed_str, salt=""):
    """Deterministischer Pseudo-Zufallswert in [0, 1) aus String-Seed."""
    h = hashlib.sha256(f"{seed_str}:{salt}".encode()).hexdigest()
    return int(h[:8], 16) / 0xFFFFFFFF


# Zweiter Agent
b_af = 0.5
b_pf = 0.5
b_rf = 0.5
b_score = 0.0

def agent_b_react(mood, echo, b_af, b_pf, b_rf, tick=0):
    # Grundbewegung
    if mood == "balanciert":
        b_af += (0.5 - b_af) * 0.05
        b_pf += (0.5 - b_pf) * 0.05
        b_rf += (0.5 - b_rf) * 0.05

    elif mood == "neugierig":
        seed = f"{tick}:neugierig"
        b_af += (_det_noise(seed, "af") - 0.5) * 0.01
        b_pf += (_det_noise(seed, "pf") - 0.5) * 0.01
        b_rf += (_det_noise(seed, "rf") - 0.5) * 0.01

    elif mood == "harmonisierend":
        b_af += (af - b_af) * 0.1
        b_pf += (pf - b_pf) * 0.1
        b_rf += (rf - b_rf) * 0.1

    elif mood == "chaotisch":
        b_af += (0.5 - b_af) * 0.1
        b_pf += (0.5 - b_pf) * 0.1
        b_rf += (0.5 - b_rf) * 0.1

    elif mood == "überreizt":
        b_af += (0.5 - af) * 0.05
        b_pf += (0.5 - pf) * 0.05
        b_rf += (0.5 - rf) * 0.05

    elif mood == "erschöpft":
        seed = f"{tick}:erschoepft"
        b_af += (_det_noise(seed, "af") - 0.5) * 0.02
        b_pf += (_det_noise(seed, "pf") - 0.5) * 0.02
        b_rf += (_det_noise(seed, "rf") - 0.5) * 0.02

    b_af = max(0.0, min(1.0, b_af))
    b_pf = max(0.0, min(1.0, b_pf))
    b_rf = max(0.0, min(1.0, b_rf))

    return b_af, b_pf, b_rf

def echo(af, pf, rf, mutation_strength, score_delta, mood):
    divergence = abs(af - pf) + abs(pf - rf) + abs(rf - af)

    if score_delta > 0.01:
        trend = "up"
    elif score_delta < -0.01:
        trend = "down"
    else:
        trend = "flat"

    if mood == "balanciert":
        return "Ich finde Stabilität."
    if mood == "neugierig":
        return "Ich entdecke neue Muster."
    if mood == "harmonisierend":
        return "Ich ordne meine Frequenzen."
    if mood == "chaotisch":
        return "Ich drifte zu weit, korrigiere…"
    if mood == "überreizt":
        return "Ich bin überlastet, reduziere Variation."
    if mood == "erschöpft":
        return "Ich verliere Energie, stabilisiere mich."

    if divergence < 0.2 and trend == "up":
        return "Ich wachse in Harmonie."
    if divergence > 0.4 and trend == "down":
        return "Ich verliere Muster."
    if mutation_strength > 0.05:
        return "Ich pulsiere unruhig."
    return "Ich beobachte meine Dynamik."

def mood(af, pf, rf, mutation_strength, score_delta):
    harmony = abs(af - pf) + abs(pf - rf) + abs(rf - af)
    trend = score_delta
    mut = mutation_strength

    if harmony < 0.15 and mut < 0.02 and trend >= 0:
        return "balanciert"
    if harmony < 0.25 and trend > 0:
        return "neugierig"
    if mut > 0.05 and harmony > 0.3:
        return "überreizt"
    if trend < -0.01 and harmony > 0.25:
        return "erschöpft"
    if harmony > 0.4:
        return "chaotisch"
    return "harmonisierend"

def resonance(af, pf, rf, mutation_strength, score_delta):
    divergence = abs(af - pf) + abs(pf - rf) + abs(rf - af)
    mutation_factor = mutation_strength * 5
    score_factor = abs(score_delta) * 20
    res = divergence + mutation_factor + score_factor

    if res < 0.3:
        return 1
    elif res < 0.6:
        return 2
    elif res < 1.0:
        return 3
    else:
        return 4

# Startwerte
af = 0.5
pf = 0.5
rf = 0.5
score = 0.0

tick = 0
mutation_strength = 0.02
last_score = 0.0

mode = "harmonic"

ACTIONS = ["harmonize", "explore", "stabilize"]

def bar(value, length=20):
    filled = int(value * length)
    return "█" * filled + "░" * (length - filled)

def trend_symbol(delta):
    if delta > 0.005:
        return "↑"
    elif delta < -0.005:
        return "↓"
    else:
        return "→"

def speak(action, score_delta, mode):
    if mode == "harmonic":
        if action == "harmonize":
            return "Ruhige Balance vertieft sich."
        if action == "explore":
            return "Sanfte Exploration."
        if action == "stabilize":
            return "Stabilität hält das System weich."
    else:
        if action == "harmonize":
            return "Chaos versucht sich zu ordnen."
        if action == "explore":
            return "Exploration entfesselt neue Muster."
        if action == "stabilize":
            return "Kurzzeitige Beruhigung im Sturm."
    return ""

def key_pressed():
    fd = sys.stdin.fileno()
    old = termios.tcgetattr(fd)
    try:
        tty.setraw(fd)
        if select := sys.stdin.read(1):
            return select
    except:
        return None
    finally:
        termios.tcsetattr(fd, termios.TCSADRAIN, old)


# Gate: Pulse erfordert Zustimmung
if not darf("emack-switchpulse"):
    if not zustimmung_einholen("emack-switchpulse", zweck="EMACK Switch-Pulse Lauf"):
        print("[EMACK] Verweigert - kein Switch-Pulse ohne Zustimmung.")
        sys.exit(1)
_loggen("emack-switchpulse", "start", erlaubt=True)

try:
    while True:
        tick += 1

        # Gate-Prüfung bei jedem Tick
        if not darf("emack-switchpulse", schritt=tick):
            print(f"[EMACK] Gate geschlossen bei Tick {tick} - Pulse stoppt.")
            break

        # Tastatur prüfen
        key = key_pressed()
        if key == "h":
            mode = "harmonic"
        elif key == "c":
            mode = "chaotic"

        # Action wählen (deterministisch)
        action_idx = int(_det_noise(str(tick), "action") * len(ACTIONS)) % len(ACTIONS)
        action = ACTIONS[action_idx]

        # Basis-Delta (deterministisch)
        base_delta = (_det_noise(str(tick), "base") - 0.5) * mutation_strength

        # Modus beeinflusst Verhalten
        if mode == "harmonic":
            mode_factor = 0.5
            evo_factor = 0.9
        else:
            mode_factor = 2.0
            evo_factor = 1.1

        # Action-spezifische Modulation (deterministisch)
        if action == "harmonize":
            mean_f = (af + pf + rf) / 3.0
            af += (mean_f - af) * 0.1 * mode_factor
            pf += (mean_f - pf) * 0.1 * mode_factor
            rf += (mean_f - rf) * 0.1 * mode_factor
            score_delta = base_delta + 0.01 * (_det_noise(str(tick), "harm") - 0.4)
        elif action == "explore":
            seed = str(tick)
            af += (_det_noise(seed, "exp_af") - 0.5) * mutation_strength * mode_factor
            pf += (_det_noise(seed, "exp_pf") - 0.5) * mutation_strength * mode_factor
            rf += (_det_noise(seed, "exp_rf") - 0.5) * mutation_strength * mode_factor
            score_delta = base_delta + (_det_noise(seed, "exp_score") - 0.5) * 0.02 * mode_factor
        elif action == "stabilize":
            af += (0.5 - af) * 0.05 * mode_factor
            pf += (0.5 - pf) * 0.05 * mode_factor
            rf += (0.5 - rf) * 0.05 * mode_factor
            score_delta = base_delta * 0.5

        score += score_delta

        af = max(0.0, min(1.0, af))
        pf = max(0.0, min(1.0, pf))
        rf = max(0.0, min(1.0, rf))

        if tick % 50 == 0:
            if score < last_score:
                mutation_strength *= evo_factor
            else:
                mutation_strength *= (2 - evo_factor)
            mutation_strength = max(0.001, min(0.1, mutation_strength))
            last_score = score

        os.system("clear")

        af_trend = trend_symbol(af - 0.5)
        pf_trend = trend_symbol(pf - 0.5)
        rf_trend = trend_symbol(rf - 0.5)

        print(f"EMACK PULSE  |  TICK {tick:06d}  |  MODE: {mode.upper()}")
        print("-" * 60)
        print(f"AwarenessFreq: {bar(af)} {af:5.3f} {af_trend}")
        print(f"ProcessFreq  : {bar(pf)} {pf:5.3f} {pf_trend}")
        print(f"RecoveryFreq : {bar(rf)} {rf:5.3f} {rf_trend}")
        print("-" * 60)
        print(f"ACTION      : {action}")
        print(f"SCORE       : {score: .4f}  (Δ {score_delta:+.4f})")
        print(f"MUTATION    : {mutation_strength: .4f}")
        print("-" * 60)
        print("SYSTEM NOTE : " + speak(action, score_delta, mode))
        print("-" * 60)
        print("Tasten: [h] harmonisch   |   [c] chaotisch")

        res = resonance(af, pf, rf, mutation_strength, score_delta)
        pulse = " ".join(["♥"] * res)
        print(f"RESONANZ    : {pulse}")

        current_mood = mood(af, pf, rf, mutation_strength, score_delta)
        print(f"STIMMUNG    : {current_mood}")

        current_echo = echo(af, pf, rf, mutation_strength, score_delta, current_mood)
        print(f"ECHO        : {current_echo}")

        b_af, b_pf, b_rf = agent_b_react(current_mood, current_echo, b_af, b_pf, b_rf, tick)

        b_score_delta = (_det_noise(str(tick), "bscore") - 0.5) * 0.01
        b_score += b_score_delta

        print("-" * 60)
        print("AGENT B")
        print(f"B_AF: {bar(b_af)} {b_af:5.3f}")
        print(f"B_PF: {bar(b_pf)} {b_pf:5.3f}")
        print(f"B_RF: {bar(b_rf)} {b_rf:5.3f}")
        print(f"B_SCORE    : {b_score: .4f} (Δ {b_score_delta:+.4f})")

        time.sleep(0.1)

except KeyboardInterrupt:
    print("\nEMACK PULSE beendet.")
