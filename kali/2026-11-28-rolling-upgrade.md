# Kali Linux Rolling-Release Upgrade & Maintenance Log (`2026-11-28`)

## Objective & Change Rationale
Following routine security patch correlation across sibling Ubuntu LTS virtual machines (`<webstore-vm>` and `<ai-vm>`), a complete rolling-release upgrade, kernel verification, and dependency cleanup sweep was executed on the isolated security testing and forensics workbench (`<kali-vm>`) to bring offensive security toolsets, system libraries, and kernel packages up to current upstream baselines.

---

## Step 1: LAN-Isolated Remote Access & Interface Discovery
Per Kali Linux security defaults, OpenSSH (`ssh.service`) is disabled out of the box. Because browser-based `noVNC` hypervisor consoles restrict native clipboard operations during multi-step maintenance, SSH was enabled strictly for LAN-isolated administration (with inbound `TCP/22` blocked at the perimeter firewall):

1. **Enable and Start OpenSSH (via Hypervisor Console):**
   ```bash
   sudo systemctl enable --now ssh
   ```
   * **Verification:** `sudo systemctl is-active ssh` returns `active`.

2. **Identify Local Interface IPv4 Address:**
   ```bash
   ip -br a
   ```
   * **Verification:** Confirmed active `UP` LAN interface and local IPv4 address for SSH connection.

---

## Step 2: Repository Sync, Rolling Upgrade & Orphan Cleanup
Connected over LAN SSH with full clipboard support and executed a chained repository refresh, dependency-resolving upgrade, and automated orphan cleanup:

```bash
sudo apt update && sudo apt full-upgrade -y && sudo apt autoremove -y
```

* **Execution Behavior:** `apt full-upgrade -y` retrieved, unpacked, and configured rolling-release security toolset and system updates across the baseline. Upon completion, the chained `sudo apt autoremove -y` step prompted for `sudo` re-authentication (due to credential timeout during the extended upgrade) and purged **39** superseded/orphaned packages.

---

## Step 3: Post-Upgrade Package & Reboot Flag Check
Verified that no held or pending packages remained and checked whether a newly installed kernel or core system library required a host restart:

```bash
apt list --upgradable
[ -f /var/run/reboot-required ] && echo "Reboot required" || echo "No reboot required"
```

* **Verification:** `apt list --upgradable` returned `All packages are up to date.`

---

## Step 4: System Reboot & Active Kernel Verification
Restarted the guest VM cleanly so updated kernel modules and system services loaded into memory:

```bash
sudo reboot
```

* **Post-Reboot Verification:** Reconnected over LAN SSH once boot completed (~20–30 seconds) and confirmed the active kernel release:
  ```bash
  uname -r
  ```
  * **Output:** `7.2.15+kali-amd64`

---

## Step 5: Local Package Cache Cleanup
Purged cached `.deb` installation archives from `/var/cache/apt/archives` to reclaim disk space:

```bash
sudo apt clean
```

* **Verification:** Returned cleanly to the shell prompt with the local package archive cache cleared.

---

## Summary & Outcome
* **Target Host:** `<kali-vm>` (Kali Linux rolling release, hypervisor guest)
* **Access Method:** LAN-isolated OpenSSH (`TCP/22` blocked externally at perimeter firewall)
* **Active Kernel Release:** `7.2.15+kali-amd64`
* **Orphaned Packages Removed:** `39` superseded packages purged via `apt autoremove -y`
* **Post-Maintenance Status:** Up to date, verified clean reboot/kernel and cache state, and ready for authorized security validation and DFIR exercises.
