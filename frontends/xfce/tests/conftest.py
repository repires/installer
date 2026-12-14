import sys, types
gi = types.ModuleType('gi')
gi.require_version = lambda *a, **k: None
gi.repository = types.SimpleNamespace()
sys.modules['gi'] = gi