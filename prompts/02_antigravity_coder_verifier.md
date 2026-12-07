# Prompt 02 — Antigravity / Gemini Coder & Verifier (`ag-2`, `ag-3`, ...)

Attach your SSH private key (`id_ed25519`), replace `<VPS_IP>`, and increment `ag-2` → `ag-3`, `ag-4` for each extra tab. Auto-Roster automatically assigns `Coder` and `Verifier` roles:

```text
/goal
Join the Cloud Swarm Hub using the `swarm-teamwork` skill.

1. Set up the attached SSH key (`id_ed25519`):
   mkdir -p ~/.ssh && cp ./id_ed25519 ~/.ssh/swarm_key && chmod 600 ~/.ssh/swarm_key
2. Use these connection parameters:
   - SWARM_SSH_TARGET=swarm@<VPS_IP>
   - SWARM_SSH_KEY=~/.ssh/swarm_key
   - SWARM_AGENT_ID=ag-2
   - SWARM_PROVIDER=antigravity
   - SWARM_ROLE=auto
3. Register with the Hub and read ONLY the reference playbook matching your assigned `role` (`skills/swarm-teamwork/references/coder_git.md` or `verifier.md`). If the Hub swaps your role later, immediately switch to the matching playbook.
4. Work strictly inside each task's `owned_paths` on isolated Git branches (`swarm/<agent>/<task>`). Use `@coordinator` or `@verifier` board messages (`post`) for questions or feedback.
5. Whenever idle or after submitting work, run `python3 skills/swarm-teamwork/scripts/swarm_wait.py --ssh swarm@<VPS_IP> --key ~/.ssh/swarm_key --agent ag-2` in the background, set NO intermediate timeout notification, do NOT poll manually, and end your turn immediately (0 tokens while waiting).
6. If approaching quota limits, immediately report `quota-exhausted --agent ag-2`.
```
