"""Run the exact copied prior tests without importing mutable notes sources."""
import sys, types, unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
features=types.ModuleType('features');features.__path__=[str(ROOT/'inputs')]
sys.modules['features']=features
suite=unittest.defaultTestLoader.discover(str(ROOT/'inputs/onoff_star'),pattern='test_kernel.py')
result=unittest.TextTestRunner(verbosity=2).run(suite)
raise SystemExit(not result.wasSuccessful())
