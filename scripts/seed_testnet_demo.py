"""Seed an AjoCircle demo round on Stellar testnet.

Creates demo member accounts, funds them with Friendbot, records each
member's contribution to a shared pot account, then pays the pot to the
round recipient. Public proof (addresses + transaction hashes) is written
to demo-proof.json. Secret keys are NOT written to the repo.
"""
import json
import time
import urllib.request
from pathlib import Path

from stellar_sdk import Asset, Keypair, Network, Server, TransactionBuilder

HORIZON = "https://horizon-testnet.stellar.org"
FRIENDBOT = "https://friendbot.stellar.org/?addr={}"
CONTRIBUTION = "10"  # XLM per member, testnet only
MEMBERS = ["Adaeze", "Bola", "Chidi", "Damilola", "Efe"]


def fund(public_key: str) -> None:
    req = urllib.request.Request(
        FRIENDBOT.format(public_key),
        headers={"User-Agent": "AjoCircle/0.1 (Stellar Hacks demo)"},
    )
    last = None
    for attempt in range(5):
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                r.read()
            return
        except Exception as e:  # Friendbot rate-limits bursts
            last = e
            time.sleep(3 * (attempt + 1))
    raise last


def pay(server, source_kp, destination, amount, memo):
    account = server.load_account(source_kp.public_key)
    tx = (
        TransactionBuilder(account, Network.TESTNET_NETWORK_PASSPHRASE, base_fee=100)
        .append_payment_op(destination, Asset.native(), amount)
        .add_text_memo(memo[:28])
        .set_timeout(60)
        .build()
    )
    tx.sign(source_kp)
    resp = server.submit_transaction(tx)
    return resp["hash"]


def main():
    server = Server(HORIZON)
    pot = Keypair.random()
    fund(pot.public_key)
    print("pot", pot.public_key)

    members = []
    for name in MEMBERS:
        kp = Keypair.random()
        # Create member account from the Friendbot-funded pot (avoids Friendbot rate limits)
        account = server.load_account(pot.public_key)
        create_tx = (
            TransactionBuilder(account, Network.TESTNET_NETWORK_PASSPHRASE, base_fee=100)
            .append_create_account_op(kp.public_key, "100")
            .add_text_memo(f"AjoCircle member {name}"[:28])
            .set_timeout(60)
            .build()
        )
        create_tx.sign(pot)
        server.submit_transaction(create_tx)
        tx_hash = pay(server, kp, pot.public_key, CONTRIBUTION, f"AjoCircle {name} round1")
        print(name, kp.public_key, tx_hash)
        members.append({"name": name, "address": kp.public_key, "contribution_tx": tx_hash})

    recipient = members[0]
    payout_amount = str(int(CONTRIBUTION) * len(MEMBERS))
    payout_tx = pay(server, pot, recipient["address"], payout_amount, "AjoCircle payout round1")
    print("payout", payout_amount, "to", recipient["name"], payout_tx)

    proof = {
        "network": "Stellar testnet",
        "horizon": HORIZON,
        "group": "Lagos Friends Ajo",
        "contribution_xlm": CONTRIBUTION,
        "pot_address": pot.public_key,
        "members": members,
        "recipient": recipient["name"],
        "payout_xlm": payout_amount,
        "payout_tx": payout_tx,
    }
    out = Path(__file__).resolve().parent.parent / "demo-proof.json"
    out.write_text(json.dumps(proof, indent=2))
    print("wrote", out)


if __name__ == "__main__":
    main()
