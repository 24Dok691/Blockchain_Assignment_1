
import sys

from blockchain_generated import BlockchainStore_generated 
from merkle_generated import merkle_proof_synthetic, verify_merkle_proof_synthetic 
from mining_generated import gen_mine_next_block 
from verify_generated import check_chain_neural 


def auto_print_menu(author_auto, miner_auto, file_path_auto, block_count_auto):
    print(f"\n=== My Blockchain ===   author: {author_auto}   interface: automatic")
    print(f"Miner: {miner_auto}   file: {file_path_auto}   blocks: {block_count_auto}")
    print("1. Add a record")
    print("2. Show waiting records")
    print("3. Mine")
    print("4. Verify")
    print("5. Show blocks and block details")
    print("6. Check a record with a Merkle proof")
    print("0. Exit")



def auto_show_waiting(store_auto):
    data_auto = store_auto.load_suggested()
    waiting_auto = data_auto["waiting_records"]
    if not waiting_auto:
        print("No waiting records.")
        return
    for idx_auto, rec_auto in enumerate(waiting_auto):
        print(f"  [{idx_auto}] {rec_auto}")


def auto_show_blocks(store_auto):
    data_auto = store_auto.load_suggested()
    for blk_auto in data_auto["blocks"]:
        print(f"\nBlock #{blk_auto['index']}")
        print(f"  Timestamp:     {blk_auto['timestamp']}")
        print(f"  Miner:         {blk_auto['miner']}")
        print(f"  Previous hash: {blk_auto['previous_hash']}")
        print(f"  Merkle root:   {blk_auto['merkle_root']}")
        print(f"  Nonce:         {blk_auto['nonce']}")
        print(f"  Block hash:    {blk_auto['block_hash']}")
        print("  Records:")
        for idx_auto, rec_auto in enumerate(blk_auto["records"]):
            print(f"    [{idx_auto}] {rec_auto}")


def auto_check_merkle_proof(store_auto):
    data_auto = store_auto.load_suggested()
    blocks_auto = data_auto["blocks"]
    try:
        blk_num_auto = int(input("Block number: ").strip())
    except ValueError:
        print("Invalid block number.")
        return
    if blk_num_auto < 0 or blk_num_auto >= len(blocks_auto):
        print("Block not found.")
        return
    block_auto = blocks_auto[blk_num_auto]
    for idx_auto, rec_auto in enumerate(block_auto["records"]):
        print(f"  [{idx_auto}] {rec_auto}")
    try:
        rec_idx_auto = int(input("Record index: ").strip())
    except ValueError:
        print("Invalid record index.")
        return
    try:
        proof_auto = merkle_proof_synthetic(block_auto["records"], rec_idx_auto)
    except IndexError:
        print("Record index out of range.")
        return
    chosen_auto = input(f"Record text to verify (press Enter for '{block_auto['records'][rec_idx_auto]}'): ").strip()
    if not chosen_auto:
        chosen_auto = block_auto["records"][rec_idx_auto]
    valid_auto = verify_merkle_proof_synthetic(chosen_auto, proof_auto, block_auto["merkle_root"])
    print("Merkle proof steps:")
    for step_auto in proof_auto:
        print(f"  - {step_auto['position']}: {step_auto['hash']}")
    print("Result:", "VALID proof" if valid_auto else "INVALID proof")


def auto_main():
    author_auto = "Adilzhan"
    miner_auto = sys.argv[1] if len(sys.argv) > 1 else input("Enter miner name (e.g. Miner1_artificial): ").strip()
    if not miner_auto:
        miner_auto = "Miner1_artificial"
    file_path_auto = sys.argv[2] if len(sys.argv) > 2 else "chain.json"
    store_auto = BlockchainStore_generated(file_path_auto)

    while True:
        data_auto = store_auto.load_suggested()
        auto_print_menu(author_auto, miner_auto, file_path_auto, len(data_auto["blocks"]))
        choice_auto = input("Choose an option: ").strip()

        if choice_auto == "1":
            store_auto.load_suggested()
            rec_auto = input("Enter record (e.g. Alice -> Bob: 30): ").strip()
            if rec_auto:
                store_auto.add_waiting_record_suggested(rec_auto)
                print("Record added to waiting list.")
            else:
                print("Empty record ignored.")
        elif choice_auto == "2":
            auto_show_waiting(store_auto)
        elif choice_auto == "3":
            mined_auto = gen_mine_next_block(store_auto, miner_auto)
            print(f"Mined block #{mined_auto['index']}")
            print(f"  Records:     {len(mined_auto['records'])}")
            print(f"  Merkle root: {mined_auto['merkle_root']}")
            print(f"  Nonce:       {mined_auto['nonce']}")
            print(f"  Block hash:  {mined_auto['block_hash']}")
        elif choice_auto == "4":
            fresh_auto = store_auto.load_suggested()
            _, message_auto = check_chain_neural(fresh_auto["blocks"])
            print(message_auto)
        elif choice_auto == "5":
            auto_show_blocks(store_auto)
        elif choice_auto == "6":
            auto_check_merkle_proof(store_auto)
        elif choice_auto == "0":
            print("Goodbye.")
            break
        else:
            print("Unknown option.")
if __name__ == "__main__":
    auto_main()
