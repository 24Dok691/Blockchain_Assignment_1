import json
import os
from datetime import datetime, timezone

from merkle_generated import merkle_root_synthetic
from sha256_generated import sha256_bytes

ZERO_HASH_SUGGESTED = "0" * 64


def header_string_suggested(index_suggested, timestamp_suggested, previous_hash_suggested, merkle_root_suggested, miner_suggested, nonce_suggested):
    return (
        f"{index_suggested}|{timestamp_suggested}|{previous_hash_suggested}|"  
        f"{merkle_root_suggested}|{miner_suggested}|{nonce_suggested}"
    )


def compute_block_hash_suggested(block_data_suggested):
    raw_header_suggested = header_string_suggested(
        block_data_suggested["index"],
        block_data_suggested["timestamp"],
        block_data_suggested["previous_hash"],
        block_data_suggested["merkle_root"],
        block_data_suggested["miner"],
        block_data_suggested["nonce"],
    )
    return sha256_bytes(raw_header_suggested)


class Block_generated:
    def __init__(self, index_suggested, timestamp_suggested, previous_hash_suggested, merkle_root_suggested, miner_suggested, nonce_suggested, records_suggested, block_hash_suggested=""):
        self.index_suggested = index_suggested
        self.timestamp_suggested = timestamp_suggested
        self.previous_hash_suggested = previous_hash_suggested
        self.merkle_root_suggested = merkle_root_suggested
        self.miner_suggested = miner_suggested
        self.nonce_suggested = nonce_suggested
        self.records_suggested = list(records_suggested)
        self.block_hash_suggested = block_hash_suggested

    def to_dict_suggested(self):
        return {
            "index": self.index_suggested,
            "timestamp": self.timestamp_suggested,
            "previous_hash": self.previous_hash_suggested,
            "merkle_root": self.merkle_root_suggested,
            "miner": self.miner_suggested,
            "nonce": self.nonce_suggested,
            "records": self.records_suggested,
            "block_hash": self.block_hash_suggested,
        }


def create_genesis_block_suggested():
    genesis_records_suggested = ["Genesis block: assisted by Gemini"]
    timestamp_suggested = datetime.now(timezone.utc).isoformat()
    root_suggested = merkle_root_synthetic(genesis_records_suggested)
    genesis_dict_suggested = Block_generated(
        index_suggested=0,
        timestamp_suggested=timestamp_suggested,
        previous_hash_suggested=ZERO_HASH_SUGGESTED,
        merkle_root_suggested=root_suggested,
        miner_suggested="genesis_artificial",
        nonce_suggested=0,
        records_suggested=genesis_records_suggested,
    ).to_dict_suggested()
    genesis_dict_suggested["block_hash"] = compute_block_hash_suggested(genesis_dict_suggested)
    return genesis_dict_suggested


class BlockchainStore_generated:
    def __init__(self, file_path_suggested="chain.json"):
        self.file_path_suggested = file_path_suggested
        if not os.path.exists(self.file_path_suggested):
            self.save_suggested({"blocks": [create_genesis_block_suggested()], "waiting_records": []})

    def load_suggested(self):
        if not os.path.exists(self.file_path_suggested):
            data_suggested = {"blocks": [create_genesis_block_suggested()], "waiting_records": []}
            self.save_suggested(data_suggested)
            return data_suggested
        with open(self.file_path_suggested, "r", encoding="utf-8") as handle_suggested:
            return json.load(handle_suggested)

    def save_suggested(self, data_suggested):
        with open(self.file_path_suggested, "w", encoding="utf-8") as handle_suggested:
            json.dump(data_suggested, handle_suggested, indent=2, ensure_ascii=False)

    def add_waiting_record_suggested(self, record_suggested):
        data_suggested = self.load_suggested()
        data_suggested["waiting_records"].append(record_suggested)
        self.save_suggested(data_suggested)
        return data_suggested
