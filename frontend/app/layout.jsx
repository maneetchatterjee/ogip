import "./globals.css";
import Navbar from "../components/navbar";

export const metadata = {
  title: "OGIP",
  description: "Open Global Intelligence Platform dashboard",
};

export default function RootLayout({ children }) {
  return (
    <html lang="en">
      <body className="min-h-screen p-6">
        <h1 className="mb-2 text-3xl font-bold">Open Global Intelligence Platform</h1>
        <p className="mb-6 text-slate-400">Global data + finance intelligence (open-source core)</p>
        <Navbar />
        {children}
      </body>
    </html>
  );
}
