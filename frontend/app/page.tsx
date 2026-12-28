import { AssistantPreview } from '@/components/home/AssistantPreview'
import { Navbar } from '@/components/home/Navbar'
import { Badge } from '@/components/ui/badge'

export default function Home() {
  return (
    <div className="flex min-h-svh flex-col">
      <Navbar />

      <main className="flex flex-1 items-center bg-[radial-gradient(ellipse_at_top,color-mix(in_oklch,var(--primary)_18%,transparent),transparent_65%)]">
        <div className="grid w-full items-center gap-12 px-[2%] py-16 lg:grid-cols-2">
          <div>
            <Badge variant="secondary" className="mb-5">AI assistant for HEC-RAS</Badge>
            <h1 className="text-4xl font-semibold tracking-tight text-balance md:text-6xl">
              Talk to your <span className="text-primary">river model</span>
            </h1>
            <p className="mt-5 max-w-lg text-lg text-muted-foreground">
              Inspect, check and explain HEC-RAS projects in plain language. The assistant does the legwork, and the engineer makes the decisions.
            </p>
          </div>
          <AssistantPreview />
        </div>
      </main>

      <footer className="border-t border-border px-[2%] py-8 text-center text-sm text-muted-foreground">
        HEC-RAS AI is an independent project, not affiliated with or endorsed by the U.S. Army Corps of Engineers.
      </footer>
    </div>
  )
}
