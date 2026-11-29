# Terminal Session Persistence with `tmux` (`<webstore-vm>`)

* **Date:** 2026-11-28
* **Target Node:** `<webstore-vm>` (Proxmox VE Guest)
* **Change Category:** Administrative Resilience & Disconnect Protection

## 1. Objective & Verification
* Verified `tmux` installation (`sudo apt install -y tmux` / `tmux -V`) on `<webstore-vm>` to ensure administrative terminals, database checks, and package maintenance sessions persist cleanly across transient SSH disconnects.
