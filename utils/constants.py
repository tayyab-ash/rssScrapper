import os

from box import Box
import yaml


config = Box(yaml.safe_load(open("config.yaml")))

# Environment settings win over config.yaml, so addresses need not be committed.
config.mongodb.uri = os.environ.get("MONGODB_URI", config.mongodb.uri)
config.mongodb.name = os.environ.get("NEWS_DB_NAME", config.mongodb.name)
