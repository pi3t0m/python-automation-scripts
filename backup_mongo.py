#!/usr/bin/env python3
import os
import sys
import argparse
from pymongo import MongoClient
import pandas as pd
import json

def main():
    parser = argparse.ArgumentParser(description="Backup MongoDB Atlas collection to JSON/CSV")
    parser.add_argument("--connection", required=True, help="MongoDB Atlas connection string (env: MONGODB_URI)")
    parser.add_argument("--db", required=True, help="Database name")
    parser.add_argument("--collection", required=True, help="Collection name")
    parser.add_argument("--output", required=True, help="Output file (json or csv)")
    parser.add_argument("--limit", type=int, default=0, help="Limit documents (0=all)")
    args = parser.parse_args()

    uri = args.connection or os.getenv("MONGODB_URI")
    if not uri:
        print("Error: Provide --connection or MONGODB_URI env var", file=sys.stderr)
        sys.exit(1)

    client = MongoClient(uri)
    db = client[args.db]
    coll = db[args.collection]

    docs = list(coll.find().limit(args.limit or None))
    client.close()

    if args.output.endswith(".json"):
        with open(args.output, "w") as f:
            json.dump(docs, f, default=str, indent=2)
    elif args.output.endswith(".csv"):
        df = pd.json_normalize(docs)
        df.to_csv(args.output, index=False)
    else:
        print("Error: Output must end with .json or .csv", file=sys.stderr)
        sys.exit(1)

    print(f"Backed up {len(docs)} documents to {args.output}")

if __name__ == "__main__":
    main()
