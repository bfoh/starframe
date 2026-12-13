"""v09 variant runner (copied from v08): patch micaf_plan values, then run the unchanged scripts/blocking_a.py.
    blender36 -b --factory-startup --python-exit-code 1 --python variant.py -- \
        --set 'FACE_CLEAR_A=(131, 143)' --set 'STRAND_FILL=(128, 142)' --out DIR --frames 128-156
Each --set is NAME=python expression, evaluated with micaf_plan's names in scope. The patched values are written to
DIR/variant_set.json. Nothing in scripts/ is changed."""
import json
import pathlib
import runpy
import sys

SCRIPTS = pathlib.Path(__file__).resolve().parents[4] / "scripts"
sys.path.insert(0, str(SCRIPTS))
import micaf_plan as P  # noqa: E402  (the same module object blocking_a.py will import)

argv = sys.argv[sys.argv.index("--") + 1:]
sets = [argv[i + 1] for i, a in enumerate(argv) if a == "--set"]
done = {}
for s in sets:
    name, expr = s.split("=", 1)
    val = eval(expr, vars(P))
    setattr(P, name.strip(), val)
    done[name.strip()] = repr(val)
out = pathlib.Path(argv[argv.index("--out") + 1]).resolve()
out.mkdir(parents=True, exist_ok=True)
(out / "variant_set.json").write_text(json.dumps(done, indent=1))
print("VARIANT", done)
runpy.run_path(str(SCRIPTS / "blocking_a.py"), run_name="__main__")
