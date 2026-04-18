# API Examples

Base URL: `http://localhost:8000/api/v1`

## Assets

```bash
curl "http://localhost:8000/api/v1/assets?asset_type=crypto"
```

## Time-series

```bash
curl "http://localhost:8000/api/v1/timeseries?asset_symbol=BTCUSD&metric=price"
```

## Aggregation

```bash
curl "http://localhost:8000/api/v1/timeseries/aggregate?asset_symbol=AAPL&metric=price&aggregation=avg"
```

## Macro

```bash
curl "http://localhost:8000/api/v1/macro?country=US"
```

## Events

```bash
curl "http://localhost:8000/api/v1/events?category=technology"
```

## Correlation

```bash
curl "http://localhost:8000/api/v1/correlation?left_symbol=AAPL&right_symbol=BTCUSD&rolling_window=8"
```
