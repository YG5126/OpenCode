import hashlib


def legacy_checksum(data: str) -> str:
    return hashlib.md5(data.encode()).hexdigest()
