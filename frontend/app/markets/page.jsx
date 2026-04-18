import LiveTimeseries from "../../components/live_timeseries";

export default function MarketsPage() {
  return (
    <main className="grid grid-cols-1 gap-4 lg:grid-cols-2">
      <LiveTimeseries symbol="AAPL" title="AAPL Price" pollSeconds={15} />
      <LiveTimeseries symbol="BTCUSD" title="BTCUSD Price" pollSeconds={15} />
      <LiveTimeseries symbol="MSFT" title="MSFT Price" pollSeconds={15} />
      <LiveTimeseries symbol="ETHUSD" title="ETHUSD Price" pollSeconds={15} />
    </main>
  );
}
