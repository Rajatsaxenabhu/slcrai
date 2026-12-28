import { Check, ShieldCheck } from 'lucide-react'
import { Badge } from '@/components/ui/badge'
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card'
import { Separator } from '@/components/ui/separator'

const steps = ['Read the project and plan files', 'Inspect cross sections and flow data', 'Draft the change for review']

export function AssistantPreview() {
  return (
    <Card className="shadow-xl">
      <CardHeader className="flex items-center justify-between">
        <CardTitle className="text-sm">Assistant</CardTitle>
        <Badge variant="outline">Illustrative example</Badge>
      </CardHeader>
      <CardContent className="space-y-4 text-sm">
        <p className="ml-auto w-fit max-w-[85%] rounded-xl bg-primary px-3 py-2 text-primary-foreground">
          Where does the water overtop the banks in the 100-year run?
        </p>
        <ul className="space-y-1.5 text-muted-foreground">
          {steps.map((step) => (
            <li key={step} className="flex items-center gap-2">
              <Check className="size-4 text-primary" />
              {step}
            </li>
          ))}
        </ul>
        <figure className="rounded-lg border border-border p-3">
          <svg viewBox="0 0 320 120" role="img" aria-label="Sample river cross section with water above the left bank" className="w-full">
            <path d="M0 52 L55 58 L80 56 L125 100 L190 104 L235 40 L320 30 L320 120 L0 120Z" className="fill-muted" />
            <path d="M0 48 L227 48 L190 104 L125 100 L80 56 L55 58 L0 52Z" className="fill-primary/30" />
            <path d="M0 48 L229 48" className="stroke-primary" strokeWidth="2" />
            <path d="M0 52 L55 58 L80 56 L125 100 L190 104 L235 40 L320 30" fill="none" className="stroke-foreground/60" strokeWidth="1.5" />
          </svg>
          <figcaption className="mt-2 text-xs text-muted-foreground">Sample cross section: water above the left bank</figcaption>
        </figure>
        <Separator />
        <p className="flex items-center gap-2 text-muted-foreground">
          <ShieldCheck className="size-4 text-primary" />
          Changes wait for an engineer&apos;s approval
        </p>
      </CardContent>
    </Card>
  )
}
