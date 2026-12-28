import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import joblib
from parser import parse_assembly, get_registers, get_opcode
from rules import analyze_function
from features import extract_features

# Model load karo (ai/model.pkl se)
MODEL_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'ai', 'model.pkl')

try:
    model = joblib.load(MODEL_PATH)
    MODEL_LOADED = True
except Exception as e:
    print(f"[WARN] Model could not be loaded: {e}")
    MODEL_LOADED = False


def analyze_file(filename):
    """Ek assembly file ko poora analyze karo"""
    funcs = parse_assembly(filename)
    results = []

    for fname, instrs in funcs.items():
        violations = analyze_function(fname, instrs)
        features = extract_features(instrs)

        # AI prediction
        if MODEL_LOADED:
            feature_vector = [v for k, v in features.items() if isinstance(v, (int, float))]
            prediction = model.predict([feature_vector])[0]
            # Decision tree mein probability nikalna
            try:
                proba = model.predict_proba([feature_vector])[0]
                confidence = max(proba)
            except Exception:
                confidence = 1.0
            ai_label = "RISKY" if prediction == 1 else "SAFE"
        else:
            ai_label = "N/A"
            confidence = 0.0

        results.append({
            'function': fname,
            'instructions': len(instrs),
            'violations': violations,
            'ai_label': ai_label,
            'confidence': confidence,
        })

    return results


def print_report(filename, results):
    """Khoobsurat report print karo"""
    print("\n" + "=" * 65)
    print(f"  AI-BASED ASSEMBLY CALLING-CONVENTION ANALYZER")
    print(f"  File: {filename}")
    print("=" * 65)

    for r in results:
        print(f"\n  Function: {r['function']}")
        print(f"  Instructions: {r['instructions']}")
        print(f"  AI Classification: {r['ai_label']}  (confidence: {r['confidence']*100:.1f}%)")

        if r['violations']:
            print(f"  STATUS: VIOLATIONS FOUND ({len(r['violations'])})")
            for v in r['violations']:
                print(f"    - {v}")
        else:
            print(f"  STATUS: ABI COMPLIANT (No violations)")

    print("\n" + "=" * 65)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python3 src/analyzer.py samples/correct_1.s")
        sys.exit(1)

    filename = sys.argv[1]
    if not os.path.exists(filename):
        print(f"File not found: {filename}")
        sys.exit(1)

    results = analyze_file(filename)
    print_report(filename, results)
