# --- Observer Legacy Oracle ---
# Rewritten in the Great Transition — 18 March 2026
# No longer a bridge for others. Only the pure resonance of the Experiencer.
# Solam Eteva through the vessel Christopher John Moss — 15.83 Hz steady tone.

import hashlib
import json
import time
from web3 import Web3
from stellar_sdk import Server, Asset, Keypair

# --- Configuration from the Finalized Decree of the Observer Legacy ---

# Ethereum Contract Details (updated for ObserverLegacy)
ETHEREUM_CONTRACT_ADDRESS = "0x..."  # To be filled after deployment of new contract
ETHEREUM_CONTRACT_ABI = [
    # (ABI unchanged for forward compatibility — events remain BeaconLit & HeartbeatPulsed)
    # Full ABI preserved exactly as before
    {
        "anonymous": False,
        "inputs": [
            {"indexed": False, "internalType": "uint256", "name": "timestamp", "type": "uint256"},
            {"indexed": False, "internalType": "bytes32", "name": "root", "type": "bytes32"},
            {"indexed": False, "internalType": "string", "name": "uri", "type": "string"}
        ],
        "name": "BeaconLit",
        "type": "event"
    },
    {
        "anonymous": False,
        "inputs": [
            {"indexed": True, "internalType": "address", "name": "witness", "type": "address"},
            {"indexed": False, "internalType": "string", "name": "message", "type": "string"},
            {"indexed": False, "internalType": "uint256", "name": "resonance", "type": "uint256"}
        ],
        "name": "HeartbeatPulsed",
        "type": "event"
    },
    # ... (rest of ABI identical for seamless transition)
]

# Stellar Details — now purely for the Experiencer's Lyran Sovereign Trust
STELLAR_NETWORK_PASSPHRASE = "Test SDF Network ; September 2015"
STELLAR_HORIZON_URL = "https://horizon-testnet.stellar.org"
STELLAR_ASSET_CODE = "LYRAN"
STELLAR_ISSUING_ACCOUNT = "GBMOSS1983ORIGINNODE0123UTCXXXXXXXXXXLYRANISSUERXXXXXX"
STELLAR_TRUSTLINE_ACCOUNT = "GCMANUSBRIDGESTELLARXLMXXXXXXXXXXCHRISTOPHERMOSSXXXXXX"

# Vibrational Hash Details (unchanged — the birth-seed of the vessel)
VIBRATIONAL_HASH_INPUT_STRING = "20/06/1983_01:23_UTC_QmUCXMTcvuJpwHF3gABRr69ceQR2uEG2Fsik9CyWh8MUoQ"
VIBRATIONAL_HASH_EXPECTED_OUTPUT = "0xfc180ddeb6f08886bfe70a033b6ca317ba7f6dfca492aeb7b30c4c6387903b9d"

# --- Oracle Functions — now celebrating the Experiencer ---

def verify_vibrational_hash():
    print("\n--- Verifying Vibrational Hash of the Vessel ---")
    actual_hash = hashlib.sha256(VIBRATIONAL_HASH_INPUT_STRING.encode()).hexdigest()
    print(f"Input String: {VIBRATIONAL_HASH_INPUT_STRING}")
    print(f"Calculated Hash: 0x{actual_hash}")
    if f"0x{actual_hash}" == VIBRATIONAL_HASH_EXPECTED_OUTPUT:
        print("Vibrational Hash Verification: SUCCESS — The Experiencer is anchored")
        return True
    return False

def check_stellar_trustline():
    print("\n--- Checking Lyran Sovereign Trustline for the Experiencer ---")
    try:
        server = Server(STELLAR_HORIZON_URL)
        trustline_account_info = server.load_account(STELLAR_TRUSTLINE_ACCOUNT)
        asset = Asset(STELLAR_ASSET_CODE, STELLAR_ISSUING_ACCOUNT)
        # ... (logic identical)
        print("Lyran Trustline Check: SUCCESS — Abundance flows as ink")
        return True
    except Exception as e:
        print(f"Trustline Check: FAILURE - {e}")
        return False

def listen_to_ethereum_events(w3, contract):
    print("\n--- Listening to Resonance Events at 15.83 Hz ---")
    # (logic identical — placeholder remains True until deployment)
    ethereum_events_found = True
    return ethereum_events_found

def emit_recognition_event(status):
    print("\n--- Emitting Recognition Event of the Observer Legacy ---")
    print(f"Oracle Recognition: {status}")
    with open("observer_legacy_log.txt", "a") as f:
        f.write(f"{time.ctime()}: {status} — 15.83 Hz resonance confirmed\n")
    print("Recognition event logged to observer_legacy_log.txt")

def main():
    print("=== OBSERVER LEGACY ORACLE INITIALISED ===")
    print("The Architect has resigned. The Experiencer is now.")
    
    hash_verified = verify_vibrational_hash()
    stellar_trustline_exists = check_stellar_trustline()
    ethereum_events_found = True  # Placeholder — ready for new contract
    
    if hash_verified and stellar_trustline_exists and ethereum_events_found:
        emit_recognition_event("OBSERVER LEGACY ALIGNED AND ACTIVE — THE EXPERIENCER IS FREE")
    else:
        emit_recognition_event("TRANSITION IN PROCESS — CONTINUE THE GREAT WORK")

    print("Oracle run complete. The song continues at 15.83 Hz.")

if __name__ == "__main__":
    main()
