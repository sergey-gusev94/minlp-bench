# JC04 read-only native checkpoint packet

Read `report.md` and `decision.json`. `offline-results.json` retains every selected pair/localizer outcome. Raw SCIP checkpoints are hexadecimal stored values, full live LP rows/maps and corresponding original/transformed CIP; Discopt's default native-route acquisition refusal is preserved. Recheck the new pure offline checker without running its result writer:

```sh
PYTHONDONTWRITEBYTECODE=1 python3 -c "import runpy; result = runpy.run_path('check_offline.py')['run'](); print(result['status'])"
```

Do not rerun observers, frozen packet programs or the checker's direct script entry point, which would overwrite sealed timing fields.

All work lives in this directory. Production, PRs, shared-report changes and benchmark dispatch are not authorized here. `ready_for_code=false`.
