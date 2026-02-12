# Exercise 4: AI as Learning Amplifier
**Topic:** Wireless Routing Protocols  
**Goal:** Attempt first, then use AI to deepen understanding.

## Phase 1 — Build Foundation 

### Active Reading 
- **Proactive protocols:** Maintain full routing tables at all times. Fast forwarding, but high overhead.  
- **Reactive protocols:** Discover routes only when needed. Lower overhead, slower initial packets.  
- **Hybrid/Mesh:** Uses proactive trees plus on‑demand paths; good for multi-hop Wi‑Fi mesh.  
- **Low‑power IoT protocols:** Build DAGs toward a root; optimized for battery devices.

### Self‑Explanation
- Proactive = always ready but expensive.  
- Reactive = cheaper but slower to start.  
- HWMP = mesh metric (airtime) to choose best Wi‑Fi link.  
- RPL = perfect for thousands of sensors sending small packets.

### Small Scenario (5–10 devices)
**Scenario:** 8 Wi‑Fi devices forming a mesh in an office.  
**Choice:** Use **802.11s (HWMP)**.  
**Justification:** Good for multi-hop indoor Wi‑Fi, supports dynamic link quality, and works without centralized AP routing.


## Phase 2 — Strategic AI Use  
(Questions I asked to test and deepen my understanding)

1. “When mobility increases, does AODV outperform OLSR? Why?”  
2. “Compare HWMP airtime metric vs. ETX for noisy indoor Wi‑Fi.”  
3. “Which RPL objective function is best for battery-powered periodic sensors?”  

**Validation approach:**  
- Compare stability under packet loss.  
- Compare control overhead vs. convergence times.  
- Ask AI for edge cases I didn’t think of (loops, stale routes, interference).

---

## Phase 3 — Real Application: Smart‑City Mini‑Design

### Requirements  
- **1,000 IoT sensors:** battery-powered, low bandwidth  
- **50 traffic lights:** stable, high reliability  
- **10 emergency vehicles:** mobile, low-latency communications

### My First Design (before AI refinement)
- **IoT Sensors:** Use **RPL** on 6LoWPAN; MRHOF objective; multi-hop toward border router.  
  *Reason:* Very low energy and good for large DAG networks.  
- **Traffic Lights:** Use **wired backhaul** where possible; otherwise **802.11s HWMP** mesh with QoS.  
  *Reason:* High stability; mesh supports redundancy.  
- **Emergency Vehicles:** **Cellular (5G)** or V2X for mobility, with fallback to Wi‑Fi if stationary.  
  *Reason:* Latency + mobility needs.

### Failure Points I Identified
- Gateway failure → Add redundant root nodes  
- Interference → Channel planning + airtime monitoring  
- Battery drain → Duty cycling + RPL trickle timer tuning  
- Congestion → QoS + rate limiting at gateways

### AI Feedback Used to Refine
- Highlighted need for **per‑hop reliability metrics** for outdoor mesh.  
- Suggested **load balancing** across multiple border routers.  
- Recommended **security hardening** (key rotation, replay protection for RPL).

---

## Reflection

**Human judgment vs. AI contribution:** About 60% of me, 40% AI refinement.  
**Could I defend my design without AI?** Yes — I can explain why each protocol fits each environment.  
**What will I still remember in 6 months?**  
- RPL = IoT  
- HWMP = Wi‑Fi mesh  
- Proactive vs. Reactive trade-offs  
- Mobility requires reactive or cellular/V2X  
**Did AI make me sharper or think for me?**  
It made me sharper: I created the design, and AI only expanded the edge cases and helped verify assumptions.