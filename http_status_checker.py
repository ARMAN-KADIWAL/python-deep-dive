# HTTP Status Checker
# Purpose: Check whether a website/server is responding and show its HTTP status code.
# Useful in AIOps/DevOps to quickly test if a web app (for example a Docker nginx container) is up.

# urllib is Python's built-in library for making HTTP requests (no extra install needed).
import urllib.request
import urllib.error
import sys


def check_url(url):
    # Create a request with a simple User-Agent so some servers do not block it.
    request = urllib.request.Request(url, headers={"User-Agent": "http-status-checker/1.0"})

    try:
        # Send the request and wait maximum 5 seconds for a response.
        with urllib.request.urlopen(request, timeout=5) as response:
            # response.status holds codes like 200 (OK) or 301 (redirect handled by urllib).
            print(f"{url} -> {response.status} {response.reason} (server is responding)")
            return response.status
    except urllib.error.HTTPError as error:
        # HTTPError means the server replied, but with an error code like 404 or 500.
        print(f"{url} -> {error.code} {error.reason} (server replied with an error)")
        return error.code
    except urllib.error.URLError as error:
        # URLError means we could not reach the server at all (down, wrong URL, no network).
        print(f"{url} -> could not connect: {error.reason}")
        return None


if __name__ == "__main__":
    # Take the URL from the command line if given, otherwise check a local Docker-style address.
    target = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:8080"

    # Add http:// automatically if the user typed only a domain like example.com.
    if not target.startswith(("http://", "https://")):
        target = "http://" + target

    check_url(target)
