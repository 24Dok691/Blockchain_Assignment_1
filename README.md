# Blockchain Technologies 1: Assignment 1

## Warning: Learning Project Only
This code is simplified and has not been audited. **Never use it for real data or real money.**

- `sha256_generated.py` 
- `merkle_generated.py` 
- `blockchain_generated.py` 
- `mining_generated.py`
- `verify_generated.py`
- `client_generated.py` 
- `test_blockchain_generated.py`

## How to Run

### Run unit tests
```bash
python3 -m unittest -v test_blockchain_generated.py
```

### Run the SHA-256 test vectors & avalanche demo
```bash
python3 sha256_generated.py
```

### Run two console clients sharing the same file
Terminal 1:
```bash
python3 client_generated.py Miner1_artificial chain.json
```

Terminal 2:
```bash
python3 client_generated.py Miner2_artificial chain.json
```
