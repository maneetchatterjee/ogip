"use client";

import { useState } from "react";
import TimeseriesChart from "../../components/timeseries_chart";
import { API_BASE } from "../../lib/api";

export default function CorrelationPage() {
  const [leftSymbol, setLeftSymbol] = useState("AAPL");
  const [rightSymbol, setRightSymbol] = useState("BTCUSD");
  const [windowSize, setWindowSize] = useState(8);
  const [result, setResult] = useState(null);
  const [error, setError] = useState("");

  const run = async () => {
    try {
      const response = await fetch(
        `${API_BASE}/correlation?left_symbol=${leftSymbol}&right_symbol=${rightSymbol}&metric=price&rolling_window=${windowSize}`,
        { cache: "no-store" }
      );
      if (!response.ok) {
        throw new Error(`Status ${response.status}`);
      }
      setResult(await response.json());
      setError("");
    } catch (err) {
      setError(err.message);
      setResult(null);
    }
  };

  return (
    <main className="space-y-4">
      <div className="card grid grid-cols-1 gap-3 md:grid-cols-4">
        <input className="rounded bg-slate-800 p-2" value={leftSymbol} onChange={(e) => setLeftSymbol(e.target.value)} />
        <input className="rounded bg-slate-800 p-2" value={rightSymbol} onChange={(e) => setRightSymbol(e.target.value)} />
        <input
          className="rounded bg-slate-800 p-2"
          type="number"
          min={2}
          value={windowSize}
          onChange={(e) => setWindowSize(Number(e.target.value))}
        />
        <button className="rounded bg-blue-600 px-4 py-2" onClick={run}>
          Compute Correlation
        </button>
      </div>

      {error ? <p className="text-red-400">{error}</p> : null}

      {result ? (
        <div className="space-y-4">
          <div className="card">
            <h2 className="text-xl font-semibold">Pearson Correlation</h2>
            <p className="text-2xl">{result.pearson?.toFixed?.(4) ?? "N/A"}</p>
            <p className="text-sm text-slate-400">Aligned points: {result.aligned_points}</p>
          </div>

          <div className="card">
            <h3 className="mb-2 text-lg font-semibold">Rolling Correlation</h3>
            <TimeseriesChart
              data={(result.rolling || []).map((row) => ({
                timestamp: new Date(row.timestamp).toLocaleTimeString(),
                value: row.value,
              }))}
              label="Rolling Pearson"
              color="#34d399"
            />
          </div>
        </div>
      ) : null}
    </main>
  );
}
