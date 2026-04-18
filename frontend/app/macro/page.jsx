import { getJson } from "../../lib/api";

export default async function MacroPage() {
  const macro = await getJson("/macro");

  return (
    <main className="card">
      <h2 className="mb-4 text-xl font-semibold">Macro Indicators</h2>
      <div className="overflow-x-auto">
        <table className="w-full text-left text-sm">
          <thead>
            <tr className="border-b border-slate-800 text-slate-400">
              <th className="py-2">Indicator</th>
              <th>Country</th>
              <th>Frequency</th>
              <th>Value</th>
              <th>Timestamp</th>
            </tr>
          </thead>
          <tbody>
            {macro.map((row) => (
              <tr key={row.id} className="border-b border-slate-900">
                <td className="py-2">{row.indicator}</td>
                <td>{row.country}</td>
                <td>{row.frequency}</td>
                <td>{row.value}</td>
                <td>{new Date(row.timestamp).toLocaleString()}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </main>
  );
}
