import { HeroSection } from "@/components/hero-section"
import { FormSection } from "@/components/form-section"
import { WorkSection } from "@/components/work-section"
import { PrinciplesSection } from "@/components/principles-section"
import { ColophonSection } from "@/components/colophon-section"
import { FooterSection } from "@/components/footer-section"
import { Navbar } from "@/components/navbar"


export default function Page() {
  return (
    <main className="relative min-h-screen">
      <Navbar />
      <div className="grid-bg fixed inset-0 opacity-30" aria-hidden="true" />

      <div className="relative z-10 pt-20">
        <HeroSection />
        <FormSection />
        <WorkSection />
        <PrinciplesSection />
        <ColophonSection />
        <FooterSection />
      </div>
    </main>
  )
}
