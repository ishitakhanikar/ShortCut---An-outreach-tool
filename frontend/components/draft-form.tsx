"use client"

import { useState } from "react"

export function DraftForm() {
  const [name, setName] = useState("")
  const [company, setCompany] = useState("")
  const [week, setWeek] = useState("")
  const [result, setResult] = useState<any>(null)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState("")

  const mentorId = "ishita1.mitblr2023@learner.manipal.edu"

  const handleSubmit = async () => {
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
          name,
          company,
          week,
          mentor_id: mentorId,
        }),
      })

      if (!res.ok) {
        throw new Error("Backend error")
      }

      const data = await res.json()
      setResult(data)
    } catch (err) {
      setError("Failed to draft email. Check backend.")
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="space-y-4 max-w-xl">
      <input
        placeholder="Full name"
        onChange={e => setName(e.target.value)}
        className="border p-2 w-full"
      />

      <input
        placeholder="Company name"
        onChange={e => setCompany(e.target.value)}
        className="border p-2 w-full"
      />

      <input
        placeholder="Week number"
        onChange={e => setWeek(e.target.value)}
        className="border p-2 w-full"
      />

      <button
        onClick={handleSubmit}
        disabled={loading}
        className="bg-black text-white px-4 py-2 rounded"
      >
        {loading ? "Drafting..." : "Draft Mail"}
      </button>

      {error && <p className="text-red-600">{error}</p>}

      {result && (
        <div className="border p-4 rounded space-y-2">
          <p className="text-green-600 font-semibold">
            {result.message}
          </p>

          <p><strong>Possible Emails:</strong></p>
          <ul className="list-disc pl-5">
            {result.emailGuesses.slice(0, 5).map((email: string) => (
              <li key={email}>{email}</li>
            ))}
          </ul>

          <p className="font-semibold mt-2">Drafted Email:</p>
          <pre className="whitespace-pre-wrap text-sm">
            {result.emailContent}
          </pre>

          <a
            href={result.mailtoLink}
            className="inline-block mt-3 text-blue-600 underline"
          >
            Open in Mail
          </a>
        </div>
      )}
    </div>
  )
}