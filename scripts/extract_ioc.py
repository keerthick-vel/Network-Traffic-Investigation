import pyshark

capture = pyshark.FileCapture('/home/keerthick/Desktop/project/case06_malware.pcap')

source_ips = set()
destination_ips = set()
domains = set()

for packet in capture:

    if 'IP' in packet:
        source_ips.add(packet.ip.src)
        destination_ips.add(packet.ip.dst)

    if 'DNS' in packet:
        try:
            domains.add(packet.dns.qry_name)
        except AttributeError:
            pass

capture.close()

print("========== SOURCE IPS ==========")
for ip in sorted(source_ips):
    print(ip)

print("\n========== DESTINATION IPS ==========")
for ip in sorted(destination_ips):
    print(ip)

print("\n========== DOMAINS ==========")
for domain in sorted(domains):
    print(domain)
