import hashlib
from shardrouter.strategies import BaseShardStrategy


class HashShardStrategy(BaseShardStrategy):
    def __init__(self, shard_count: int):
        self.shard_count = shard_count

    @staticmethod
    def stable_hash(key: str) -> int:
        return int(hashlib.sha256(key.encode()).hexdigest(), 16)

    def get_shard(self, key) -> int:
        return self.stable_hash(key) % self.shard_count