import os
import time
import requests
from dotenv import load_dotenv
from datetime import datetime

# Load environment variables for security
load_dotenv()

# Configuration
ETH_API_KEY = os.getenv("ETHERSCAN_API_KEY")
BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")
WALLET_ADDRESS = os.getenv("TARGET_WALLET")
CHECK_INTERVAL = 60  # Time in seconds

def get_eth_balance(address):
    """
    Fetches the current ETH balance from Etherscan API.
    Returns balance in ETH (float) or None if request fails.
    """
    #url = f"https://api.etherscan.io/api?module=account&action=balance&address={address}&tag=latest&apikey={ETH_API_KEY}"
    url = f"https://api.etherscan.io/v2/api?chainid=1&module=account&action=balance&address={address}&tag=latest&apikey={ETH_API_KEY}"

    try:
        response = requests.get(url, timeout=10)
        data = response.json()

        # print(f"🔍 DEBUG: {data}")
        
        if data['status'] == '1':
            # Convert Wei to ETH (1 ETH = 10^18 Wei)
            return int(data['result']) / 10**18
        else:
            print(f"Error from API: {data['message']}")
            return None
    except Exception as e:
        print(f"Connection Error: {e}")
        return None

def send_telegram_alert(message):
    """
    Sends a notification message to the configured Telegram Chat.
    """
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    payload = {
        "chat_id": CHAT_ID,
        "text": message,
        "parse_mode": "Markdown"
    }
    try:
        requests.post(url, json=payload)
    except Exception as e:
        print(f"Failed to send alert: {e}")

def main():
    print(f"[{datetime.now()}] System Started. Monitoring: {WALLET_ADDRESS}")
    
    # Initialize previous balance
    previous_balance = get_eth_balance(WALLET_ADDRESS)
    
    if previous_balance is None:
        print("Failed to fetch initial balance. Exiting...")
        return

    print(f"Initial Balance: {previous_balance:.4f} ETH")
   
    while True:
        time.sleep(CHECK_INTERVAL)
        current_balance = get_eth_balance(WALLET_ADDRESS)

        if current_balance is None:
            continue

        # Check for balance changes
        if current_balance != previous_balance:
            diff = current_balance - previous_balance
            txn_type = "🟢 DEPOSIT" if diff > 0 else "🔴 WITHDRAWAL"
            
            alert_msg = (
                f"🚨 **WALLET ALERT** 🚨\n\n"
                f"**Type:** {txn_type}\n"
                f"**Amount:** {diff:+.4f} ETH\n"
                f"**New Balance:** {current_balance:.4f} ETH\n"
                f"**Time:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"
            )
            
            print(alert_msg)
            send_telegram_alert(alert_msg)
            
            # Update state
            previous_balance = current_balance
        else:
            print(f"[{datetime.now().strftime('%H:%M:%S')}] No change. Balance: {current_balance:.4f} ETH")

if __name__ == "__main__":
    main()