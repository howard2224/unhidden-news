# Pending workflow change: the GitHub timer through Gate Zero

Not applied: the GitHub login that writes this repo has no `workflow` scope, so
`.github/workflows/` cannot be changed from here. Apply by hand once Will rules on it.

Since the Gate Zero wiring (pipeline/gate.py), every `pipeline/run.sh` run files an order on the
hosted gate and opens publishing and social posting only when that order stands ROUTED for client
`kali`, the sole runner. The timer's job carries no gate credential, so a timer run closes
publishing and posting (fail closed) and opens the `pipeline-failure` issue.

The change, in `.github/workflows/news-pipeline.yml`, step "Run the pipeline", `env:`:

```yaml
          GZ_GATE_CREDENTIAL: ${{ secrets.GZ_GATE_CREDENTIAL }}
```

Will's decision first: the house rule keeps keys only in Kali's secret files and Railway variables,
so putting Kali's gate key in the repo's Actions secrets needs his word. The other road keeps the key
off GitHub: Kali runs `pipeline/run.sh` from her own machine on her own schedule (she is the sole
runner), and the timer is left for the scout only or switched off.
