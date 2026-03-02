from shardrouter.strategies import BaseShardStrategy

class RangeShardStrategy(BaseShardStrategy):
    def __init__(self, ranges: dict):
        """
        ranges example:
        {
            (0, 100000): 0,
            (100001, 200000): 1
        }
        """
        self.ranges = ranges

    def get_shard(self, key) -> int:
        for (start, end), shard_id in self.ranges.items():
            if start <= key <= end:
                return shard_id
        raise ValueError("Key out of shard ranges")