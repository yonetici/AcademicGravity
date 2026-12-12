"""Exercise all published copies without modifying the distribution."""
import sys
import tempfile
from pathlib import Path
import shutil
from method_patches import apply, EDITS

dist = Path(sys.argv[1] if len(sys.argv) > 1 else "antigravity")
with tempfile.TemporaryDirectory() as work:
    root = Path(work)
    shutil.copy(dist / "manifest.patches.json", root)
    for folder in [dist / "deep-research", *sorted(dist.glob("*/deep-research"))]:
        for suffix in EDITS:
            if suffix.startswith("templates/") and folder == dist / "deep-research/deep-research" and not (folder / suffix).exists():
                continue
            target = root / folder.relative_to(dist) / suffix
            target.parent.mkdir(exist_ok=True, parents=True)
            shutil.copy(folder / suffix, target)
    first = apply(root)
    assert len(first) >= 6 * len(EDITS) - 2
    snapshot = {name: (root / name).read_bytes() for name in first}
    assert apply(root) == first
    for name in first:
        assert (root / name).read_bytes() == snapshot[name]
        assert (dist / name).read_bytes() == snapshot[name], f"unpatched: {name}"
    target.write_text("changed upstream", encoding="utf-8")
    try:
        apply(root)
    except ValueError as exc:
        assert "anchor drift" in str(exc)
    else:
        raise AssertionError("upstream drift ignored")
    print(f"PASS methodology: {len(first)} published copies, idempotency, drift rejection")
