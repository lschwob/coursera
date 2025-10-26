import * as React from "react"

export interface ProgressProps extends React.HTMLAttributes<HTMLDivElement> {
  value: number
  max?: number
}

const Progress = React.forwardRef<HTMLDivElement, ProgressProps>(
  ({ value, max = 100, className, ...props }, ref) => (
    <div
      ref={ref}
      className={`w-full bg-gray-200 rounded-full h-2.5 ${className}`}
      {...props}
    >
      <div
        className="bg-blue-600 h-2.5 rounded-full transition-all duration-300"
        style={{ width: `${(value / max) * 100}%` }}
      />
    </div>
  )
)

Progress.displayName = "Progress"

export { Progress }
