import time
import hmac
import hashlib
import struct
import base64
import json
import urllib.request
import urllib.error

def generate_totp(email, time_step=30):
    # Secret key = email + "HENNGECHALLENGE004"
    secret = (email + "HENNGECHALLENGE004").encode('ascii')
    
    # Calculate intervals elapsed
    t = int(time.time() / time_step)
    
    # Pack t as an 8-byte big-endian integer
    t_bytes = struct.pack(">Q", t)
    
    # Generate HMAC-SHA-512
    hm_digest = hmac.new(secret, t_bytes, hashlib.sha512).digest()
    
    # Dynamic Truncation
    offset = hm_digest[-1] & 0x0f
    truncated_bytes = hm_digest[offset : offset + 4]
    
    # Convert to 31-bit big-endian unsigned integer
    truncated_int = struct.unpack(">I", truncated_bytes)[0] & 0x7fffffff
    
    # Obtain 10-digit TOTP
    totp_code = truncated_int % (10**10)
    return f"{totp_code:010d}"

def submit(email, gist_url):
    totp = generate_totp(email)
    print(f"Generated TOTP Code: {totp}")
    
    # Base64 authentication credentials (email:totp)
    auth_str = f"{email}:{totp}"
    auth_b64 = base64.b64encode(auth_str.encode('utf-8')).decode('utf-8')
    
    headers = {
        "Authorization": f"Basic {auth_b64}",
        "Content-Type": "application/json"
    }
    
    payload = {
        "github_url": gist_url,
        "contact_email": email,
        "solution_language": "python"
    }
    
    url = "https://api.challenge.hennge.com/challenges/backend-recursion/004"
    req = urllib.request.Request(
        url,
        data=json.dumps(payload).encode('utf-8'),
        headers=headers,
        method="POST"
    )
    
    try:
        print("Sending submission POST request...")
        with urllib.request.urlopen(req) as response:
            status_code = response.getcode()
            body = response.read().decode('utf-8')
            print(f"HTTP Status Code: {status_code}")
            print(f"Server Response: {body}")
            if status_code == 200:
                print("Congratulations! Submission succeeded.")
    except urllib.error.HTTPError as e:
        print(f"HTTP Error: {e.code}")
        print(f"Response Body: {e.read().decode('utf-8')}")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    # TODO: Replace these with your actual details before running!
    email = "YOUR_EMAIL_HERE"
    gist_url = "YOUR_GIST_URL_HERE"
    
    if email == "YOUR_EMAIL_HERE" or gist_url == "YOUR_GIST_URL_HERE":
        print("Please edit submit.py and set your 'email' and 'gist_url' before running this script.")
    else:
        submit(email, gist_url)
