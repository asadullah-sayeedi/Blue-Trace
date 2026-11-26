#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
════════════════════════════════════════════════════════════════
 IP Changer (Tor) - Blue-Trace Blue Team
════════════════════════════════════════════════════════════════
 © 2026 Blue-Trace / Asadullah Sayeedi
 github.com/Asadullah-SaYeedi  |  DO NOT REMOVE THIS HEADER
════════════════════════════════════════════════════════════════
"""
import subprocess, time, argparse, os

def cmd(c):
    r=subprocess.run(c,shell=True,capture_output=True,text=True)
    return r.returncode==0, r.stdout.strip()

def get_ip():
    ok,o=cmd("curl -s --socks5 127.0.0.1:9050 --max-time 15 https://api.ipify.org")
    return o if ok and o else None

def new_circuit(): cmd("sudo kill -HUP $(pidof tor)")

def main(interval):
    if os.geteuid()!=0: print("[!] use sudo"); return
    ok,_=cmd("pidof tor")
    if not ok: cmd("sudo systemctl start tor"); time.sleep(3)
    old=get_ip(); print(f"[*] Start IP: {old}")
    n=0
    try:
        while True:
            print(f"[*] Rotating... (#{n+1})")
            for _ in range(5):
                new_circuit(); time.sleep(4)
                new=get_ip()
                if new and new!=old: break
            if new and new!=old:
                n+=1; print(f"[+] New IP: {new}"); old=new
            else: print("[!] unchanged")
            time.sleep(interval)
    except KeyboardInterrupt:
        print(f"\n[*] Done. Rotations: {n}")

if __name__=='__main__':
    p=argparse.ArgumentParser(); p.add_argument('-i','--interval',type=int,default=60)
    main(p.parse_args().interval)