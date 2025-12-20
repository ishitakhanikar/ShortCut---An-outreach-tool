export function FooterSection() {
  const currentYear = new Date().getFullYear()

  return (
    <footer className="border-t border-border bg-background/50 py-8 px-6">
      <div className="mx-auto max-w-7xl flex flex-col items-center justify-center gap-4">
        <p className="text-sm text-muted-foreground text-center">
          © {currentYear} SHORTCUT. All rights reserved.
        </p>

        <div className="flex gap-6 text-xs text-muted-foreground">
          <a
            href="mailto:ishita1.mitblr2023@learner.manipal.edu?subject=HEY%20THERE!&body=Hey,%0A%0AHope%20you’re%20doing%20well!%0A%0AJust%20wanted%20to%20quickly%20reach%20out%20and%20say%20hi."
            className="hover:text-foreground transition-colors"
          >
            Contact
          </a>
        </div>
      </div>
    </footer>
  )
}
