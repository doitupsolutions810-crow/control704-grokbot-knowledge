# Control704 AVRONE Agent Network knowledge pack

Reusable profile and knowledge artifacts for an AVRONE Agent Network agent named **Wheelhouse**.

This repository contains a portable onboarding pack and a self-hosted orchestrator. To configure Wheelhouse in a deployment:

1. Create or select the Wheelhouse agent in the deployment's agent-management interface.
2. Use `PROFILE.md` as the agent's profile instructions.
3. Attach or ingest `SYSTEM.md`, `knowledge.json`, and `FIRST_TASK.md` as its reference material.
4. Send the first task in `FIRST_TASK.md`.
5. Optionally connect an authenticated repository reader to this knowledge pack so the agent can reread the current source files.

The exact management UI depends on the AVRONE Agent Network deployment. This pack does not assume a third-party agent import API.

Do not commit `.env` files or provider keys.

---

## Self-hosted platform: AVRONE Agent Network — Control704 Wheelhouse

This repository also contains a self-hosted multi-agent stack:

- **UI:** Control704 Wheelhouse HUD (`orchestrator/` → http://127.0.0.1:9100/)
- **Features:** sub-agent orchestration and gated task spawning
- **Daemon:** `platform/daemon.py` (`avrone-duekrey-daemon` / `avrone-host`)

```bash
platform/scripts/install_deps.sh
platform/scripts/start.sh
platform/scripts/status.sh
```

Ports: **8000** vLLM shim · **4000** LiteLLM · **9100** orchestrator/HUD · **9101** compat · **9102** artifacts.

See `platform/README.md` and `orchestrator/README.md`. Root knowledge-pack files (`FIRST_TASK.md`, `PROFILE.md`, `knowledge.json`) are preserved and exposed through the orchestrator's knowledge interface.
