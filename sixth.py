import re
import sys
import requests


def download_url_and_get_all_hrefs(url):
  
    hrefs = []

    response = requests.get(url, timeout=10)

    if response.status_code != 200:
        raise Exception(f"Server vratil kod {response.status_code}")

   
    html = response.text


    pattern = r'<a\s[^>]*?href\s*=\s*["\']([^"\']+)["\']'
    hrefs = re.findall(pattern, html, flags=re.IGNORECASE)

    return hrefs


if __name__ == "__main__":
    try:
        url = sys.argv[1]
        hrefs = download_url_and_get_all_hrefs(url)
        for href in hrefs:
            print(href)

    except Exception as e:
        print(f"Program skoncil chybou: {e}")
