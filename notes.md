"docker_routing_config_mode" options:
├── unified       - CONFIG_DB → single frr.conf (DEFAULT)
├── separated     - CONFIG_DB → separate bgpd.conf/zebra.conf/etc
├── split         - FRR uses YOUR files, ignores CONFIG_DB ✅
└── split-unified - FRR uses single YOUR frr.conf, ignores CONFIG_DB


sonic-cfggen -j /tmp/sonic01-config_db.json --print-data

sonic-cfggen -j /tmp/sonic01-config_db.json -w //merges?

admin@sonic01:~$ sonic-cfggen -j /tmp/sonic01-config_db.json -w
admin@sonic01:~$ config reload /tmp/sonic01-config_db.json
Root privileges are required for this operation
admin@sonic01:~$ sudo config reload /tmp/sonic01-config_db.json
Acquired lock on /etc/sonic/reload.lock
Clear current config and reload config in config_db from the file(s) /tmp/sonic01-config_db.json ? [y/N]: y
sonic_yang(3):All Keys are not parsed in DEVICE_NEIGHBOR
dict_keys(['sonic01'])
sonic_yang(3):exceptionList:["'master'"]
sonic_yang(3):Data Loading Failed:All Keys are not parsed in DEVICE_NEIGHBOR
dict_keys(['sonic01'])
exceptionList:["'master'"]
/tmp/sonic01-config_db.json fails YANG validation! Error: Data Loading Failed
All Keys are not parsed in DEVICE_NEIGHBOR
dict_keys(['sonic01'])
exceptionList:["'master'"]
Released lock on /etc/sonic/reload.lock
Aborted!

wtf on versioning json?  This is odd?

{
    "DEVICE_METADATA": {
        "localhost": {
            "hwsku": "Force10-S6000",
            "platform": "x86_64-kvm_x86_64-r0",
            "mac": "22:d1:c1:e3:4b:4c",
            "hostname": "sonic02",
            "type": "LeafRouter",
            "bgp_asn": "1"
        }
    },
    "PORT": {
        "Ethernet24": {
            "lanes": "1,2,3,4",
            "alias": "eth1",
            "index": "6",
            "speed": "40000",
            "admin_status": "up",
            "mtu": "9100"
        }
    },
    "INTERFACE": {
        "Ethernet24": {},
        "Ethernet24|10.0.0.2/31": {}
    },
    "LOOPBACK_INTERFACE": {
        "Loopback0": {},
        "Loopback0|10.1.0.2/32": {}
    },
    "BGP_NEIGHBOR": {
        "10.0.0.1": {
            "asn": "2",
            "local_addr": "10.0.0.0",
            "name": "sonic01",
            "rrclient": "0",
            "nhopself": "0",
            "keepalive": "60",
            "holdtime": "180"
        }
    },
    "DEVICE_NEIGHBOR": {},
    "FLEX_COUNTER_TABLE": {
        "ACL": {
            "FLEX_COUNTER_STATUS": "disable",
            "POLL_INTERVAL": "10000"
        }
    }
}


"VERSIONS": {
        "1": {
            "software": "20251125"
        }
    }
}

This kept causing me pain?