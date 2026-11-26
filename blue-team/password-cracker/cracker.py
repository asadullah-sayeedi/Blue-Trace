#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
════════════════════════════════════════════════════════════════
 Password Cracker (Audit) - Blue-Trace Blue Team
════════════════════════════════════════════════════════════════
 © 2026 Blue-Trace / Asadullah Sayeedi
 github.com/Asadullah-SaYeedi  |  DO NOT REMOVE THIS HEADER
════════════════════════════════════════════════════════════════
"""
import hashlib, itertools, string, argparse

def h(s,algo='md5'): return hashlib.new(algo,s.encode()).hexdigest()

def brute(target, algo, maxlen=4):
    ch=string.ascii_lowercase+string.digits
    for L in range(1,maxlen+1):
        for c in itertools.product(ch,repeat=L):
            p=''.join(c)
            if h(p,algo)==target: return p
    return None

def dic(target, algo, wl):
    for w in open(wl,errors='ignore'):
        w=w.strip()
        if h(w,algo)==target: return w
    return None

if __name__=='__main__':
    p=argparse.ArgumentParser(); p.add_argument('-t','--target',required=True)
    p.add_argument('-m','--mode',choices=['brute','dict'],default='dict')
    p.add_argument('-a','--algo',default='md5'); p.add_argument('-w','--wordlist')
    p.add_argument('--max',type=int,default=4)
    a=p.parse_args()
    r=brute(a.target,a.algo,a.max) if a.mode=='brute' else dic(a.target,a.algo,a.wordlist)
    print(f"[+] FOUND: {r}" if r else "[-] not found")