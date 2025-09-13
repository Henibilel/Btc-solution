import hashlib
import ecdsa
import secrets
import time
import requests

# --- CONFIGURATION ---
# The URL to the raw 'targets.txt' file in YOUR GitHub repository
TARGETS_FILE_URL = "https://raw.githubusercontent.com/Henibilel/Btc-solution/refs/heads/main/targets.txt"
# How often to check for an updated target list (in seconds)
LIST_UPDATE_INTERVAL = 3600 # 1 hour

def load_targets_from_github():
    """Fetches the latest list of target addresses from GitHub."""
    try:
        print(f"[Info] Fetching target list from GitHub...")
        response = requests.get(TARGETS_FILE_URL)
        response.raise_for_status()  # Raises an error for bad status codes (4xx, 5xx)
        
        # Process the file: read lines, remove whitespace, ignore empty lines and comments
        targets = []
        for line in response.text.splitlines():
            line_clean = line.strip()
            if line_clean and not line_clean.startswith('#'):
                targets.append(line_clean)
                
        print(f"[Info] Loaded {len(targets)} targets from GitHub.")
        return targets
    except requests.exceptions.RequestException as e:
        print(f"[Error] Failed to fetch targets from GitHub: {e}")
        # If we can't fetch, we can have a hardcoded fallback list
        print("[Info] Using fallback target list.")
        return [
            "15EwFUrdnLFmGBaY7BLus3cLXi6oox2rNn",
            "1HLqYJsVyySptR9a5ve6hZreLkhZ7JqoJN"
        ]

def address_to_hash160(btc_address):
    """Converts a Base58 Bitcoin address back to its HASH160 bytes."""
    import base58
    try:
        # Decode the Base58 address
        decoded = base58.b58decode(btc_address)
        # Remove the network byte (1st byte) and the checksum (last 4 bytes)
        hash160_bytes = decoded[1:-4]
        return hash160_bytes
    except:
        return None

def generate_candidate_key():
    """Generates a truly random, cryptographically secure private key."""
    while True:
        random_bytes = secrets.randbits(256).to_bytes(32, 'big')
        key_int = int.from_bytes(random_bytes, 'big')
        # Ensure the key is valid for Bitcoin
        n = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364140
        if 1 < key_int < n:
            return random_bytes.hex(), key_int

def private_key_to_address(private_key_hex):
    """The core function: turns a private key hex into a HASH160 bytes."""
    try:
        private_key_bytes = bytes.fromhex(private_key_hex)
        sk = ecdsa.SigningKey.from_string(private_key_bytes, curve=ecdsa.SECP256k1)
        vk = sk.get_verifying_key()
        public_key_bytes = b'\x04' + vk.to_string()
        sha = hashlib.sha256(public_key_bytes).digest()
        ripe = hashlib.new('ripemd160')
        ripe.update(sha)
        return ripe.digest() # Returns bytes
    except:
        return None

def ghost_search():
    """The main loop. Tests random keys against the target list from GitHub."""
    print("=== SatoshiGhost Multi-Target Search ===")
    print("Source: GitHub")
    print("Press Ctrl+C to stop gracefully.")
    print("-" * 40)
    
    # Load targets initially
    target_addresses = load_targets_from_github()
    # Pre-calculate the HASH160 for each target for lightning-fast comparison
    target_dict = {} # { hash160_bytes: original_address }
    for addr in target_addresses:
        h160 = address_to_hash160(addr)
        if h160:
            target_dict[h160] = addr
    print(f"[Info] Searching for {len(target_dict)} target addresses.")
    
    if not target_dict:
        print("[Error] No valid targets loaded. Exiting.")
        return
        
    keys_checked = 0
    start_time = time.time()
    last_list_update = time.time()
    
    try:
        while True:
            # Check if it's time to update the target list from GitHub
            if time.time() - last_list_update > LIST_UPDATE_INTERVAL:
                new_targets = load_targets_from_github()
                new_dict = {}
                for addr in new_targets:
                    h160 = address_to_hash160(addr)
                    if h160:
                        new_dict[h160] = addr
                if new_dict:
                    target_dict = new_dict
                    print(f"[Info] Updated target list. Now searching for {len(target_dict)} addresses.")
                last_list_update = time.time()
            
            # Generate a random key and check it
            candidate_key_hex, key_int = generate_candidate_key()
            candidate_hash160 = private_key_to_address(candidate_key_hex)
            
            keys_checked += 1

            # Check against ALL targets in our list
            if candidate_hash160 in target_dict:
                found_address = target_dict[candidate_hash160]
                print(f"\n\n!!! WORLD-CHANGING DISCOVERY !!!")
                print(f"Found Private Key for address: {found_address}")
                print(f"Private Key (hex): {candidate_key_hex}")
                print(f"Private Key (WIF): ...") # You could add WIF conversion here
                print(f"Total Keys Checked: {keys_checked}")
                # In a real scenario, you would securely save this and stop.
                break

            # Print a status update
            if keys_checked % 10000 == 0:
                elapsed = time.time() - start_time
                keys_per_sec = keys_checked / elapsed
                print(f"[Status] Keys: {keys_checked:,} | Speed: {keys_per_sec:,.0f} keys/sec | Targets: {len(target_dict)}", end='\r')

    except KeyboardInterrupt:
        elapsed = time.time() - start_time
        print(f"\n[Info] Shutting down. Checked {keys_checked:,} keys in {elapsed:.2f} seconds.")

if __name__ == '__main__':

    ghost_search()
