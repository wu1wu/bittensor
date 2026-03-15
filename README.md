# MakerKit Production Market — Bittensor Subnet

> **The only subnet where mining creates real physical products.**

## What is this?

MakerKit Production Market is a Bittensor subnet where **miners** compete to design 3D mechanical assemblies, **validators** score them using a physics engine, and validated designs can be manufactured and shipped as real products.

```
Mine knowledge → Physics validates → Sell product → Revenue buyback token
```

## Architecture

```
┌─────────────┐     ┌─────────────┐     ┌─────────────┐
│  MakerKit   │────▶│   Miners    │────▶│ Validators  │
│ 1000+ parts │     │ Assemble &  │     │ Physics     │
│ AI sim data │     │ constrain   │     │ engine <1s  │
└─────────────┘     └─────────────┘     └──────┬──────┘
       │                                       │
       │              ┌─────────────┐          │
       └─────────────▶│    Sell     │◀─────────┘
                      │ Ship + rev  │
                      │ buyback tok │
                      └─────────────┘
```

## Quick Start

### 1. Install

```bash
python3 -m venv bt_env
source bt_env/bin/activate
pip install bittensor bittensor-cli
```

### 2. Create Wallet

```bash
python3 scripts/create_wallet.py
```

### 3. Run Demo

```bash
python3 demo/testnet_demo.py
```

Expected output:
```
============================================================
  MakerKit Production Market — Testnet Demo
  Bittensor SDK: 10.1.0
============================================================

📱 Wallet: makerkit
   Coldkey: 5Ew3...hB4q
   Hotkey:  5FEy...CLn

  ROUND 1: 3 Miners Compete
  Prompt: 'Design a gear reduction mechanism'

⛏️  Miner A (Good)  → Score: 0.7  ✅
⛏️  Miner B (Bad)   → Score: 0.0  ❌
⛏️  Miner C (Copy)  → Score: 0.0  ⚠️ DUPLICATE

  REWARD: Miner A → 1.000 TAO ████████████████████
```

## Subnet Spec

### Benchmark
Physics Score `0.0 - 1.0` based on:
- **Connected** (0.3): Parts properly linked
- **Motion** (0.4): Mechanism produces movement
- **No Collision** (0.3): Parts don't overlap

### Miner Task
Input: Text prompt + 1000+ part library  
Output: JSON assembly (parts + constraints)  
Format: Standard JSON → drives 3D simulation → drives manufacturing

### Evaluation Loop
- Physics engine validates in **<1 second**
- Cost: **~$0.001** per evaluation
- Fully automated, no human needed
- Duplicate detection built-in

### Incentive Design
| Attack Vector | Why It Fails |
|--------------|-------------|
| Copy others | Duplicate detection → 0 score |
| Random parts | Won't move → physics fails |
| Same design | Diverse prompts → low match |
| Sybil | Each must pass physics independently |

### Market Demand
- Education / STEM kits
- Maker / DIY community  
- Small-batch manufacturing
- Robotics training data (VLA datasets)

### Sovereignty Test
```
✅ Physics engine runs locally (no cloud dependency)
✅ Parts library stored on-chain (IPFS)
✅ Wallet + scoring = fully decentralized
✅ If AWS/GCP/Azure goes down → subnet still works
```

### Revenue Model
```
Product sold → Revenue on-chain → 30% auto buyback token → Treasury
```

## Roadmap

| Phase | Focus | Validation |
|-------|-------|-----------|
| **Phase 1 — NOW** | 3D Mechanical | "Does the gear turn?" |
| Phase 2 — NEXT | MK Cube + VLA | "Can the robot pick it up?" |
| Phase 3 — FUTURE | Full Product | "Ready for real-world use" |

## Tech Stack

- **Bittensor SDK**: 10.1.0
- **Bittensor CLI**: 9.18.1
- **Python**: 3.x
- **Physics Engine**: Custom (collision, motion, constraint validation)
- **Parts Library**: 1000+ standardized 3D building blocks

## Team

Built by MakerKit — bridging digital simulation and physical production.

## License

MIT
