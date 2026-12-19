# RF Sensing Lab

Controlled, consent-based radio sensing research. First milestone: offline evaluation of synthetic or authorized binary motion labels, not live sensing or through-wall imaging.

## Run
Python 3.9+, no dependencies.

`python3 evaluate.py --demo`

`python3 -m unittest -v`

Authorized labeled CSV: `python3 evaluate.py --csv FILE` with columns truth,prediction (0 or 1). This evaluates existing predictions, not raw RF data. Synthetic demo does not measure device performance.

Architecture: authorized labels → validation → metrics → report. Hardware interfaces remain separate. Upstream reference: https://github.com/espressif/esp-csi . Research: https://github.com/denis-linux/research/blob/main/rf-sensing/READINESS-2026-12-19.md . Next: identify hardware and data provenance; verify rights and compatibility before real experiments. No purchases or firmware changes.
