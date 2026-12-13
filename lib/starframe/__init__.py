"""STARFRAME shared core.

Pure-python / numpy modules (easing, motion, report, paths, media) run under the
system python (3.9) and Blender's bundled python (3.10, numpy 1.23).
`bl` imports bpy and only works inside Blender.

Skill scripts locate this package with:

    import sys, pathlib
    for _p in pathlib.Path(__file__).resolve().parents:
        if (_p / "lib" / "starframe").is_dir():
            sys.path.insert(0, str(_p / "lib")); break
"""
__version__ = "0.1.0"
