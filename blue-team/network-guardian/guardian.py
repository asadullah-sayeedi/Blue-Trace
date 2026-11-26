#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
════════════════════════════════════════════════════════════════
 Network Guardian - Blue-Trace Blue Team
════════════════════════════════════════════════════════════════
 © 2026 Blue-Trace / Asadullah Sayeedi
 github.com/Asadullah-SaYeedi  |  DO NOT REMOVE THIS HEADER
════════════════════════════════════════════════════════════════
"""
import socket, struct, json
from collections import Counter, defaultdict
from datetime import datetime

class G:
    def __init__(s): s.pk=[]; s.st=defaultdict(int)
    def analyze(s,d):
        try:
            iph=struct.unpack('!BBHHHBBH4s4s',d[:20])
            pr=iph[6]; src=socket.inet_ntoa(iph[8]); dst=socket.inet_ntoa(iph[9])
            pn={6:'TCP',17:'UDP',1:'ICMP'}.get(pr,'OTHER')
            p={'t':datetime.now().strftime('%H:%M:%S'),'s':src,'d':dst,'p':pn,'z':len(d)}
            s.pk.append(p); s.st[pn]+=1
            print(f"[{p['t']}] {src:15}->{dst:15} {pn} {len(d)}")
            if len(d)>1500: print("  ⚠️ large packet")
            if len([x for x in s.pk[-100:] if x['s']==src])>50: print(f"  ⚠️ possible scan from {src}")
        except: pass
    def report(s):
        r={'time':datetime.now().isoformat(),'total':len(s.pk),'proto':dict(s.st),
           'top':Counter([p['s'] for p in s.pk]).most_common(5)}
        open('report.json','w').write(json.dumps(r,indent=2)); print("[+] report.json")
    def run(s):
        print("[*] Ctrl+C to stop")
        so=socket.socket(socket.AF_INET,socket.SOCK_RAW,socket.IPPROTO_IP)
        so.bind((socket.gethostname(),0)); so.setsockopt(socket.IPPROTO_IP,socket.IP_HDRINCL,1)
        so.ioctl(socket.SIO_RCVALL,socket.RCVALL_ON)
        try:
            while True: s.analyze(so.recvfrom(65565)[0])
        except KeyboardInterrupt: pass
        finally:
            so.ioctl(socket.SIO_RCVALL,socket.RCVALL_OFF); s.report()

if __name__=='__main__': G().run()