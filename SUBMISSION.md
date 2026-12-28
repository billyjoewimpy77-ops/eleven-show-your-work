# ELEVEN Show Your Work — ContextCon submission draft
Theme: 07 Best Auditability — Show Your Work
Team: William Joseph Lane, ADGINUS Systems
Repo: https://github.com/billyjoewimpy77-ops/eleven-show-your-work
Demo: https://github.com/billyjoewimpy77-ops/eleven-show-your-work/releases/download/v0.1.0/eleven-show-your-work-demo.mp4

## Problem
Multi-agent systems can remember, but a person still needs to answer why an agent acted, what it rejected, and whether the reason was quietly rewritten later.

## Solution
Planner, Builder, and Checker share Meko memory. Each writes saw, chose, rejected, and why traces to Meko conversations and memories. ELEVEN seals every trace in a SHA-256 hash chain. Checker can answer why in under two minutes, replay the job, resume after a deliberate crash, and catch tampering when one word changes.

## Proof
- Two scenarios: storm offline comms and clinic medicine-first power.
- Six sealed entries, verification passes.
- Deliberate crash after Planner, resume Builder and Checker in same Meko conversation.
- Tamper test fails seal verification; original passes.
- Meko memory search measured 2.381 seconds, estimated 783 tokens for returned result.

## Honest limit
Bench-proven demo, not field-proven radio deployment yet. ELEVEN is an offline assistant, library, and teacher for everyone; this contest slice proves auditability, not the full field system.
