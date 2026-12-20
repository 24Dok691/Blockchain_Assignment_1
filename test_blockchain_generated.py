import os
import tempfile
import unittest

from blockchain_generated import BlockchainStore_generated
from merkle_generated import merkle_proof_synthetic, merkle_root_synthetic, verify_merkle_proof_synthetic
from mining_generated import gen_mine_next_block
from sha256_generated import avalanche_diff, sha256_bytes
from verify_generated import check_chain_neural


class TestBlockchain_generated(unittest.TestCase):
    def test_sha256_vectors_artificial(self):
        self.assertEqual(
            sha256_bytes(""),
            "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
        )
        self.assertEqual(
            sha256_bytes("abc"),
            "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad",
        )

    def test_avalanche_effect_artificial(self):
        diff_artificial = avalanche_diff("hello", "hellp")
        self.assertGreater(diff_artificial["changed_bits"], 80)
        self.assertEqual(diff_artificial["total_bits"], 256)

    def test_merkle_root_vectors_artificial(self):
        self.assertEqual(
            merkle_root_synthetic(["a", "b"]),
            "62af5c3cb8da3e4f25061e829ebeea5c7513c54949115b1acc225930a90154da",
        )
        self.assertEqual(
            merkle_root_synthetic(["a", "b", "c"]),
            "0bdf27bf7ec894ca7cadfe491ec1a3ece840f117989e8c5e9bd7086467bf6c38",
        )

    def test_merkle_single_record_artificial(self):
        self.assertEqual(merkle_root_synthetic(["only"]), sha256_bytes("only"))

    def test_merkle_proof_artificial(self):
        records_artificial = ["a", "b", "c"]
        root_artificial = merkle_root_synthetic(records_artificial)
        proof_artificial = merkle_proof_synthetic(records_artificial, 1)
        self.assertTrue(verify_merkle_proof_synthetic("b", proof_artificial, root_artificial))
        self.assertFalse(verify_merkle_proof_synthetic("x", proof_artificial, root_artificial))

    def test_mining_and_verify_artificial(self):
        with tempfile.TemporaryDirectory() as tmpdir_artificial:
            path_artificial = os.path.join(tmpdir_artificial, "chain.json")
            store_artificial = BlockchainStore_generated(path_artificial)
            store_artificial.add_waiting_record_suggested("Alice -> Bob: 30")
            block1_artificial = gen_mine_next_block(store_artificial, "Miner1_artificial")
            self.assertEqual(block1_artificial["records"][0], "reward (generated) -> Miner1_artificial: 50")
            self.assertTrue(block1_artificial["block_hash"].startswith("00"))

            data_artificial = store_artificial.load_suggested()
            self.assertEqual(data_artificial["waiting_records"], [])
            valid_artificial, msg_artificial = check_chain_neural(data_artificial["blocks"])
            self.assertTrue(valid_artificial)
            self.assertEqual(msg_artificial, "Blockchain is valid")

            tampered_blocks_artificial = [dict(b) for b in data_artificial["blocks"]]
            tampered_blocks_artificial[1]["records"] = list(tampered_blocks_artificial[1]["records"])
            tampered_blocks_artificial[1]["records"][1] = "Alice -> Bob: 999"
            valid_tampered_artificial, msg_tampered_artificial = check_chain_neural(tampered_blocks_artificial)
            self.assertFalse(valid_tampered_artificial)
            self.assertIn("Block 1: wrong Merkle root (neural)", msg_tampered_artificial)


if __name__ == "__main__":
    unittest.main()