import requests
import datetime

# List of Ghanaian domains to monitor
domains_to_check = [
    "nca.org.gh",
    "bog.gov.gh",
    "gcb.com.gh",
    "mtn.com.gh",
    "mofep.gov.gh"
]

def get_subdomains(domain):
    url = f"https://crt.sh/?q=%25.{domain}&output=json"
    try:
        response = requests.get(url, timeout=15)
        if response.status_code == 200:
            data = response.json()
            subdomains = set(entry['common_name'] for entry in data)
            return subdomains
        else:
            print(f"[!] Error {response.status_code} for {domain}")
            return set()
    except Exception as e:
        print(f"[!] Failed to fetch subdomains for {domain}: {e}")
        return set()

def main():
    today = datetime.date.today().isoformat()
    filename = f"results_{today}.txt"

    with open(filename, "w") as f:
        f.write(f"Subdomain Scan Results - {today}\n")
        f.write("="*40 + "\n")

        for domain in domains_to_check:
            print(f"[+] Checking {domain}")
            subdomains = get_subdomains(domain)
            f.write(f"\n{domain} - {len(subdomains)} subdomains found\n")
            for sub in sorted(subdomains):
                f.write(f"{sub}\n")
            print(f"    ➤ {len(subdomains)} subdomains found.")

    print(f"\n✅ Done. Results saved in {filename}")

if __name__ == "__main__":
    main()
