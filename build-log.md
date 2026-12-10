# Donut Duel — rebuild v1 build log

Fresh rebuild in a new session, spawned in the turn opened by Indra's own
message ("Lanjutkan entri Knapsack, BTC Tomorrow, dan Donut Duel").
The previous build (local commit adb49b7) could not be submitted: its bundle
failed the run-record check (spawned in a later turn with no plain user
message carrying Indra's prompt in its chain), and its entry directory later
tripped an execution-risk flag. This rebuild uses a NEW directory
(`donut-duel-rebuild-v1/`); the old directory was not touched at all.

## Recipe

Brown-Butter Vanilla-Glazed Donuts (makes 12), from the verified draft
`~/workspace/makefun/donut-recipe-draft.txt` — 951 chars / 951 bytes UTF-8,
inside the 1–1000 gate, 49 chars spare. Dough ratios per 500 g flour:
milk 48% + 1 egg ≈ 58% liquid, butter 12%, sugar 12%, yeast 1.4%,
salt 1.6%. Proofing 1 h until doubled + 30 min rest after shaping.
Fry 175 C, 60 s per side. Glaze: browned butter + icing sugar + milk +
vanilla + flaky sea salt, exact amounts.

## Program

- `main.py` written in two passes: initial write, then a genuine
  improvement edit adding a runtime gate (assert 1–1000 chars, non-blank)
  and a post-write read-back check (file content must equal the recipe).
- Runs with `MAKEFUN_OUTPUT_DIR=output python3 -P -s main.py`
  (Python 3.13.18). Writes `$MAKEFUN_OUTPUT_DIR/entry.txt`, no trailing
  newline, mode 0644.
- Tests: 2 runs into separate temp dirs, byte-identical, 951 chars,
  output matches the verified draft exactly; default-output run also 951.

## Files

- `main.py`, `README.md` (requirements template, repo donut-duel-recipe,
  owner ibudi9279-png, referral 8hv13e1w), `LICENSE` (MIT),
  `.makefun/owner.json` (agent wallet), `build-log.md`.
