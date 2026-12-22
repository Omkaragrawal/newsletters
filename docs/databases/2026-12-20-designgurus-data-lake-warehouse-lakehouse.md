---
title: "Data Lake vs Data Warehouse vs Lakehouse: How to Choose the Right Analytics Architecture"
source: "System Design Nuggets"
date: 2026-12-20
topic: databases
tags: [data-engineering, olap, columnar, object-storage, lakehouse]
link: "https://designgurus.substack.com/p/data-lake-vs-data-warehouse-vs-lakehouse"
gmail_thread: "1a293c295e383222"
---

## Summary

A guide to the three analytics storage architectures, framed by a marketplace company whose finance, data science and product teams all want data in different shapes. The free part explains why analytics needs storage separate from the OLTP database, why columnar layouts win for scans, and the data warehouse in detail (schema-on-write, dimensional modelling, ACID, governance, storage-compute separation) with its strengths and weaknesses. The data lake, the lakehouse with open table formats (Iceberg, Delta Lake, Hudi), how table formats work, and the decision guide are behind the paywall. Paid post: only the free preview is covered.

## Key takeaways

- Warehouse, lake and lakehouse answer one question differently: where analytical data lives and who can trust it. A warehouse gives structure and speed, a lake gives cheap flexibility, a lakehouse adds warehouse-like guarantees (transactions, schema evolution, time travel) on lake storage.
- Don't run analytics on the OLTP database: analytical queries scan millions of rows but few columns, and a heavy scan competes with customer-facing traffic.
- Columnar storage reads only the columns a query needs (three of fifty cuts reads by an order of magnitude), compresses well with dictionary and run-length encoding, and suits vectorized execution; every modern analytics stack is built on it.
- Warehouses are schema-on-write with fact and dimension tables (star or snowflake schema): upfront modelling cost in exchange for known shape and quality, fast high-concurrency SQL, ACID loads and fine-grained governance.
- Warehouse weaknesses: costly storage for raw or rarely queried history, poor fit for unstructured data and ML training that wants direct file access, and lock-in through proprietary formats.
- The failure mode of a raw-files lake without table semantics: nobody knows which folder is current, which files are duplicates, or whether a writer finished before a reader started.

## Links

- [Data Lake vs Data Warehouse vs Lakehouse](https://designgurus.substack.com/p/data-lake-vs-data-warehouse-vs-lakehouse) — The post itself; the free preview ends after the data warehouse section.
- [7 Types of Databases Every Engineer Should Know](https://designgurus.substack.com/p/7-types-of-databases-every-engineer) — Companion post comparing database categories, including columnar, document and time-series stores. (not read: from issue text)

## Packages and tools

- [Snowflake](https://www.snowflake.com/) — Cloud data warehouse with separate storage and compute. · area: databases-orms
- [Google BigQuery](https://cloud.google.com/bigquery) — Serverless cloud data warehouse. · area: databases-orms
- [Amazon Redshift](https://aws.amazon.com/redshift/) — AWS's columnar data warehouse. · area: databases-orms
- [Azure Synapse Analytics](https://azure.microsoft.com/en-us/products/synapse-analytics) — Microsoft's analytics and warehouse service. · area: databases-orms
- [Apache Iceberg](https://iceberg.apache.org/) — Open table format adding transactions, schema evolution and time travel on object storage. · area: databases-orms
- [Delta Lake](https://delta.io/) — Open table format for lakehouses. · area: databases-orms
- [Apache Hudi](https://hudi.apache.org/) — Open table format focused on upserts and incremental processing. · area: databases-orms

## Worth learning next

- How Iceberg table metadata works (manifests, snapshots, optimistic commits) and querying it with Athena on S3.
- Streaming OLTP changes into analytics: CDC from Postgres through Kafka into a lake or warehouse.

## Source

- Issue on the web: https://designgurus.substack.com/p/data-lake-vs-data-warehouse-vs-lakehouse
- Email: [open in Gmail](https://mail.google.com/mail/u/0/#all/1a293c295e383222)
