import * as React from "react"

export function Spinner({ className }: { className?: string }) {
  return (
    <div className={`inline-block ${className}`}>
      <div className="animate-spin rounded-full h-8 w-8 border-b-2 border-gray-900"></div>
    </div>
  )
}
