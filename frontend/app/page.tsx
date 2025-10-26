import Link from 'next/link'

export default function Home() {
  return (
    <main className="flex min-h-screen flex-col items-center justify-center p-24">
      <div className="z-10 max-w-5xl w-full items-center justify-center font-mono text-sm">
        <h1 className="text-4xl font-bold mb-8 text-center">
          Coursera Platform
        </h1>
        <div className="grid grid-cols-2 gap-4 mt-8">
          <Link
            href="/login"
            className="border border-gray-300 rounded-lg px-4 py-2 hover:bg-gray-100"
          >
            Login
          </Link>
          <Link
            href="/dashboard"
            className="border border-gray-300 rounded-lg px-4 py-2 hover:bg-gray-100"
          >
            Dashboard
          </Link>
        </div>
      </div>
    </main>
  )
}
