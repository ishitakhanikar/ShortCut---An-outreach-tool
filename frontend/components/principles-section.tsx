"use client"

import { useRef, useEffect } from "react"
import { HighlightText } from "@/components/highlight-text"
import gsap from "gsap"
import { ScrollTrigger } from "gsap/ScrollTrigger"

gsap.registerPlugin(ScrollTrigger)

export function PrinciplesSection() {
  const sectionRef = useRef<HTMLElement>(null)
  const headerRef = useRef<HTMLDivElement>(null)
  const principlesRef = useRef<HTMLDivElement>(null)

  const principles = [
    {
      number: "01",
      titleParts: [
        { text: "INTERFACE", highlight: true },
        { text: " MINIMALISM", highlight: false },
      ],
      description: "Reduce until only the essential remains. Every element earns its place.",
      align: "left",
    },
    {
      number: "02",
      titleParts: [
        { text: "SYSTEMS", highlight: true },
        { text: " OVER SCREENS", highlight: false },
      ],
      description: "Design behaviors, not just layouts. Build logic that scales.",
      align: "right",
    },
    {
      number: "03",
      titleParts: [
        { text: "CONTROLLED ", highlight: false },
        { text: "TENSION", highlight: true },
      ],
      description: "Balance between restraint and expression. Confidence without excess.",
      align: "left",
    },
    {
      number: "04",
      titleParts: [
        { text: "SIGNAL ", highlight: false },
        { text: "CLARITY", highlight: true },
      ],
      description: "Communication that cuts through noise. Precision in every interaction.",
      align: "right",
    },
  ]

  useEffect(() => {
    if (!sectionRef.current || !headerRef.current || !principlesRef.current) return

    const ctx = gsap.context(() => {
      // Header slide in
      gsap.from(headerRef.current, {
        x: -60,
        opacity: 0,
        duration: 1,
        ease: "power3.out",
        scrollTrigger: {
          trigger: headerRef.current,
          start: "top 85%",
          toggleActions: "play none none reverse",
        },
      })

      // Each principle slides in from its aligned side
      const articles = principlesRef.current?.querySelectorAll("article")
      articles?.forEach((article, index) => {
        const isRight = principles[index].align === "right"
        gsap.from(article, {
          x: isRight ? 80 : -80,
          opacity: 0,
          duration: 1,
          ease: "power3.out",
          scrollTrigger: {
            trigger: article,
            start: "top 85%",
            toggleActions: "play none none reverse",
          },
        })
      })
    }, sectionRef)

    return () => ctx.revert()
  }, [])

  return (
    null
  )
}
