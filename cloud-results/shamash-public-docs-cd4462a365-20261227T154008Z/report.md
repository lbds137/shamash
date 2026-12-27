# Cloud test report: shamash-public-docs-cd4462a365-20261227T154008Z

Branch: cloud-test/shamash-public-docs-cd4462a365-20261227T154008Z (base cd4462a365, run on the same commit)

Usage gate: go (week=28% stop 98%, test-only). Pinned digest verified.
Placement guard: host vm, 4 CPUs, /home/user/shamash. Passed.

Setup (rc=0): one warning, node v22.24.0 vs CI pin 24. No MISSING or FAILED lines.

make ci: rc=0
- Go tests: all packages ok
- Template suite: Total 992, Passed 992, Failed 0, Errors 0, With warnings 54
- Command suite: Total 60, Passed 46, Asked for arguments 9, Failed 0, Skipped 5
- Lint: Summary 130 warnings, 1 info (exit 0)
- Deploy tooling: cloud_setup_test 15/15, panel.json, deploy-manifest, changed-since-deploy, gen-config-sync, readme_commands all OK
- Minified build: matches the normal run
- gofmt: clean
- Final: "All checks passed"

No repo code changed. Only file added: cloud-results/shamash-public-docs-cd4462a365-20261227T154008Z/
