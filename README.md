<div align="center">
  <h1>🔐 CyberVault CLI</h1>
  <p><b>A zero-knowledge, cyberpunk-styled CLI password generator and SHA-256 hash verifier for developers.</b></p>

  <!-- Quick Download Badges -->
  <p>
    <a href="https://github.com/garden-36/cybervault-cli/releases/download/v1.0.0/CyberVault-Setup.msi">
      <img src="https://shields.io" alt="Download MSI" />
    </a>
    <a href="https://github.com/garden-36/cybervault-cli/releases/download/v1.0.0/install.ps1">
      <img src="https://shields.io" alt="Download PS1" />
    </a>
  </p>

  <p>
    <img src="https://shields.io" alt="License" />
  </p>
</div>

---

### 📥 Quick Install (Windows)

* **MSI Installer:** Download [`CyberVault-Setup.msi`](https://github.com/garden-36/cybervault-cli/releases/download/v1.0.0/CyberVault-Setup.msi) and run the setup wizard.
* **PowerShell Script (`.ps1`):** Download [`install.ps1`](https://github.com/garden-36/cybervault-cli/releases/download/v1.0.0/install.ps1) directly or run this one-liner in PowerShell:
  ```powershell
  irm https://github.com | iex
  ```

---

### 🚀 Features
- **Cryptographic Keygen:** Uses Python's `secrets` module to generate high-entropy keys offline.
- **Instant SHA-256 Fingerprints:** Compute cryptographic hashes directly from your terminal.
- **Zero Telemetry:** 100% local execution with no external network requests.

---

### 🛠️ Manual Installation (From Source)

```bash
git clone https://github.com/garden-36/cybervault-cli/releases/
cd cybervault-cli
pip install -r requirements.txt
python src/main.py keygen
```

---

### 💻 Usage Examples

```bash
# Generate a 24-character cryptographic key
cybervault keygen

# Generate a custom 32-character key
cybervault keygen --length 32

# Compute SHA-256 hash of a string
cybervault hash "my-secret-payload"
```

---

### 📄 License
Distributed under the MIT License. See `LICENSE` for more information.
