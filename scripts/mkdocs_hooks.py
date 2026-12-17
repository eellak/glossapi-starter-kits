"""MkDocs hooks: ξαναχτίζει τον κατάλογο datasets πριν από κάθε build/serve."""
import importlib.util
from pathlib import Path

_SCRIPT = Path(__file__).with_name("build_catalog.py")


def on_pre_build(config, **kwargs):
    spec = importlib.util.spec_from_file_location("build_catalog", _SCRIPT)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    module.main()
