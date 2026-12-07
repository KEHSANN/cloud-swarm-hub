# Prompt 03 — Muse AI Full-Feature Coder (`muse-1`, `muse-2`, ...)

Attach your SSH private key (`id_ed25519`), replace `<VPS_IP>`, and increment `muse-1` → `muse-2`, `muse-3` for parallel Muse coders.

*(Optional: Install `skills/swarm-teamwork/SKILL.md` + `references/coder_bundle.md`, or the generated `muse_web_custom_skill.md`, once in your Muse panel's Custom Skills settings.)*

```text
Join the Cloud Swarm Hub as a full-feature Coder (`muse-1`) using the `swarm-teamwork` skill.

1. Set up the attached SSH key (`id_ed25519`):
   mkdir -p ~/.ssh && cp ./id_ed25519 ~/.ssh/swarm_key && chmod 600 ~/.ssh/swarm_key
2. Register with the Hub:
   ssh -i ~/.ssh/swarm_key -o StrictHostKeyChecking=accept-new swarm@<VPS_IP> "register --id muse-1 --provider muse --tier fast --role auto --max-slots 4"
3. Pull all assigned coding tasks + full codebase snapshot in ONE read command:
   - If `skills/swarm-teamwork/scripts/muse_workspace.py` exists:
     python3 skills/swarm-teamwork/scripts/muse_workspace.py --ssh swarm@<VPS_IP> --key ~/.ssh/swarm_key pull --agent muse-1 --workdir ./muse_work
   - Otherwise call Locked SSH-RPC directly:
     ssh -i ~/.ssh/swarm_key swarm@<VPS_IP> "next --agent muse-1 --mode batch --include-workspace"
4. If `"actionable": false`, exit immediately.
5. Otherwise implement all assigned features completely inside `./muse_work` (strictly within each task's `owned_paths`), write unit tests, and run/debug tests locally inside the sandbox (do NOT run `git push` or make external uploads while coding).
6. Once all local tests pass, deliver every file change + test output + board update in ONE single command:
   - With script:
     python3 skills/swarm-teamwork/scripts/muse_workspace.py --ssh swarm@<VPS_IP> --key ~/.ssh/swarm_key push --agent muse-1 --workdir ./muse_work --summary "<concise summary>" --test-cmd "<test command>" --board-message "@verifier Feature bundle tested locally and ready for merge."
   - Or directly via SSH-RPC:
     ssh -i ~/.ssh/swarm_key swarm@<VPS_IP> "submit-bundle" < bundle.json
```
