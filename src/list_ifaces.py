
import psutil
addrs = psutil.net_if_addrs()
for iface, addrlist in addrs.items():
    print(iface)
    for addr in addrlist:
        print(" ", addr.family, addr.address)
