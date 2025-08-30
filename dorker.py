import webbrowser
from datetime import datetime

def run_dorks(domain):
    # Read dorks from file
    with open("dorks.txt", "r") as f:
        dorks = f.readlines()
    
    results = []
    for dork in dorks:
        query = dork.strip().replace("{domain}", domain)
        url = f"https://www.google.com/search?q={query}"
        print(f"[+] Generated Dork: {url}")
        results.append(url)

        # Open in browser (optional)
        webbrowser.open(url)

    # Save results to file
    with open("results.txt", "a") as r:
        r.write(f"\n--- Results for {domain} at {datetime.now()} ---\n")
        for item in results:
            r.write(item + "\n")

if __name__ == "__main__":
    target = input("Enter target domain (e.g., example.com): ").strip()
    run_dorks(target)
