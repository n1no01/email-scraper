"""
Robust Email Scraper (No Empty Results)

- Finds ONLY 1 email per domain
- Skips domains with no email
- Shows real-time progress
- Never freezes on bad websites
"""

import re
import csv
import logging
from concurrent.futures import ThreadPoolExecutor, as_completed
from urllib.parse import urlparse

import requests
import pandas as pd

# ---------------- CONFIG ---------------- #

MAX_WORKERS = 10
REQUEST_TIMEOUT = 5
FUTURE_TIMEOUT = 10

COMMON_PATHS = list(set([
    # --- HOMEPAGE ---
    "",

    # --- ENGLISH ---
    "/contact", "/contact-us", "/get-in-touch",
    "/about", "/about-us", "/company",
    "/advertise", "/advertising", "/media",
    "/press", "/guest-post",
    "/support", "/help",

    # --- SPANISH ---
    "/contacto", "/acerca-de", "/sobre-nosotros",
    "/empresa", "/soporte",

    # --- PORTUGUESE ---
    "/contato", "/sobre", "/empresa",

    # --- FRENCH ---
    "/contact", "/a-propos", "/apropos",
    "/entreprise", "/societe",

    # --- ITALIAN ---
    "/contatto", "/chi-siamo", "/azienda",

    # --- DUTCH / BELGIUM ---
    "/contact", "/over-ons", "/bedrijf",

    # --- GERMAN ---
    "/kontakt", "/uber-uns", "/ueber-uns",
    "/impressum", "/firma",

    # --- SCANDINAVIAN ---
    "/kontakt", "/om-oss", "/om",
    "/bedrift", "/virksomhed",

    # --- BALKAN  ---
    "/kontakt", "/o-nama"
]))

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/120.0.0.0 Safari/537.36"
    )
}

# ---------------------------------------- #

logging.basicConfig(
    level=logging.ERROR,
    filename="scraper.log",
    filemode="a",
    format="%(asctime)s - %(levelname)s - %(message)s"
)


# ---------------- HELPERS ---------------- #

def is_valid_url(url):
    parsed = urlparse(url)
    return bool(parsed.netloc) and bool(parsed.scheme)


def extract_emails(text):
    text = text.replace("[at]", "@").replace("(at)", "@").replace(" at ", "@")

    pattern = re.compile(
        r'[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,7}'
    )
    return set(pattern.findall(text))


def pick_best_email(emails, domain):
    if not emails:
        return None

    emails = list(set(emails))

    # Normalize domain
    domain = domain.lower().replace("http://", "").replace("https://", "").strip("/")

    # 🌍 HIGH VALUE (business intent)
    high_priority = [
        # English
        'advertise', 'ads', 'marketing', 'partnership', 'business', 'sales', 'media', 'collab',

        # Spanish / Portuguese
        'publicidad', 'marketing', 'negocios',

        # French
        'marketing', 'partenariat',

        # German / Dutch
        'werbung', 'marketing', 'vertrieb',

        # Italian
        'marketing', 'vendite',

        # General
        'promo'
    ]

    # 👍 MEDIUM VALUE (general contact)
    medium_priority = [
        # English, French
        'info', 'contact', 'hello', 'office',

        # Spanish / Portuguese / Italian
        'contacto', 'contatto',

        # German / Dutch / Balkan / Polish / Czech / Scandinavian
        'kontakt'  
    ]

    # ❌ BAD EMAILS
    blacklist = [
        'noreply', 'no-reply', 'donotreply',
        'support', 'admin', 'webmaster',
        'example', 'test'
    ]

    # 🚫 Remove bad emails
    filtered = [
        e for e in emails
        if not any(b in e.lower() for b in blacklist)
    ]

    if not filtered:
        return None

    # 🎯 Prefer domain-matching emails
    domain_matched = [
        e for e in filtered
        if domain in e.split("@")[-1]
    ]

    if domain_matched:
        filtered = domain_matched

    # 🔥 HIGH PRIORITY FIRST
    for keyword in high_priority:
        for email in filtered:
            if keyword in email.lower():
                return email

    # 👍 THEN MEDIUM
    for keyword in medium_priority:
        for email in filtered:
            if keyword in email.lower():
                return email

    # 🧠 SMART FALLBACK: shorter = cleaner
    return sorted(filtered, key=len)[0]


def extract_priority_links(html, base_url):
    links = set()
    matches = re.findall(r'href=["\'](.*?)["\']', html)

    keywords = ['contact', 'about', 'kontakt', 'support']

    for link in matches:
        if any(k in link.lower() for k in keywords):
            if link.startswith("http"):
                links.add(link)
            elif link.startswith("/"):
                links.add(base_url + link)

    return list(links)[:3]


# ---------------- CORE ---------------- #

def fetch_email_from_url(base_url):
    collected_emails = set()

    for path in COMMON_PATHS:
        url = base_url + path

        try:
            response = requests.get(url, headers=HEADERS, timeout=REQUEST_TIMEOUT)

            if response.status_code != 200:
                continue

            html = response.text

            collected_emails.update(extract_emails(html))

            # Homepage → find extra priority links
            if path == "":
                priority_links = extract_priority_links(html, base_url)

                for link in priority_links:
                    try:
                        r = requests.get(link, headers=HEADERS, timeout=REQUEST_TIMEOUT)
                        collected_emails.update(extract_emails(r.text))
                    except:
                        continue

        except requests.RequestException:
            continue

    return pick_best_email(collected_emails, base_url)


def process_domain(domain):
    try:
        base_urls = [f"https://{domain}", f"http://{domain}"]

        for base_url in base_urls:
            if not is_valid_url(base_url):
                continue

            email = fetch_email_from_url(base_url)
            if email:
                return {"domain": domain, "email": email}

        return None  # ❗ IMPORTANT: return None if no email

    except Exception as e:
        logging.error(f"Error processing {domain}: {e}")
        return None


# ---------------- MAIN ---------------- #

def main(input_csv, output_csv):
    df = pd.read_csv(input_csv)
    total = len(df)

    with open(output_csv, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["domain", "email"])
        writer.writeheader()

        with ThreadPoolExecutor(max_workers=MAX_WORKERS) as executor:
            futures = {
                executor.submit(process_domain, row["domain"]): row["domain"]
                for _, row in df.iterrows()
            }

            completed = 0
            found = 0

            for future in as_completed(futures):
                domain = futures[future]

                try:
                    result = future.result(timeout=FUTURE_TIMEOUT)

                    if result:  # ✅ only write if email exists
                        writer.writerow(result)
                        found += 1
                    else:
                        logging.info(f"No email found for {domain}")

                except Exception as e:
                    logging.error(f"Timeout/Error for {domain}: {e}")

                completed += 1
                print(f"[{completed}/{total}] Done: {domain} | Found: {found}")

    print(f"✅ Finished. Emails found: {found}/{total}")


# ---------------- RUN ---------------- #

if __name__ == "__main__":
    main("input.csv", "output.csv")