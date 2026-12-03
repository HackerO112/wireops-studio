<div align="center">

<img src="./assets/banner.png" alt="WireOps Studio — Zero-Login Visual Cloud & Docker Architect" width="100%" />

<br/>

<!-- Colorful Professional Badges -->
[![Zero Server](https://img.shields.io/badge/Server_Cost-%E2%82%B90_%2F_$0-10B981?style=for-the-badge&logo=cloudflare&logoColor=white)](./index.html)
[![100% Offline](https://img.shields.io/badge/Privacy-100%25_Offline_%26_Zero_Login-06B6D4?style=for-the-badge&logo=shield&logoColor=white)](#why-wireops-studio)
[![Docker Compose](https://img.shields.io/badge/Docker-Compose_v2-2496ED?style=for-the-badge&logo=docker&logoColor=white)](#code-engine--exports)
[![AWS Terraform](https://img.shields.io/badge/AWS-Terraform_HCL-7B42BC?style=for-the-badge&logo=terraform&logoColor=white)](#code-engine--exports)
[![Zero Dependencies](https://img.shields.io/badge/Dependencies-Zero_CDN_%2F_Pure_JS-F59E0B?style=for-the-badge&logo=javascript&logoColor=black)](#quick-start)
[![License: MIT](https://img.shields.io/badge/License-MIT-EF4444?style=for-the-badge&logo=open-source-initiative&logoColor=white)](./LICENSE)

<br/>

**Design cloud & Docker architectures visually. Catch exposed databases in real time. Simulate attacks. Export production-ready configs — without ever handing over your AWS keys.**

<p>
  <a href="#live-interface"><b>UI Showcase</b></a> •
  <a href="#interactive-architecture-flow"><b>Architecture Flow</b></a> •
  <a href="#security-radar--pen-test"><b>Security Radar</b></a> •
  <a href="#quick-start"><b>Quick Start</b></a> •
  <a href="#deploy-free-on-github-pages"><b>Deploy in 60s</b></a> •
  <a href="#roadmap"><b>Roadmap</b></a>
</p>

</div>

---

> [!IMPORTANT]
> **Zero-Trust by Architecture:** Enterprise developers refuse to paste AWS credentials into random 3rd-party web dashboards. **WireOps Studio runs 100% client-side in your browser** with zero backend servers, zero tracking, zero login walls, and zero external CDN calls.

---

## Live Interface

<div align="center">
  <img src="./assets/preview.png" alt="WireOps Studio Matte Industrial Workspace" width="100%" />
</div>

<br/>

> [!TIP]
> **Try the 10-Second Interactive Demo Flow:**
> 1. Open `index.html` — the **Vulnerable Demo** loads automatically (`SCORE 20%`, red exposed DB wire).
> 2. Click **`Pen-Test`** — watch live attack packets breach your exposed PostgreSQL port in the Telemetry Console.
> 3. Click **`Auto-Fix`** — WireOps provisions `nginx-proxy`, isolates `postgres-db` on `backend_net`, enables `.env` secrets & persistent volumes, and jumps your score to **`100%`**.
> 4. Click **`Pen-Test`** again — watch **`403 WAF BLOCKED`** protect your backend in real time!

---

## Why WireOps Studio?

| Capability | WireOps Studio | Typical Cloud GUIs | Hand-Writing YAML/HCL |
| :--- | :---: | :---: | :---: |
| **Account / AWS Keys Required** | ![None](https://img.shields.io/badge/NEVER-10B981?style=flat-square) | ![Required](https://img.shields.io/badge/Required-EF4444?style=flat-square) | ![None](https://img.shields.io/badge/None-10B981?style=flat-square) |
| **100% Offline & Zero Server Cost** | ![Yes](https://img.shields.io/badge/100%25_Client--Side-06B6D4?style=flat-square) | ![No](https://img.shields.io/badge/Cloud_SaaS-F59E0B?style=flat-square) | ![Yes](https://img.shields.io/badge/Local-10B981?style=flat-square) |
| **Real-Time Security Radar + Auto-Fix** | ![Built-in](https://img.shields.io/badge/Live_Scoring_%2B_1--Click_Fix-10B981?style=flat-square) | ![Paid](https://img.shields.io/badge/Enterprise_Add--on-F59E0B?style=flat-square) | ![Manual](https://img.shields.io/badge/Manual_Audit-EF4444?style=flat-square) |
| **Interactive Pen-Test Packet Trace** | ![Live](https://img.shields.io/badge/Animated_Telemetry-8B5CF6?style=flat-square) | ![No](https://img.shields.io/badge/No-71717A?style=flat-square) | ![No](https://img.shields.io/badge/No-71717A?style=flat-square) |
| **Beginner Explain Mode** | ![Toggle](https://img.shields.io/badge/Plain--English_Overlay-3B82F6?style=flat-square) | ![No](https://img.shields.io/badge/Jargon_Heavy-71717A?style=flat-square) | ![No](https://img.shields.io/badge/Steep_Curve-EF4444?style=flat-square) |
| **Offline 5-File `.ZIP` Export** | ![Instant](https://img.shields.io/badge/Pure_JS_CRC32_ZIP-10B981?style=flat-square) | ![Paywall](https://img.shields.io/badge/Pro_Tier-F59E0B?style=flat-square) | ![Manual](https://img.shields.io/badge/Manual-71717A?style=flat-square) |

---

## Interactive Architecture Flow

WireOps automatically transforms exposed topologies into **defense-in-depth** multi-network stacks:

```mermaid
flowchart LR
    subgraph VULN["❌ Before Auto-Fix (Score: 20% · Critical Risk)"]
        direction LR
        I1((Internet<br/>0.0.0.0/0)) -.->|"⚠️ NO PROXY"| W1[Web App :3000]
        I1 -.->|"🔴 EXPOSED DB"| DB1[(PostgreSQL :5432<br/>Hardcoded Pass)]
    end

    subgraph SAFE["✅ After 1-Click Auto-Fix (Score: 100% · Hardened)"]
        direction LR
        I2((Internet<br/>0.0.0.0/0)) ==>|"🛡️ TLS / WAF"| N2[Nginx Proxy :80/:443]
        subgraph FRONT["frontend_net (Bridge)"]
            N2 ==> W2[Web App :3000]
        end
        subgraph BACK["backend_net (internal: true)"]
            W2 ==> DB2[(PostgreSQL :5432<br/>.env + Volume)]
            W2 ==> R2[(Redis :6379<br/>.env Auth)]
        end
    end

    style VULN fill:#1A0D10,stroke:#EF4444,stroke-width:2px,color:#FCA5A5
    style SAFE fill:#0A1C16,stroke:#10B981,stroke-width:2px,color:#6EE7B7
    style FRONT fill:#0F172A,stroke:#38BDF8,stroke-width:1px,color:#93C5FD
    style BACK fill:#161124,stroke:#A78BFA,stroke-width:1px,color:#C4B5FD
    style DB1 fill:#2A1014,stroke:#EF4444,color:#FCA5A5
    style N2 fill:#0B261D,stroke:#10B981,color:#6EE7B7
```

---

## Security Radar & Pen-Test

Click any panel below to inspect the built-in static analysis rules, node catalog, and telemetry engine:

<details open>
<summary><b>🛡️ Security Radar Rules & Auto-Fix Scoring Matrix</b></summary>
<br/>

| Severity | Finding Detected | Score Impact | 1-Click Auto-Fix Action |
| :---: | :--- | :---: | :--- |
| ![CRITICAL](https://img.shields.io/badge/CRITICAL-EF4444?style=flat-square) | **Direct Public Data Store** (`Internet → Postgres / Mongo / Redis / MinIO`) | `-40 pts` | Isolates store on `backend_net` (`internal: true`) behind `Nginx → Web App` |
| ![CRITICAL](https://img.shields.io/badge/CRITICAL-EF4444?style=flat-square) | **Proxy Directly Targeting DB** (`Nginx → Data Store`) | `-30 pts` | Inserts application tier (`Web App`) between Reverse Proxy and Data Store |
| ![WARN](https://img.shields.io/badge/WARNING-F59E0B?style=flat-square) | **Unproxied Web Origin** (`Internet → Web App` directly) | `-25 pts` | Provisions hardened `nginx-proxy` with rate-limiting & security headers |
| ![WARN](https://img.shields.io/badge/WARNING-F59E0B?style=flat-square) | **Hardcoded Credentials** (`useEnv: false`) | `-15 pts` | Switches secrets to `${VAR}` injection & populates `.env.example` |
| ![WARN](https://img.shields.io/badge/WARNING-F59E0B?style=flat-square) | **Ephemeral Stateful Storage** (`useVolume: false`) | `-10 pts` | Attaches named persistent Docker volume so restarts never wipe data |

</details>

<details>
<summary><b>🧩 Explore All 7 Infrastructure Nodes (with Explain Mode)</b></summary>
<br/>

| Node | Default Image / Target | Default Port | Network Tier | Role in Production |
| :--- | :--- | :---: | :--- | :--- |
| **Internet** | `0.0.0.0/0` | `:443` | `PUBLIC` | Untrusted external traffic (ingress-only; inbound wires blocked) |
| **Nginx Proxy** | `nginx:1.27-alpine` | `:80 / :443` | `frontend_net` | Reverse proxy, TLS termination, rate-limiting & HTTP security headers |
| **Web App** | `node:20` / `python:3.12` / `php:8.3` | `:3000` | `front + back` | Application tier bridging public gateway and private internal stores |
| **PostgreSQL** | `postgres:16-alpine` | `:5432` | `backend_net` | Relational SQL database with `.env` vault and named disk volume |
| **MongoDB** | `mongo:7` | `:27017` | `backend_net` | Document NoSQL store isolated on private bridge |
| **Redis** | `redis:7-alpine` | `:6379` | `backend_net` | High-speed in-memory cache with `--requirepass` protection |
| **MinIO / S3** | `minio/minio:latest` | `:9000` | `backend_net` | S3-compatible object storage for uploads, PDFs & media assets |

</details>

<details>
<summary><b>🎯 Live Pen-Test Telemetry Output Example</b></summary>
<br/>

```text
09:42:04 [INFO] Initiating simulated external TCP/HTTP attack trace from 0.0.0.0/0...
09:42:05 [CRIT] CRITICAL BREACH: 0.0.0.0 -> postgres-db:5432 exposed directly. Credentials exfiltrated.
09:42:09 [PASS] Auto-Fix: Provisioned nginx-proxy TLS/WAF gateway.
09:42:09 [PASS] Auto-Fix: Isolated postgres-db behind web-app on backend_net.
09:42:12 [PASS] 403 WAF BLOCKED: nginx-proxy:443 dropped malicious payload; backend_net unreachable.
```

</details>

<details>
<summary><b>📦 Code Engine & Exports — What's Inside the 1-Click .ZIP Bundle?</b></summary>
<br/>

Clicking **`Export .zip`** runs an in-browser, CRC32-verified PKZIP writer (zero server upload) and downloads `wireops-stack.zip`:

```text
wireops-stack.zip
├── compose.yaml     # Valid Docker Compose v2 with internal backend_net & volumes
├── nginx.conf       # Hardened Nginx reverse proxy with limit_req_zone & security headers
├── .env.example     # Auto-generated secret placeholders matching your canvas nodes
├── main.tf          # AWS Terraform HCL (VPC, public/private subnets, EC2, RDS, Redis, S3)
└── README.md        # Ready-to-run deployment commands for Docker & Terraform
```

</details>

<details>
<summary><b>⌨️ Keyboard Shortcuts & Canvas Controls</b></summary>
<br/>

| Action | Control / Shortcut |
| :--- | :--- |
| **Connect two services** | Drag (or click) from right output dot → left input dot |
| **Delete a wire** | Click directly on any wire |
| **Delete selected node** | `Delete` or `Backspace` (or click `×` on node header) |
| **Undo last action** | `Ctrl + Z` (Windows/Linux) or `Cmd + Z` (macOS) |
| **Cancel wiring / deselect** | `Esc` |
| **Pan & Zoom canvas** | Drag empty grid to pan · Mouse wheel or `+` / `-` / `Fit` to zoom |

</details>

---

## Quick Start

No `npm install`, no Docker daemon required to design, no build step. Just open and build:

```bash
# 1. Clone the repository
git clone https://github.com/<your-username>/wireops-studio.git
cd wireops-studio

# 2. Launch directly in your browser (100% offline)
# On Linux:   xdg-open index.html
# On macOS:   open index.html
# On Windows: start index.html

# 3. (Optional) Run the built-in automated verification suite
python3 tests/verify_app.py
```

---

## Deploy Free on GitHub Pages

<details>
<summary><b>🚀 Host Your Own Live Demo at $0 / ₹0 in 60 Seconds (Click to Expand)</b></summary>
<br/>

1. Create a new public repository on GitHub (e.g., `wireops-studio`).
2. Upload all extracted files from this bundle (`index.html`, `README.md`, `assets/`, `LICENSE`, `.nojekyll`, etc.) to the `main` branch.
3. Open your repository **Settings → Pages**.
4. Under **Build and deployment → Source**, choose **Deploy from a branch**.
5. Select **`main`** branch and **`/ (root)`**, then click **Save**.
6. Within ~30 seconds, your live studio goes online at `https://<your-username>.github.io/wireops-studio/`!

> [!NOTE]
> The included `.nojekyll` file ensures GitHub Pages serves `index.html` and `assets/` instantaneously without Jekyll processing overhead.

</details>

---

## Roadmap

- [x] **v1.0** — Matte industrial node canvas, strict loop/cycle guard, pan/zoom & auto-layout
- [x] **v1.0** — Real-time Security Radar (5 audit rules) + 1-click Auto-Fix remediation
- [x] **v1.0** — Animated Pen-Test packet trace + Live Telemetry Console
- [x] **v1.0** — Single-pass syntax highlighter (`compose.yaml`, `nginx.conf`, `.env.example`, `main.tf`)
- [x] **v1.0** — 100% offline UTF-8 CRC32 `.ZIP` exporter + Beginner Explain Mode
- [ ] **v1.1** — Import existing `compose.yaml` files and visualize them onto the canvas
- [ ] **v1.2** — Estimated monthly AWS cost calculator inside Terraform preview
- [ ] **v2.0** — Kubernetes (`Deployment` + `NetworkPolicy`) YAML export mode

---

## Contributing & License

Contributions, bug reports, and new infrastructure node templates are warmly welcome! Check out [CONTRIBUTING.md](./CONTRIBUTING.md) to get started, and run `python3 tests/verify_app.py` before submitting a PR.

Distributed under the **MIT License**. See [LICENSE](./LICENSE) for details.

---

<div align="center">

**If WireOps Studio saved you from writing boilerplate YAML or caught an exposed database, consider giving it a ⭐ on GitHub!**

[![Zero Login](https://img.shields.io/badge/Built_for-Developers_%26_Security_Engineers-10B981?style=flat-square)](#)
[![Offline First](https://img.shields.io/badge/Architecture-Local--First_%C2%B7_Zero_Telemetry-6366F1?style=flat-square)](#)

</div>
