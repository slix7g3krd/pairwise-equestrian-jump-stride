import pytest
import game.equestrian as mod

CASES = [
    ("stride_cache_invalidate", (1,)),
    ("anim_event_dedupe", (1,)),
    ("rail_fault_authority", (1,)),
    ("fatigue_clock_normalize", (1,)),
    ("arena_resource_reclaim", (1,)),
    ("refusal_state_reset", (1,)),
    ("load_equestrian", (1,)),
    ("approach_jump", (1,)),
    ("judge_round", (1,)),
    ("present_equestrian", (1,)),
    ("validate_equestrian", (1,)),
    ("metrics_equestrian", (1,)),
    ("audit_equestrian", (1,)),
    ("fallback_equestrian", (1,)),
    ("determinism_equestrian", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
