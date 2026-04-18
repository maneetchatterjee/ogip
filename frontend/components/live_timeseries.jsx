"use client";

import { useEffect, useState } from "react";
import TimeseriesChart from "./timeseries_chart";
import { API_BASE } from "../lib/api";

export default function LiveTimeseries({ symbol, metric = "price", pollSeconds = 15, title }) {
  const [data, setData] = useState([]);
  const [error, setError] = useState("");

  useEffect(() => {
    let active = true;

    const load = async () => {
      try {
        const response = await fetch(`${API_BASE}/timeseries?asset_symbol=${symbol}&metric=${metric}`, { cache: "no-store" });
        if (!response.ok) {
          throw new Error(`Status ${response.status}`);
        }
        const rows = await response.json();
        if (active) {
          setData(
            rows.map((row) => ({
              timestamp: new Date(row.timestamp).toLocaleTimeString(),
              value: Number(row.value.toFixed(2)),
            }))
          );
          setError("");
        }
      } catch (err) {
        if (active) {
          setError(err.message);
        }
      }
    };

    load();
    const intervalId = setInterval(load, pollSeconds * 1000);
    return () => {
      active = false;
      clearInterval(intervalId);
    };
  }, [symbol, metric, pollSeconds]);

  return (
    <div className="card">
      <h3 className="mb-2 text-lg font-semibold">{title}</h3>
      {error ? <p className="text-red-400">{error}</p> : <TimeseriesChart data={data} label={`${symbol} ${metric}`} />}
    </div>
  );
}
