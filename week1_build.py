#library imports
import socket
import uuid
from urllib.parse import urlparse
import requests

comp_name = socket.gethostname()
print(f"Computer Name: {comp_name}")

s = socket.socket(socket.AF_INET,socket.SOCK_DGRAM)
s.connect(("8.8.8.8", 80))
priv_ip = s.getsockname()[0]
s.close()
print(f"Private IP address: {priv_ip}")

pub_ip = requests.get("https://httpbin.org/ip")
pub_ip = pub_ip.json()["origin"]
print(f"Public IP address: {pub_ip}")

mac = uuid.getnode()
mac = f"{mac:012x}"
pairs = [mac[i:i+2] for i in range(0, 12, 2)]
mac = ":".join(pairs)
print(f"MAC address: {mac}")

site_url = input("\nPlease enter a website url: ")
host_name = urlparse(site_url).hostname or site_url
site_ip = socket.gethostbyname(host_name)
print(f"\nSite's Hostname: {host_name}")
print(f"Site's IP: {site_ip}")