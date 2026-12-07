# Prompt 00 — Step 1: Full VPS Auto-Bootstrap (Run Before Starting Multi-Agent Swarm)

Attach your VPS SSH private key (`id_ed25519`) to a new chat, edit ONLY the top `INPUTS` block, and send. The agent will fully set up and verify your VPS, print your secret Dashboard URL + Token, and output pre-filled prompts ready for Step 2 (launching your multi-agent team):

```text
=== INPUTS (EDIT ONLY THIS BLOCK) ===
VPS_IP: <YOUR_VPS_IP>
VPS_ADMIN_USER: <YOUR_VPS_SSH_USER>
SSH_KEY_FILE: id_ed25519
DASHBOARD_PORT: 80
CODING_POLICY: save_ag
HUB_REPO_URL: https://github.com/KEHSANN/cloud-swarm-hub.git
TARGET_REPO_URL: ""
=====================================

=== AUTOMATIC VPS SETUP (DO NOT EDIT BELOW) ===
Fully bootstrap, harden, and verify **Cloud Swarm Hub** on my Linux VPS using the attached SSH key (`${SSH_KEY_FILE}`). Do NOT start the multi-agent `/goal` loop yet—stop cleanly once the VPS is verified and ready for my agents:

1. **Configure SSH Access**:
   - Copy the attached private key `${SSH_KEY_FILE}` to `~/.ssh/swarm_vps_key` with `chmod 600`.
   - Derive the public key via `ssh-keygen -y -f ~/.ssh/swarm_vps_key > ~/.ssh/swarm_vps_key.pub`.
   - Verify SSH access to `${VPS_ADMIN_USER}@${VPS_IP}`.

2. **Install & Start Cloud Swarm Hub on the VPS**:
   - Use the connected `cloud-swarm-hub` repository if present in the workspace; otherwise clone `${HUB_REPO_URL}`.
   - Upload the app and `~/.ssh/swarm_vps_key.pub` to `/tmp` on the VPS and run:
     `bash /tmp/cloud-swarm-hub/deploy/install_vps.sh --agent-pubkey /tmp/swarm_agent.pub --host 0.0.0.0 --port ${DASHBOARD_PORT}`
   - Ensure `SWARM_ROUTING_POLICY=${CODING_POLICY}` is set in `/opt/swarm/.env` and restart `swarm-hub.service` if modified.
   - Clean up temporary files in `/tmp` on the VPS.

3. **Optional Target Project Repo Setup (Only If `TARGET_REPO_URL` Is Non-Empty)**:
   - Generate a repo-only SSH Deploy Key on the VPS (`/opt/swarm/.ssh/deploy_key`) for user `swarm`.
   - Print the `.pub` key and give me the exact 1-line command to clone `${TARGET_REPO_URL}` into `/opt/swarm/repo` and enable `SWARM_REPO_DIR=/opt/swarm/repo` + `SWARM_AUTO_PUSH=1` once I add the Deploy Key (with write access) on GitHub.

4. **Run Full Live Verification Against the VPS**:
   - Confirm Locked SSH-RPC security: `ssh -i ~/.ssh/swarm_vps_key swarm@${VPS_IP} "ls /etc"` MUST exit with code `126` (`forbidden`).
   - Confirm SSH-RPC health: `ssh -i ~/.ssh/swarm_vps_key swarm@${VPS_IP} ping` MUST return `{"status": "ok", ...}`.
   - Read `SWARM_DASHBOARD_PATH` and `SWARM_API_TOKEN` from `/opt/swarm/.env`.
   - Verify externally over HTTP that `/` and `/docs` return `404`, while the secret Dashboard URL (`http://${VPS_IP}/${SWARM_DASHBOARD_PATH}`, or with `:${DASHBOARD_PORT}` if port != 80) returns `200 OK`.

5. **Deliver Clean Handoff & Ready-to-Paste Prompts for Step 2**:
   - Show my live secret **Dashboard URL** and `SWARM_API_TOKEN`.
   - Print pre-filled, copy-paste-ready English prompts (with `${VPS_IP}` already filled in) for starting my multi-agent team:
     - Antigravity Tab 1 (`ag-1` — Coordinator)
     - Antigravity Tabs 2 & 3 (`ag-2`, `ag-3` — Coder & Verifier)
     - Muse AI Tabs (`muse-1`, `muse-2` — Full-Feature Coders)
   - Stop here and wait for me to open the Dashboard and start the agents.
```
