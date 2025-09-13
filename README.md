🔍 BTC Solution: Maximum Speed Key Search

Join the world's fastest distributed search for Bitcoin private keys. This project harnesses the power of volunteer computing to cryptographically search for the private keys of known, unspent Satoshi-era Bitcoin addresses.

https://img.shields.io/badge/Python-3.8%2B-blue https://img.shields.io/badge/License-MIT-green.svg

🚀 Overview

btc-solver is a highly optimized Python application that performs a cryptographically secure random search through the Bitcoin key space. It targets a curated list of addresses (like those from the Patoshi pattern) that are believed to belong to Satoshi Nakamoto and have never been spent.

The script is designed for maximum speed and ease of use. It automatically synchronizes with this GitHub repository to get the latest list of target addresses, turning any computer into a powerful search node in a global network.

⚡ Features

· ⚡ Blazing Fast Search: Optimized cryptographic routines for maximum keys-per-second performance.
· 🎯 Multi-Target Support: Simultaneously checks thousands of potential Satoshi addresses.
· 🌐 Decentralized & Self-Updating: Automatically pulls the latest target list from GitHub. No central server needed.
· 🔒 Safe & Transparent: Open-source code. Runs locally on your machine. No data is sent out; only the latest target list is fetched.
· 🤖 Easy to Use: A single command starts the search. No configuration needed.

📋 Target Addresses

The search focuses on historically significant addresses, primarily from the early days of Bitcoin (2009-2010). The current target list includes addresses from the well-researched Patoshi pattern, known for their distinct mining characteristics.

You can view and contribute to the list of targets in targets.txt.

🛠️ Installation & Usage

Getting started is simple. Join the search in under a minute.

Prerequisites

· Python 3.8 or newer (Download here)
· The pip package manager (usually comes with Python)

Step 1: Get the Code

Option A: Clone the Repository (Recommended for Developers)

```bash
git clone https://github.com/Henibilel/btc-solution.git
cd btc-Solution
```

Option B: Download the Script Simply download thebtc_solver.py file directly to your computer.

Step 2: Install Dependencies

The script requires a few Python libraries. Install them with pip:

```bash
pip install ecdsa base58 requests
```

Step 3: Run the Solver

Launch the script. It will handle everything else automatically.

```bash
python btc.py
```

That's it! Your computer is now contributing to the search. The terminal will show your current search speed and total keys checked.

📊 Performance Tips

· CPU Power: The search speed is directly proportional to your CPU's single-thread performance.
· Run Idle: For best results, run the script when your computer is idle (e.g., overnight).
· Cloud Instances: Consider running on cloud compute instances (AWS EC2, Google Cloud, etc.) for dedicated power.
· Multiple Instances: You can run multiple copies of the script to utilize all CPU cores.
