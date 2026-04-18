import Link from "next/link";

const links = [
  { href: "/", label: "Dashboard" },
  { href: "/markets", label: "Markets" },
  { href: "/macro", label: "Macro" },
  { href: "/correlation", label: "Correlation Explorer" },
];

export default function Navbar() {
  return (
    <nav className="mb-6 flex flex-wrap gap-2">
      {links.map((item) => (
        <Link key={item.href} href={item.href} className="rounded-lg border border-slate-700 px-3 py-2 text-sm hover:bg-slate-800">
          {item.label}
        </Link>
      ))}
    </nav>
  );
}
