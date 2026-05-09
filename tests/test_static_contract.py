import py_compile
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "AFpython"


def test_af_script_compiles():
    py_compile.compile(str(SCRIPT), doraise=True)


def test_af_script_has_deterministic_model_seed():
    text = SCRIPT.read_text(encoding="utf-8")
    assert "RANDOM_SEED" in text
    assert "random_state=RANDOM_SEED" in text
    assert "np.random.seed(RANDOM_SEED)" in text


def test_no_hardcoded_local_paths():
    text = SCRIPT.read_text(encoding="utf-8")
    forbidden = ("C" + ":/", "C" + ":\\", "D" + ":/", "D" + ":\\", "/Users/", "/home/")
    assert not any(marker in text for marker in forbidden)
