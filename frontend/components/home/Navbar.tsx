import { Waves } from 'lucide-react'
import { ThemeToggle } from '@/components/home/ThemeToggle'

export function Navbar() {
  return (
    <header className="sticky top-0 z-20 border-b border-border bg-background/80 backdrop-blur">
      <nav className="flex h-14 w-full items-center justify-between px-[2%]">
        <a href="#" className="flex items-center gap-2 font-semibold">
          <Waves className="size-5 text-primary" />
          HEC-RAS AI
        </a>
        <ThemeToggle />
      </nav>
    </header>
  )
}
