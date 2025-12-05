from pathlib import Path
from cryptography.hazmat.primitives.asymmetric import x25519
from cryptography.hazmat.primitives import serialization

class CryptoManager:

    # just a place holder for now
    def __init__(self):
        if self.IDENTITY_PATH.exists():
            self.identity_key = self._load_key()
            print("Loaded existing identity key...")

        else:
            self.identity_key = self._generate_identity_key()
            self._save_key(self.identity_key)
            print("Generated new identity key and saved it...")

    #stores the file in home dir
    IDENTITY_PATH = Path.home() / ".mini_signal_identity"

    # generates an identity key using x25519
    def _generate_identity_key(self):
        return x25519.X25519PrivateKey.generate()

    #serialization process - 
    def _serialize_identity_key(self, key):
        return key.private_bytes(
            encoding = serialization.Encoding.Raw,
            format = serialization.PrivateFormat.Raw,
            encryption_algorithm = serialization.NoEncryption()
        )

    #deserialization process -
    def _deserialize_identity_key(self, data):
        return x25519.X25519PrivateKey.from_private_bytes(data)

    #saving key into a dir
    def _save_key(self, key):
        data = self._serialize_identity_key(key)
        self.IDENTITY_PATH.write_bytes(data)

    #loads a usable key
    def _load_key(self):
        data = self.IDENTITY_PATH.read_bytes()
        return self._deserialize_identity_key(data)