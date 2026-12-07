# Prompt 01 — Antigravity / Gemini Coordinator (`ag-1`)

Attach your SSH private key (`id_ed25519`) to the chat, replace `<VPS_IP>`, `<PROJECT_TITLE>`, and `<PROJECT_REQUIREMENTS>`, then paste:

```text
/goal
Join the Cloud Swarm Hub as Coordinator using the `swarm-teamwork` skill.

1. Set up the attached SSH key (`id_ed25519`):
   mkdir -p ~/.ssh && cp ./id_ed25519 ~/.ssh/swarm_key && chmod 600 ~/.ssh/swarm_key
2. Use these connection parameters:
   - SWARM_SSH_TARGET=swarm@<VPS_IP>
   - SWARM_SSH_KEY=~/.ssh/swarm_key
   - SWARM_AGENT_ID=ag-1
   - SWARM_PROVIDER=antigravity
   - SWARM_ROLE=auto
3. Register with the Hub (`swarm_client.py register` or `ssh -i ~/.ssh/swarm_key swarm@<VPS_IP> "register --id ag-1 --provider antigravity --tier high --role auto"`), then read ONLY `skills/swarm-teamwork/references/coordinator.md`.
4. Create the active Goal on the Hub (`goal-create`):
   - Title: "<PROJECT_TITLE>"
   - Description: "<PROJECT_REQUIREMENTS>"
5. Complete Wave 0 (directory skeleton, shared types/models, contracts) directly on `main`, then queue Wave 1 tasks (`tasks-create`) with strictly non-overlapping `owned_paths`. Assign self-contained coding features & tests (`kind: feature|test|bugfix`) so Muse coders execute in parallel, and reserve `kind: architecture` for Antigravity coders.
6. Whenever waiting for teammates, run `python3 skills/swarm-teamwork/scripts/swarm_wait.py --ssh swarm@<VPS_IP> --key ~/.ssh/swarm_key --agent ag-1` in the background, set NO intermediate timeout notification, do NOT poll manually, and end your turn immediately so zero tokens are burned while asleep.
```
