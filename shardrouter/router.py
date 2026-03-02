from sqlalchemy import create_engine

class ShardRouter:
    '''

    Args: shards: An object with shard_key and its configuration, If we have done our sharding
                 within three databases (shards), we should have configuration for all 3
        shards = {
            "shard_001": {
                "write": "postgresql://user:pass@host1:5432/db_shard1",
                "read": [
                    "postgresql://user:pass@replica1:5432/db_shard1",
                    "postgresql://user:pass@replica2:5432/db_shard1",
                ]
            },
            "shard_002": {
                "write": "postgresql://user:pass@host2:5432/db_shard2",
                "read": []
            },
        }
        strategy : an object that decides which shard a given key belongs to.
        engine_options: extra engine options to configure connection pool size, timeout, etc/
            engine_options = {
                "pool_size": 10,
                "max_overflow": 20,
                "pool_timeout": 30,
                "pool_recycle": 1800,
            }
    '''
    def __init__(
        self,
        shards: dict,
        strategy,
        engine_options: dict | None = None
    ):
        self.strategy = strategy
        self.engine_options = engine_options or {}

        self.write_engines = {}
        self.read_engines = {}

        for shard_id, config in shards.items():
            # Create write engine
            self.write_engines[shard_id] = create_engine(
                config["write"],
                **self.engine_options
            )

            # Create read engines (list)
            self.read_engines[shard_id] = [
                create_engine(url, **self.engine_options)
                for url in config.get("read", [])
            ]