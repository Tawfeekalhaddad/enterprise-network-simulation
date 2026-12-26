# Enterprise Multi-Branch Network Simulation

Cisco Packet Tracer enterprise topology connecting a central Headquarters (`HQ-CORE-R1`) and three branch offices (`BRANCH-1`, `BRANCH-2`, `BRANCH-3`).

## Implemented Protocols & Features
- **802.1Q VLANs** for department isolation (`IT`, `Operations`, `Management`)
- **DHCP** centralized addressing with `ip helper-address`
- **RIPv2** dynamic routing across all WAN links (`no auto-summary`)
- **SSHv2** encrypted remote administration (RSA 2048-bit keys)

## Verify Topology Plan
```bash
python scripts/verify_topology.py
```
