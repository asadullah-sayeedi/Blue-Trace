#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
════════════════════════════════════════════════════════════════
 FastScan - Blue-Trace Red Team
════════════════════════════════════════════════════════════════
 © 2026 Blue-Trace / Asadullah Sayeedi
 github.com/Asadullah-SaYeedi  |  DO NOT REMOVE THIS HEADER
════════════════════════════════════════════════════════════════
"""
import socket, argparse, threading
from queue import Queue

VULN={21:('FTP','MED','plain text'),23:('Telnet','HIGH','unencrypted'),
 445:('SMB','CRIT','EternalBlue'),1433:('MSSQL','HIGH','bruteforce'),
 3306:('MySQL','HIGH','exposed'),3389:('RDP','CRIT','BlueKeep'),
 5900:('VNC','CRIT','no auth'),6379:('Redis','CRIT','no auth'),
 27017:('Mongo','CRIT','no auth')}

class S:
    def __init__(s,t,ports,th=200,to=1.5):
        s.t=t; s.ports=ports; s.th=th; s.to=to; s.open=[]; s.v=[]; s.q=Queue()
        s.lock=threading.Lock()
    def w(s):
        while True:
            try: p=s.q.get_nowait()
            except: return
            sk=socket.socket(); sk.settimeout(s.to)
            try:
                if sk.connect_ex((s.t,p))==0:
                    with s.lock:
                        s.open.append(p)
                        if p in VULN:
                            v=VULN[p]; s.v.append((p,v[2]))
                            print(f"[+] {p} OPEN [{v[1]}] {v[2]}")
                        else: print(f"[+] {p} OPEN")
            except: pass
            finally: sk.close()
    def run(s):
        print(f"[*] {s.t} — {len(s.ports)} ports")
        for p in s.ports: s.q.put(p)
        ts=[threading.Thread(target=s.w,daemon=True) for _ in range(min(s.th,len(s.ports)))]
        for t in ts: t.start()
        for t in ts: t.join()
        print(f"\n[+] Open: {len(s.open)}")
        if s.v:
            print("[!] VULNS:")
            for p,d in s.v: print(f"  {p}: {d}")

def parse(x):
    ps=set()
    for a in x.split(','):
        if '-' in a: s,e=a.split('-'); ps.update(range(int(s),int(e)+1))
        else: ps.add(int(a))
    return sorted(ps)

if __name__=='__main__':
    p=argparse.ArgumentParser(); p.add_argument('-t','--target',required=True)
    p.add_argument('-p','--ports',default='1-1000'); p.add_argument('-T','--threads',type=int,default=200)
    a=p.parse_args(); S(a.target,parse(a.ports),a.threads).run()