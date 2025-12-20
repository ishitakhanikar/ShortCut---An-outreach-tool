"use client"

import type React from "react"

import { useState, useRef, useEffect } from "react"
import { cn } from "@/lib/utils"
import gsap from "gsap"
import { ScrollTrigger } from "gsap/ScrollTrigger"

gsap.registerPlugin(ScrollTrigger)

export function FormSection() {
  const sectionRef = useRef<HTMLElement>(null)
  const headerRef = useRef<HTMLDivElement>(null)
  const formRef = useRef<HTMLFormElement>(null)
  const [formData, setFormData] = useState({
    fullName: "",
    companyName: "",
    mentorId: "",
    week: "",
  })
  const [result, setResult] = useState<any>(null)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState("")

  useEffect(() => {
    if (!sectionRef.current || !headerRef.current || !formRef.current) return

    const ctx = gsap.context(() => {
      gsap.fromTo(
        headerRef.current,
        { x: -60, opacity: 0 },
        {
          x: 0,
          opacity: 1,
          duration: 1,
          ease: "power3.out",
          scrollTrigger: {
            trigger: headerRef.current,
            start: "top 90%",
            toggleActions: "play none none reverse",
          },
        },
      )

      gsap.fromTo(
        formRef.current,
        { y: 40, opacity: 0 },
        {
          y: 0,
          opacity: 1,
          duration: 0.8,
          ease: "power3.out",
          scrollTrigger: {
            trigger: formRef.current,
            start: "top 90%",
            toggleActions: "play none none reverse",
          },
        },
      )
    }, sectionRef)

    return () => ctx.revert()
  }, [])

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault()
    setLoading(true)
    setError("")
    setResult(null)

    try {
      const res = await fetch("http://localhost:8000/draft-mail", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({
          name: formData.fullName,
          company: formData.companyName,
          mentor_id: formData.mentorId,
          week: formData.week,
        }),
      })

      const data = await res.json()
      setResult(data)
      await navigator.clipboard.writeText(data.emailContent)
    } catch (err) {
      setError("Failed to generate email")
    } finally {
      setLoading(false)
    }
  }

  const handleChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    setFormData((prev) => ({
      ...prev,
      [e.target.name]: e.target.value,
    }))
  }

  return (
    <section ref={sectionRef} id="form" className="relative py-32 pl-6 md:pl-28 pr-6 md:pr-12 pb-32 my-[0] pt-32">
      {/* Section header */}
      <div ref={headerRef} className="mb-16">
        <span className="font-mono text-[10px] uppercase tracking-[0.3em] text-accent">01 / USER Input</span>
        <h2 className="mt-4 font-[var(--font-bebas)] text-5xl md:text-7xl tracking-tight">TRY IT OUT</h2>
      </div>

      {/* Form */}
      <form ref={formRef} onSubmit={handleSubmit} className="max-w-2xl space-y-8">
        <div className="grid grid-cols-1 md:grid-cols-2 gap-8">
          <FormField
            label="Full Name"
            name="fullName"
            placeholder="Enter full name"
            value={formData.fullName}
            onChange={handleChange}
          />
          <FormField
            label="Company Name"
            name="companyName"
            placeholder="Enter company name"
            value={formData.companyName}
            onChange={handleChange}
          />
        </div>

        <div className="grid grid-cols-1 md:grid-cols-2 gap-8">
          <FormField
            label="Mentor ID"
            name="mentorId"
            placeholder="Enter mentor ID"
            value={formData.mentorId}
            onChange={handleChange}
          />
          <FormField label="Week" name="week" placeholder="Enter week" value={formData.week} onChange={handleChange} />
        </div>

        <button
          type="submit"
          className="group relative border border-foreground/20 px-8 py-4 font-mono text-xs uppercase tracking-widest text-foreground hover:border-accent hover:text-accent transition-all duration-200 overflow-hidden bg-accent opacity-[0.99]"
        >
          <span className="relative z-10">draft the mail</span>
          <div className="absolute inset-0 bg-accent/10 translate-y-full group-hover:translate-y-0 transition-transform duration-300" />
        </button>
      </form>

      {loading && (
        <p className="mt-6 font-mono text-sm text-accent">
          Drafting email...
        </p>
      )}

      {error && (
        <p className="mt-6 font-mono text-sm text-red-500">
          {error}
        </p>
      )}

      {result && (
        <div className="mt-10 border border-border/40 p-6 space-y-4">
          <p className="font-mono text-xs uppercase tracking-widest text-accent">
            Draft Generated
          </p>

          <p className="text-sm">
            <strong>Possible Emails:</strong>
          </p>

          <ul className="list-disc pl-6 text-sm">
            {result.emailGuesses?.map((email: string) => (
              <li key={email}>{email}</li>
            ))}
          </ul>

          <p className="mt-4 text-sm font-semibold">Email Draft:</p>

          <pre className="whitespace-pre-wrap text-sm bg-muted/10 p-4 rounded">
            {result.emailContent}
          </pre>

          <a
            href={result.mailtoLink}
            onClick={() => console.log("MAILTO LINK 👉", result.mailtoLink)}
            className="inline-block mt-4 font-mono text-xs uppercase tracking-widest text-accent underline"
          >
            Open in Mail
          </a>
        </div>
      )}
    </section>
  )
}

function FormField({
  label,
  name,
  placeholder,
  value,
  onChange,
}: {
  label: string
  name: string
  placeholder: string
  value: string
  onChange: (e: React.ChangeEvent<HTMLInputElement>) => void
}) {
  return (
    <div className="relative">
      <label className="font-mono text-[10px] uppercase tracking-[0.3em] mb-3 block text-accent">
        {label}
      </label>
      <input
        type="text"
        name={name}
        placeholder={placeholder}
        value={value}
        onChange={onChange}
        className={cn(
          "w-full bg-transparent border-b border-border/40 px-0 py-3",
          "font-mono text-sm text-foreground placeholder:text-muted-foreground/40",
          "focus:outline-none focus:border-accent transition-colors duration-200",
        )}
      />
    </div>
  )
}
