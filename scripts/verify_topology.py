"""Validates subnet non-overlap across HQ and 3 branch offices."""

import ipaddress

SUBNETS = {
    "HQ-VLAN10-MGMT": "10.10.10.0/24",
    "HQ-VLAN20-ENG": "10.10.20.0/24",
    "BRANCH1-LAN": "10.20.10.0/24",
    "BRANCH2-LAN": "10.30.10.0/24",
    "BRANCH3-LAN": "10.40.10.0/24",
    "WAN-HQ-B1": "172.16.1.0/30",
    "WAN-HQ-B2": "172.16.2.0/30",
    "WAN-HQ-B3": "172.16.3.0/30",
}


def validate() -> None:
    parsed = [(name, ipaddress.ip_network(cidr)) for name, cidr in SUBNETS.items()]
    for i in range(len(parsed)):
        for j in range(i + 1, len(parsed)):
            n1, net1 = parsed[i]
            n2, net2 = parsed[j]
            if net1.overlaps(net2):
                raise ValueError(f"Subnet overlap detected: {n1} ({net1}) vs {n2} ({net2})")
    print(f"Verified {len(parsed)} enterprise subnets with zero overlaps.")


if __name__ == "__main__":
    validate()
