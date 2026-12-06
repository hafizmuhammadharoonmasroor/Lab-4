#!/usr/bin/env python3
"""Week 04: three actual UDP endpoints relay a message on 127.0.0.1."""
import argparse, hashlib, json, socket, threading, time
p=argparse.ArgumentParser();p.add_argument('--tamper',action='store_true');args=p.parse_args()
sockets=[];threads=[];NODE_COUNT=4  # extension: a four-node localhost ring
seen=[set() for _ in range(NODE_COUNT)];received=[[] for _ in range(NODE_COUNT)]
for i in range(NODE_COUNT):
    s=socket.socket(socket.AF_INET,socket.SOCK_DGRAM)
    s.bind(('127.0.0.1',0));s.settimeout(.1);sockets.append(s)
addresses=[s.getsockname() for s in sockets]
stop=threading.Event()
def listen(i):
    while not stop.is_set():
        try: data,source=sockets[i].recvfrom(4096)
        except socket.timeout: continue
        except OSError: return
        try:
            m=json.loads(data.decode())
            valid=hashlib.sha256(m['payload'].encode()).hexdigest()==m['id']
            if not valid:
                print(f'NODE {i}: rejected changed payload');continue
            if m['id'] in seen[i]: continue
            seen[i].add(m['id']);received[i].append(m['payload'])
            target=(i+1)%NODE_COUNT
            sockets[i].sendto(data,addresses[target])
        except (KeyError,UnicodeError,ValueError): print(f'NODE {i}: malformed packet rejected')
for i in range(NODE_COUNT):
    t=threading.Thread(target=listen,args=(i,),daemon=True);t.start();threads.append(t)
payload='ISSUE C-001'
msg={'payload':payload,'id':hashlib.sha256(payload.encode()).hexdigest()}
if args.tamper:
    forged=dict(msg,payload='ISSUE C-999')
    sockets[0].sendto(json.dumps(forged).encode(),addresses[1])
sockets[0].sendto(json.dumps(msg).encode(),addresses[0])
time.sleep(.65);stop.set()
for s in sockets:s.close()
for t in threads:t.join(timeout=1)
for i in range(NODE_COUNT): print('NODE',i,'received:',received[i])
assert all(payload in node for node in received)
print('PASS: four actual local network sockets received and deduplicated the message.')
print('CAUTION: hashes are integrity checks, not sender authentication or consensus.')
