  <div align="center">
    <table>
      <tr>
        <td><img src="./assets/img/logo.png" width="115" alt="PrivSniffer Logo"/></td>
        <td>
          <a href="https://git.io/typing-svg"><img src="https://readme-typing-svg.herokuapp.com?font=Audiowide&size=48&duration=1&pause=10&color=E700FF&vCenter=true&width=340&lines=INSTAGRAM&repeat=true" alt="INSTAGRAM"/></a><br>
          <a href="https://git.io/typing-svg"><img src="https://readme-typing-svg.herokuapp.com?font=Audiowide&size=48&duration=1&pause=20&color=FF0000&vCenter=true&width=310&lines=PrivSniffer&repeat=true" alt="PrivSniffer"/></a>
        </td>
      </tr>
    </table>

    <br>

    <!-- Badges Row 1 -->
    <img alt="Built with Python" src="https://img.shields.io/badge/Built_with-Python-26A5E4?logo=python&logoColor=white&style=plastic" height="30"/> <!-- PYTHON -->
    <img alt="Version" src="https://img.shields.io/github/v/tag/obitouka/InstagramPrivSniffer?sort=semver&label=Version&color=D3FF00&style=plastic" height="30"/> <!-- Version -->
    <a href="https://awesome.re" title="Awesome"><img alt="Awesome" src="https://awesome.re/badge-flat.svg" height="30"/></a> <!-- Awesome -->
    <img alt="Category OSINT" src="https://img.shields.io/badge/Category-OSINT-BD00FF?style=plastic" height="30"/> <!-- Category: OSINT -->
    <img alt="MIT License" src="https://img.shields.io/badge/License-MIT-ff0004.svg?style=plastic" height="30"/> <!-- License: MIT -->  
    <img src="https://img.shields.io/github/stars/obitouka/InstagramPrivSniffer?style=plastic&color=ffffff&labelColor=111111&logo=github" width="150"/> <!-- Stars -->
    <a href="https://t.me/voidologist"><img alt="Telegram" src="https://img.shields.io/badge/Telegram-26A5E4?style=plastic&logo=telegram&logoColor=white" width="135"/></a><!-- Telegram -->
    <a href="https://github.com/obitouka"><img alt="GitHub Profile" src="https://img.shields.io/badge/GitHub-111111?style=plastic&logo=github&logoColor=FF0000" width="103"/></a> <!-- Github -->
    <a href="mailto:obitouka@protonmail.com"><img alt="ProtonMail" src="https://img.shields.io/badge/ProtonMail-782DFF?style=plastic&logo=protonmail&logoColor=white" width="135"/></a> <!-- ProtonMail -->
    <img alt="GitHub forks" src="https://img.shields.io/github/forks/obitouka/InstagramPrivSniffer?style=plastic&color=ffffff&labelColor=111111&logo=github" width="145"/> <!-- Forks -->
    
  </div>

  ---

  ## Web Version (Zero Setup)

  > [!TIP]
  > **Skip PC setup — run instantly on Mobile or PC with zero downloads and get extra features.**

  | Feature | Web & Mobile Version | CLI Mode (PC) |
  | :--- | :--- | :--- |
  | **Platform** | Mobile & PC | PC Only |
  | **Setup** | Zero setup — join **[Telegram Channel](https://t.me/+FqNdm-eBaus0OWRh)** | See **[CLI Installation](#cli-installation)** |
  | **Private Profiles** | Collaborated posts & **20–80 following list** | Collaborated posts only |
  | **Public Profiles** | **Anonymous stories** | Not supported |
  | **Demerit** | Runs only on Sat & Sun | **Run anytime** |

  ## Previews

  <table>
    <tr>
      <th align="center">CLI Mode (PC only)</th>
      <th align="center">Web Version (Mobile/PC)</th>
    </tr>
    <tr>
      <td align="center" valign="middle">
        <img src="./assets/img/sample.png" alt="Instagram PrivSniffer CLI Example" width="720"/>
      </td>
      <td align="center" valign="middle">
        <img src="./assets/img/web-mobile.jpg" alt="Instagram PrivSniffer Mobile & Web UI" width="420"/>
      </td>
    </tr>
  </table>

  ---

  ## Disclaimer & Proof of Concept

  > [!IMPORTANT]
  > **Reported:** 29/06/2025 &nbsp;|&nbsp; **Meta Reply:** 01/07/2025 &nbsp;|&nbsp; **Created:** 09/07/2025
  >
  > I discovered an endpoint that reveals posts from a private Instagram account made in collaboration with public accounts. After reporting this to Meta's Bug Bounty Program, Meta confirmed it is **intended behavior** under Instagram's [Collaboration feature](https://help.instagram.com/3526836317546926). Therefore, this is **not a vulnerability**.

  <details>
  <summary>View Meta BBP Response (POC)</summary>
  <br>
  <img src="https://github.com/obitouka/InstagramPrivSniffer/blob/main/assets/POC/MetaResponce.png" alt="Meta POC Response"/>
  </details>

  > [!CAUTION]
  > **Created strictly for educational, research and digital investigation purposes. The developer is not responsible for any misuse.**
  >
  > For any legal concerns regarding this project, please contact me directly before taking action (see the "Issues Guide" in [CONTRIBUTING.md](https://github.com/obitouka/InstagramPrivSniffer/blob/main/.github/CONTRIBUTING.md#issues-guide)).

  ---

  ## CLI Features

  - Assist Cyber investigators to view private account posts which is revealed via collaborating with public account.
  - Download & save media

  ## CLI Installation

  1. **Get the source code**

    - **Clone the repository (recommended)**
      ```bash
      git clone https://github.com/obitouka/InstagramPrivSniffer.git
      cd InstagramPrivSniffer
      ```

    - **Or download the [ZIP archive](https://github.com/obitouka/InstagramPrivSniffer/archive/refs/heads/main.zip) and extract it.**
    
  2. **Create a virtual environment**

    **Linux / macOS**
    ```bash
    python3 -m venv .venv
    ```

    **Windows**
    ```bash
    python -m venv .venv
    ```

  3. **Activate the virtual environment**

    **Linux / macOS**
    ```bash
    source .venv/bin/activate
    ```

    **Windows**
    ```bash
    .venv\Scripts\activate
    ```

  4. **Install dependencies**
    ```bash
    python -m pip install -r requirements.txt
    ```

  ## CLI Usage

  > [!NOTE]
  > You have permission to test this tool on the experimental private account [@keyloggerluvr](https://www.instagram.com/keyloggerluvr) as proof that it works.

  - **Show help:**
    ```bash
    python main.py -h
    ```
  - **Fetch private account collaborated post links:**
    ```bash
    python main.py -n keyloggerluvr
    ```
  - **Download and save a post:**
    ```bash
    python main.py -d https://www.instagram.com/keyloggerluvr/p/DL47hX4olz8wRQXBQ4HAaEmba9x7nC9HCSm4M80
    ```

  ---

  ## FAQ

  - **Why does it show "No posts found" even when the account has posts?**
    Please refer to [Issue #14](https://github.com/obitouka/InstagramPrivSniffer/issues/14).

  ## Contributing & Issues

  - To contribute features or bug fixes, read [CONTRIBUTING.md](.github/CONTRIBUTING.md).
  - For questions or bug reports, follow the "Issues Guide" in [CONTRIBUTING.md](https://github.com/obitouka/InstagramPrivSniffer/blob/main/.github/CONTRIBUTING.md#issues-guide).

  ## License

  Licensed under the [MIT License](LICENSE) © 2025 [obitouka](https://github.com/obitouka).
  You are free to use, modify, and distribute this project provided you **give credit and include the original copyright and license notice**.
