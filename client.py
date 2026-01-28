import requests

NODES = ["http://127.0.0.1:8001", "http://127.0.0.1:8002"]

def put(key, value):
    ok = 0
    for n in NODES:
        r = requests.put(f"{n}/put", json={"key": key, "value": value}, timeout=1)
        if r.status_code == 200:
            ok += 1
    print(f"acks: {ok}/{len(NODES)}")

def get(key):
    for n in NODES:
        r = requests.get(f"{n}/get", params={"key": key}, timeout=1)
        if r.status_code == 200:
            print("value:", r.json()["value"])
            return
    print("all nodes failed")

put('name', 'Daulet')
put('name', 'Nurken')
get('name')
