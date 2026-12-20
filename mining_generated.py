from datetime import datetime, timezone 

from blockchain_generated import Block_generated, compute_block_hash_suggested
from merkle_generated import merkle_root_synthetic 

GEN_DIFFICULTY_PREFIX = "00"
GEN_BLOCK_REWARD = 50


def gen_mine_next_block(store_obj, miner_name):
    gen_data = store_obj.load_suggested()
    gen_blocks = gen_data["blocks"]
    gen_waiting = gen_data["waiting_records"]

    gen_reward_record = f"reward (generated) -> {miner_name}: {GEN_BLOCK_REWARD}"
    gen_records = [gen_reward_record] + list(gen_waiting)
    gen_merkle_root = merkle_root_synthetic(gen_records)
    gen_previous_hash = gen_blocks[-1]["block_hash"]
    gen_index = len(gen_blocks)
    gen_timestamp = datetime.now(timezone.utc).isoformat()

    gen_nonce = 0
    gen_block_dict = Block_generated(
        index_suggested=gen_index,
        timestamp_suggested=gen_timestamp,
        previous_hash_suggested=gen_previous_hash,
        merkle_root_suggested=gen_merkle_root,
        miner_suggested=miner_name,
        nonce_suggested=gen_nonce,
        records_suggested=gen_records,
    ).to_dict_suggested()

    while True:
        gen_block_dict["nonce"] = gen_nonce
        gen_candidate_hash = compute_block_hash_suggested(gen_block_dict)
        if gen_candidate_hash.startswith(GEN_DIFFICULTY_PREFIX):
            gen_block_dict["block_hash"] = gen_candidate_hash
            break
        gen_nonce += 1

    gen_blocks.append(gen_block_dict)
    gen_data["waiting_records"] = []
    store_obj.save_suggested(gen_data)
    return gen_block_dict
