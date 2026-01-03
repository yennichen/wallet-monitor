# 🛡️ High-Risk Wallet Monitoring Script

[![Python](https://img.shields.io/badge/Python-3.9%2B-blue)](https://www.python.org/)
[![License](https://img.shields.io/badge/license-MIT-green)](./LICENSE)

## 📖 Overview

An automated surveillance tool designed to monitor specific cryptocurrency wallets (e.g., hacker addresses, whales, or corporate treasuries) in real-time. It tracks on-chain balance changes on the Ethereum network and instantly dispatches alerts via a Telegram Bot.

This project demonstrates skills in **API Integration**, **Automated Scripting**, and **DevOps practices** (Environment Variable Management).

## ✨ Key Features

* **Real-time Tracking:** Polls the Ethereum blockchain for balance updates every 60 seconds.
* **Instant Alerts:** Sends push notifications with transaction details (Inflow/Outflow) to Telegram.
* **Smart Formatting:** Converts Wei to ETH and calculates exact balance differences.
* **Secure:** Uses `.env` configuration to protect sensitive API keys.

## 🛠️ Tech Stack

* **Language:** Python 3
* **Data Provider:** Etherscan API
* **Notification Service:** Telegram Bot API
* **Libraries:** `requests`, `python-dotenv`

## 🚀 Getting Started

### Prerequisites
* Python 3.x installed
* An Etherscan API Key (Free tier works)
* A Telegram Bot Token & Chat ID

### Installation

1.  **Clone the repository**
    ```bash
    git clone [https://github.com/your-username/wallet-monitor.git](https://github.com/your-username/wallet-monitor.git)
    cd wallet-monitor
    ```

2.  **Install dependencies**
    ```bash
    pip install -r requirements.txt
    ```

3.  **Configuration**
    Create a `.env` file in the root directory:
    ```bash
    touch .env
    # Or manually create a text file named .env
    ```
    Open the `.env` file and add your credentials:
    ```ini
    ETHERSCAN_API_KEY=your_etherscan_api_key_here
    TELEGRAM_BOT_TOKEN=your_telegram_bot_token_here
    TELEGRAM_CHAT_ID=your_chat_id_here
    TARGET_WALLET=0x_wallet_address_to_monitor
    ```

### Usage

Run the monitoring script:
```bash
python monitor.py


* You should see a "System Started" message in your terminal. The script will now run continuously until you stop it (Ctrl+C).