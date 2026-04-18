import LiveTimeseries from "../components/live_timeseries";
import { getJson } from "../lib/api";

export default async function DashboardPage() {
  const [assets, macro, events] = await Promise.all([getJson("/assets"), getJson("/macro"), getJson("/events")]);

  return (
    <main className="space-y-4">
      <section className="grid grid-cols-1 gap-4 md:grid-cols-3">
        <div className="card">
          <h2 className="text-sm text-slate-400">Assets</h2>
          <p className="text-2xl font-semibold">{assets.length}</p>
        </div>
        <div className="card">
          <h2 className="text-sm text-slate-400">Macro Indicators</h2>
          <p className="text-2xl font-semibold">{macro.length}</p>
        </div>
        <div className="card">
          <h2 className="text-sm text-slate-400">Events</h2>
          <p className="text-2xl font-semibold">{events.length}</p>
        </div>
      </section>
      <LiveTimeseries symbol="BTCUSD" title="BTCUSD Live Price (Polling)" pollSeconds={10} />
    </main>
  );
}
