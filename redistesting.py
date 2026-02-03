#!/usr/bin/env python3
import redis
import json

SONIC_IP = "172.20.20.2"      # change to your SONiC IP
REDIS_PORT = 6379             # default Redis port
REDIS_DB   = 4                # 4 = CONFIG_DB on SONiC
REDIS_PWD  = 'admin'             # set if your Redis requires a password

def decode_value(raw):
    """Try to decode Redis value as UTF-8 string, fall back to repr()."""
    if raw is None:
        return None
    try:
        return raw.decode("utf-8")
    except Exception:
        return repr(raw)

def main():
    r = redis.Redis(
        host=SONIC_IP,
        port=REDIS_PORT,
        db=REDIS_DB,
        password=REDIS_PWD,
        decode_responses=False,  # we decode manually
        socket_timeout=5,
    )

    # Get all keys in this DB
    keys = r.keys("*")
    print(f"Found {len(keys)} keys in DB {REDIS_DB}")

    for k in keys:
        key_str = decode_value(k)
        vtype = r.type(k).decode("utf-8")

        if vtype == "string":
            val = decode_value(r.get(k))
        elif vtype == "hash":
            # hgetall returns dict of bytes->bytes
            raw_hash = r.hgetall(k)
            val = {decode_value(hk): decode_value(hv)
                   for hk, hv in raw_hash.items()}
        elif vtype == "list":
            val = [decode_value(x) for x in r.lrange(k, 0, -1)]
        elif vtype == "set":
            val = [decode_value(x) for x in r.smembers(k)]
        elif vtype == "zset":
            val = [
                {"member": decode_value(m), "score": s}
                for m, s in r.zrange(k, 0, -1, withscores=True)
            ]
        else:
            val = f"<unsupported type {vtype}>"

        print(json.dumps({"key": key_str, "type": vtype, "value": val}, indent=2))

if __name__ == "__main__":
    main()
