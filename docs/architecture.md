# OGIP System Architecture

```text
                        +-------------------+
                        |   Next.js UI      |
                        |  (frontend:3000)  |
                        +---------+---------+
                                  |
                                  | REST polling
                                  v
+----------------+      +---------+---------+       +----------------+
| ETL Connectors | ---> | FastAPI Backend   | --->  | Redis Cache    |
| data_pipeline  |      | (backend:8000)    |       | (redis:6379)   |
+----------------+      +----+----------+---+       +----------------+
                             |          |
               relational ---+          +--- time-series
                             |          |
                     +-------v--+   +---v------------------+
                     |PostgreSQL|   | TimescaleDB          |
                     | assets,  |   | time_series_data     |
                     | macro,   |   | hypertable by time   |
                     | events   |   | partitioned chunks   |
                     +----------+   +----------------------+
```

## Extensibility points

- `backend/services`: add AI insight engines or alerting workers.
- `data_pipeline/sources`: add premium/public connectors without changing APIs.
- `backend/api/routes`: add future account/alert APIs as separate modules.
