import re

def main():
    print("Enter the file name:")
    filename = input()
    
    ip_counts = {}

    try:
        with open(filename, 'r') as file:
            for line in file:
                ip_match = re.search(r"\b\d{1,3}(?:\.\d{1,3}){3}\b", line)
                if ip_match:
                    ip_address = ip_match.group()
                    ip_counts[ip_address] = ip_counts.get(ip_address, 0) + 1
    except FileNotFoundError:
        print(f"Error: The file '{filename}' was not found.")
        return

    sorted_ips = sorted(ip_counts.items(), key=lambda x: x[1], reverse=True)

    print("\nIP Address Counts (highest first):")
    for ip, count in sorted_ips:
        print(f"{ip}: {count}")

    if sorted_ips:
        top_ip, top_count = sorted_ips[0]
        print(f"\nMost frequent IP address: {top_ip} with {top_count} occurrences.")
    else:
        print("No IP addresses found in the file.")

        with open("ip_counts.txt", 'w') as report:
            report.write("IP Extraction Report\n")
            for ip, count in sorted_ips:
                report.write(f"{ip}: {count}\n")
            if sorted_ips:
                report.write(f"\nMost frequent IP address: {top_ip} with {top_count} occurrences.\n")
            else:
                report.write("No IP addresses found in the file.\n")

        print("\nReport saved to 'ip_counts.txt'.")

if __name__ == "__main__":
    main()