# L3 Ciberseguridad - RSA Encryption/Decryption
# Author: Adrian Velasquez

import sys

from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import padding
from cryptography.hazmat.primitives.asymmetric.rsa import RSAPublicKey, RSAPrivateKey


def encrypt( m: bytes, k: RSAPublicKey | RSAPrivateKey ) -> bytes:
    """
    Encrypts the input message using RSA encryption with the provided public key.
    :param m: Message to be encrypted, in bytes format.
    :param k: RSA public key to be used for encryption.
    :return: Encrypted message (ciphertext), in bytes format.
    """
    c = k.encrypt(
        m,
        padding.OAEP(
            mgf=padding.MGF1(algorithm=hashes.SHA256()),
            algorithm=hashes.SHA256(),
            label=None
        )
    )
    return c

def decrypt( c: bytes, k: RSAPrivateKey | RSAPublicKey ) -> bytes:
    """
    Decrypts the input ciphertext using RSA decryption with the provided private key.
    :param c: Ciphertext to be decrypted, in bytes format.
    :param k: RSA private key to be used for decryption.
    :return: Decrypted message (plaintext), in bytes format.
    """
    m = k.decrypt(
        c,
        padding.OAEP(
            mgf=padding.MGF1(algorithm=hashes.SHA256()),
            algorithm=hashes.SHA256(),
            label=None
        )
    )
    return m

def get_key( l: str ) -> RSAPublicKey | RSAPrivateKey:
    """
    Retrieves the RSA key (public or private) from a PEM file.
    :param l: Path to the PEM file containing the RSA key.
    :return: RSA public key or private key, depending on the content of the PEM file.
    """
    with open(l, 'rb') as f:
        pem_data = f.read()

    try:
        k = serialization.load_pem_private_key(
            pem_data,
            password=None,
        )
    except ValueError: # if it isnt a private key, try loading it as a public key
        k = serialization.load_pem_public_key(
            pem_data,
        )

    return k

def run() -> None:
    try:
        if len(sys.argv) > 1:
            mode = sys.argv[1].lower()
            file_path = sys.argv[2]
            key_path = sys.argv[3] # path to the PEM file containing the RSA key

            filename = file_path.split("/")[-1] # extract the filename from the file path

            with open(file_path, 'rb') as file:
                f_bytes = file.read() # read the input file to be encrypted/decrypted, in bytes format

            k = get_key( key_path ) # retrieve the RSA key from the PEM file

            if mode == 'e':
                ciphertext = encrypt(f_bytes, k)
                print(">> Encrypted file")
                with open( f"enc_{filename}" , "wb") as file:
                    file.write( ciphertext )

            elif mode == 'd':
                plaintext = decrypt(f_bytes, k)
                print(">> Decrypted file")
                with open( f"dec_{filename}" , "wb") as file:
                    file.write( plaintext )

            else:
                ValueError("Invalid mode. Use 'e' for encryption or 'd' for decryption.")

    except Exception as e:
        print(f">> There was an error: {e}")
        print(">> Invalid mode. Use 'e' for encryption or 'd' for decryption.")
        print(">> Usage: python rsa.py <mode> <file_path> <key_path>")
        print(">> Example: python rsa.py e plaintext.txt public.pem")


if __name__ == '__main__':
    run()
