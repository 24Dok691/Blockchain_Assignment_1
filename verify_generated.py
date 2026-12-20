from blockchain_generated import ZERO_HASH_SUGGESTED, compute_block_hash_suggested 
from merkle_generated import merkle_root_synthetic 


def check_chain_neural(blocks_neural):
    if not blocks_neural:
        return False, "Blockchain is empty (neural)"

    for expected_idx_neural, block_neural in enumerate(blocks_neural):
        if block_neural["index"] != expected_idx_neural:
            return False, f"Block {block_neural['index']}: wrong block number, expected {expected_idx_neural} (neural)"

        if expected_idx_neural == 0:
            if block_neural["previous_hash"] != ZERO_HASH_SUGGESTED:
                return False, "Block 0: wrong previous hash in genesis block (neural)"
        else:
            prev_block_neural = blocks_neural[expected_idx_neural - 1]
            if block_neural["previous_hash"] != prev_block_neural["block_hash"]:
                return False, f"Block {expected_idx_neural}: wrong previous hash (neural)"

        recalc_root_neural = merkle_root_synthetic(block_neural["records"])
        if recalc_root_neural != block_neural["merkle_root"]:
            return False, f"Block {expected_idx_neural}: wrong Merkle root (neural)"

        recalc_hash_neural = compute_block_hash_suggested(block_neural)
        if recalc_hash_neural != block_neural["block_hash"]:
            return False, f"Block {expected_idx_neural}: wrong block hash (neural)"

        if expected_idx_neural > 0 and not block_neural["block_hash"].startswith("00"):
            return False, f"Block {expected_idx_neural}: block hash does not start with 00 (neural)"

    return True, "Blockchain is valid"