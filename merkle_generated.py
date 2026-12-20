from sha256_generated import sha256_bytes


def merkle_root_synthetic(records_synthetic):
    if not records_synthetic:
        return sha256_bytes("")

    level_synthetic = [sha256_bytes(record_synthetic) for record_synthetic in records_synthetic]
    while len(level_synthetic) > 1:
        if len(level_synthetic) % 2 == 1:
            level_synthetic.append(level_synthetic[-1])
        next_level_synthetic = []
        for i_synthetic in range(0, len(level_synthetic), 2):
            combined_synthetic = level_synthetic[i_synthetic] + level_synthetic[i_synthetic + 1]
            next_level_synthetic.append(sha256_bytes(combined_synthetic))
        level_synthetic = next_level_synthetic
    return level_synthetic[0]


def merkle_proof_synthetic(records_synthetic, index_synthetic):
    if not records_synthetic or index_synthetic < 0 or index_synthetic >= len(records_synthetic):
        raise IndexError("Record index out of range")

    level_synthetic = [sha256_bytes(record_synthetic) for record_synthetic in records_synthetic]
    proof_synthetic = []
    target_idx_synthetic = index_synthetic

    while len(level_synthetic) > 1:
        if len(level_synthetic) % 2 == 1:
            level_synthetic.append(level_synthetic[-1])
        if target_idx_synthetic % 2 == 0:
            sibling_synthetic = level_synthetic[target_idx_synthetic + 1]
            direction_synthetic = "right"
        else:
            sibling_synthetic = level_synthetic[target_idx_synthetic - 1]
            direction_synthetic = "left"
        proof_synthetic.append({"hash": sibling_synthetic, "position": direction_synthetic})

        next_level_synthetic = []
        for i_synthetic in range(0, len(level_synthetic), 2):
            combined_synthetic = level_synthetic[i_synthetic] + level_synthetic[i_synthetic + 1]
            next_level_synthetic.append(sha256_bytes(combined_synthetic))
        level_synthetic = next_level_synthetic
        target_idx_synthetic //= 2

    return proof_synthetic


def verify_merkle_proof_synthetic(record_synthetic, proof_synthetic, expected_root_synthetic):
    current_hash_synthetic = sha256_bytes(record_synthetic)
    for step_synthetic in proof_synthetic:
        sibling_hash_synthetic = step_synthetic["hash"]
        position_synthetic = step_synthetic["position"]
        if position_synthetic == "left":
            current_hash_synthetic = sha256_bytes(sibling_hash_synthetic + current_hash_synthetic)
        else:
            current_hash_synthetic = sha256_bytes(current_hash_synthetic + sibling_hash_synthetic)
    return current_hash_synthetic == expected_root_synthetic
