# Security Testing & Forensics Workbench (`<kali-vm>`)

## Purpose & Architectural Rationale
This directory documents the deployment, hardening, and operational maintenance of an isolated Kali Linux virtual machine hosted on the internal Proxmox VE hypervisor. 

Maintaining a dedicated offensive security and Digital Forensics & Incident Response (DFIR) workbench supports continuous hands-on skill development while enabling authorized, white-hat security validation against self-hosted lab infrastructure before services are exposed or modified.

### Primary Lab Use Cases
* **Vulnerability Assessment & Attack Surface Validation:** Scanning internal lab guests (`<webstore-vm>`, `<ai-vm>`) using tools such as Nmap, Nikto, and OWASP ZAP to audit open ports, verify firewall rules, and validate web application hardening prior to deployment.
* **Authorized Penetration Testing & Control Verification:** Simulating reconnaissance, enumeration, and exploitation in an isolated environment to confirm that hardening baselines (CIS Benchmarks / DISA STIGs) and Web Application Firewall (WAF) / rate-limiting rules actively block unauthorized access.
* **Digital Forensics & Incident Response (DFIR):** Analyzing disk images, memory captures, network packet traces (`Wireshark` / `tcpdump`), and suspicious artifacts on a dedicated platform segregated from production workloads.
* **Continuous Defensive Readiness:** Maintaining practical fluency with adversary tradecraft (mapped to **MITRE ATT&CK**) so defensive architecture, log auditing, and compliance engineering remain grounded in real-world intrusion mechanics.

---

## Network Isolation & Access Hardening
* **Perimeter Isolation:** Hosted on an internal LAN segment behind a perimeter firewall that blocks inbound SSH (`TCP/22`) from external networks by default.
* **Hardened Remote Access Posture:** Per Kali Linux security defaults, OpenSSH (`ssh.service`) is disabled out of the box. Because browser-based `noVNC` consoles restrict native clipboard operations during multi-step maintenance, SSH is enabled strictly for LAN-isolated administrative sessions:
  ```bash
  sudo systemctl enable --now ssh
