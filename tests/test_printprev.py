import pytest
import desktop.printprev as mod

CASES = [
    ("prt_paper_relayout", (1,)),
    ("prt_page_rowheight", (1,)),
    ("prt_export_dpi", (1,)),
    ("prt_snapshot_time", (1,)),
    ("prt_cancel_abort", (1,)),
    ("prt_header_version", (1,)),
    ("load_printprev", (1,)),
    ("build_printprev", (1,)),
    ("render_printprev", (1,)),
    ("validate_printprev", (1,)),
    ("metrics_printprev", (1,)),
    ("audit_printprev", (1,)),
    ("fallback_printprev", (1,)),
    ("determinism_printprev", (1,)),
    ("replay_printprev", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
