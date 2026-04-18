import LiveTimeSeries from "../../components/LiveTimeseries";

export default function MarketsPage() {
  return (
    <main className="grid grid-cols-1 gap-4 lg:grid-cols-2">
      <LiveTimeSeries symbol="AAPL" title="AAPL Price" pollSeconds={15} />
      <LiveTimeSeries symbol="BTCUSD" title="BTCUSD Price" pollSeconds={15} />
      <LiveTimeSeries symbol="MSFT" title="MSFT Price" pollSeconds={15} />
      <LiveTimeSeries symbol="ETHUSD" title="ETHUSD Price" pollSeconds={15} />
    </main>
  );
}
