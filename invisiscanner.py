#!/usr/bin/env python3

import socket
import sys
import os
import requests
import subprocess

# ========= BANNER =========
def banner():
    print("""
██╗███╗   ██╗██╗   ██╗██╗███████╗██╗███████╗ ██████╗ █████╗ ███╗   ██╗
██║████╗  ██║██║   ██║██║██╔════╝██║██╔════╝██╔════╝██╔══██╗████╗  ██║
██║██╔██╗ ██║██║   ██║██║███████╗██║███████╗██║     ███████║██╔██╗ ██║
██║██║╚██╗██║╚██╗ ██╔╝██║╚════██║██║╚════██║██║     ██╔══██║██║╚██╗██║
██║██║ ╚████║ ╚████╔╝ ██║███████║██║███████║╚██████╗██║  ██║██║ ╚████║
╚═╝╚═╝  ╚═══╝  ╚═══╝  ╚═╝╚══════╝╚═╝╚══════╝ ╚═════╝╚═╝  ╚═╝╚═╝  ╚═══╝
        InvisiScan v2 | Kali Linux Security Tool
    """)

# ========= OPTION 1: NMAP SCAN =========
def nmap_scan(target):
    print("\n[+] Running Nmap scan...\n")
    try:
        subprocess.run(["nmap", "-sV", "-F", target])
    except:
        print("[-] Nmap not installed")

# ========= OPTION 2: WEB VULN CHECK =========
def web_scan(url):
    print("\n[+] Running basic web vulnerability checks\n")

    try:
        r = requests.get(url, timeout=5)
        headers = r.headers

        # Security headers check
        print("[*] Checking security headers")
        if "X-Frame-Options" not in headers:
            print("[-] Missing X-Frame-Options")
        if "Content-Security-Policy" not in headers:
            print("[-] Missing Content-Security-Policy")

        # robots.txt
        robots = url.rstrip("/") + "/robots.txt"
        if requests.get(robots).status_code == 200:
            print("[!] robots.txt found:", robots)

        # Admin paths
        paths = ["/admin", "/login", "/dashboard"]
        for p in paths:
            full = url.rstrip("/") + p
            if requests.get(full).status_code == 200:
                print("[!] Found possible admin page:", full)

    except:
        print("[-] Website not reachable")

# ========= MENU =========
def menu():
    print("""
[1] Nmap Scan
[2] Web Vulnerability Scan
[0] Exit
    """)

# ========= MAIN =========
if __name__ == "__main__":
    banner()

    while True:
        menu()
        choice = input("Select option: ")

        if choice == "1":
            target = input("Enter target IP: ")
            nmap_scan(target)

        elif choice == "2":
            url = input("Enter website URL (http/https): ")
            web_scan(url)

        elif choice == "0":
            print("Exiting...")
            break

        else:
            print("Invalid option")
