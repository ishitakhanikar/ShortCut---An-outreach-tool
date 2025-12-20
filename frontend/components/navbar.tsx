export function Navbar() {
  return (
    <nav className="fixed top-0 left-0 right-0 z-50 border-b border-border bg-background/80 backdrop-blur-sm">
      <div className="max-w-7xl mx-auto px-6 py-4 flex items-center justify-between">
        <div className="flex items-center gap-3">
          <img src="/logo.svg" alt="Logo" className="w-8 h-8" />
          <span className="text-sm font-medium">SHORTCUT</span>
        </div>

        {/* Empty right side for future navigation items */}
        <div />
      </div>
    </nav>
  )
}
