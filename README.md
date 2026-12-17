# AjoCircle

**Ajo already works because people trust each other. AjoCircle makes that trust visible.**

AjoCircle is a transparent **rotating savings circle** on Stellar, built for **Stellar Hacks: Full Orbit**.

In Nigeria, these groups are called **ajo** or **esusu**: friends, families or communities contribute on schedule, and each round one member receives the full pot. It is a local form of a rotating savings and credit association (ROSCA), found in many cultures worldwide. Members contribute to a shared pot on Stellar; every contribution and payout can be verified publicly, so the group can see who paid, who is next in rotation, and where the pot went.

Around the world, communities save in rotating circles. In Nigeria it is ajo/esusu, in Mexico tanda, in the Philippines paluwagan, in India chit funds, in South Africa stokvels. The names differ, but the problem is the same: trust without transparent records. AjoCircle starts from the Nigerian ajo experience and builds for rotating savings circles everywhere.

## Live demo

https://deojayson.github.io/Ajocircle/

## Demo round on Stellar testnet

The included `demo-proof.json` records a completed demo round:

- 5 members contribute **10 XLM** each to a pot account
- The pot pays **50 XLM** to the round recipient
- Every step has a Stellar testnet transaction hash

Verify any hash on Horizon:

```bash
curl https://horizon-testnet.stellar.org/transactions/<TX_HASH>
```

or open `https://stellar.expert/explorer/testnet/tx/<TX_HASH>`.

## Run locally

No build step or secrets required:

```bash
python3 -m http.server 8000
# open http://localhost:8000
```

The page loads `demo-proof.json`, lists member contributions, and verifies the payout transaction live against Stellar Horizon testnet. The create-circle panel previews group size, pot total and rotation order.

## Re-seed a fresh testnet round

```bash
pip install stellar-sdk
python3 scripts/seed_testnet_demo.py
```

This creates a new pot account funded by Friendbot, creates member accounts, records contributions, pays the recipient, and rewrites `demo-proof.json` with public addresses and transaction hashes only. Secret keys are never written to disk.

## What v1 is / is not

**Is:** a transparency and coordination layer for rotating savings groups on Stellar testnet.

**Is not yet:** real-money custody, lending, interest, KYC, default enforcement, or a mainnet financial product. Those require legal, security and smart-contract work beyond this hackathon v1.

## Roadmap

- Freighter wallet connection for member-signed contributions
- Soroban contract for pot custody and rotation rules
- Late-payment reminders and reputation history
- Naira on/off-ramp partners for real ajo groups
- Group invites and multi-round scheduling

## Built by

Jayson (@deojayson) for Stellar Hacks: Full Orbit.
