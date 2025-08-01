import requests
import hashlib
from dotenv import load_dotenv
import os

load_dotenv()

def fetchKeyTraitsFromURL(url):
    """
        Fetch traits & key from a REST API endpoint.
        Returns a dictionary
    """
    try:
        response = requests.get(url)
        response.raise_for_status()  # Raise an error for bad responses
        return response.json()  # Assuming the response is in JSON format
    except requests.exceptions.RequestException as e:
        print(f"An error occurred: {e}")
        return None
    
def encodeTraitsWithKey(traits, key):
    """
        Encode traits with a key.
        Returns a dictionary
    """
    print(f"Key : {key}")
    if not traits or not key:
        return []
    
    final_traits = []

    for trait in traits:
        
        # Create blake2b hash with the key and digest size=64
        ds_64 = hashlib.blake2b(key=key.encode('utf-8'), digest_size=64)
        #ds_64 = hashlib.blake2b(digest_size=64)
        ds_64.update(trait.encode('utf-8'))  # Encode the trait to bytes
        final_traits.append(ds_64.hexdigest().lower())

    return final_traits

def postFinalTraitsToURL(url, traits):
    """
        Post final traits to a REST API endpoint.
        Returns the response status code
    """
    try:
        response = requests.post(url, json=traits)
        response.raise_for_status()  # Raise an error for bad responses
        return response
    except requests.exceptions.RequestException as e:
        print(f"An error occurred: {e}")
        return None

def main():
    url = os.getenv("URL", "")  # Get URL from environment variable or use default

    data = fetchKeyTraitsFromURL(url)

    # Extract traits from the fetched data | Returns a list
    traits = data.get("traits", []) if data else []

    print(traits)

    # Get the final traits encoded
    final_traits = encodeTraitsWithKey(traits, data.get("key", ""))

    print(final_traits)

    # Hit the final traits
    response = postFinalTraitsToURL(url, final_traits)

    print(f"Response: {response.text}")


if __name__ == "__main__":
    main()