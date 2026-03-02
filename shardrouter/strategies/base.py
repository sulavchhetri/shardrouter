from abc import ABC, abstractmethod

class BaseShardStrategy(ABC):
    @abstractmethod
    def get_shard(self, key) -> int:
        """Return shard_id for given key"""
        pass