"""Example demonstrating Forensic Ghost Index Audit Logging in wElasticsearch."""

from pydantic import BaseModel
from wElasticsearch import WElasticsearch, ForensicModel


class LogEntry(BaseModel):
    service: str
    message: str


def main():
    print("=== wElasticsearch Forensic Audit Log Example ===")

    client = WElasticsearch(hosts="http://localhost:9200", forensic=True)

    print("Forensic audit log configuration active on Elasticsearch Cluster!")


if __name__ == "__main__":
    main()
