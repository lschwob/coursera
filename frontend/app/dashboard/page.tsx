'use client'

import { useEffect, useState } from 'react'
import { supabase } from '@/lib/supabase'
import Link from 'next/link'

export default function DashboardPage() {
  const [user, setUser] = useState<any>(null)
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    checkUser()
  }, [])

  const checkUser = async () => {
    const { data: { user } } = await supabase.auth.getUser()
    setUser(user)
    setLoading(false)
  }

  if (loading) {
    return <div>Loading...</div>
  }

  if (!user) {
    return (
      <div className="flex min-h-screen items-center justify-center">
        <div className="text-center">
          <p className="mb-4">Please sign in to access the dashboard</p>
          <Link href="/login" className="text-blue-500 hover:underline">
            Go to Login
          </Link>
        </div>
      </div>
    )
  }

  return (
    <div className="min-h-screen p-8">
      <div className="max-w-7xl mx-auto">
        <h1 className="text-3xl font-bold mb-8">Dashboard</h1>
        
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
          <Link
            href="/cauth-setup"
            className="p-6 border rounded-lg hover:bg-gray-50"
          >
            <h2 className="text-xl font-semibold mb-2">Setup CAUTH</h2>
            <p className="text-gray-600">Configure your Coursera authentication token</p>
          </Link>
          
          <Link
            href="/courses"
            className="p-6 border rounded-lg hover:bg-gray-50"
          >
            <h2 className="text-xl font-semibold mb-2">My Courses</h2>
            <p className="text-gray-600">View and manage your Coursera courses</p>
          </Link>
          
          <Link
            href="/scraping"
            className="p-6 border rounded-lg hover:bg-gray-50"
          >
            <h2 className="text-xl font-semibold mb-2">Scraping Jobs</h2>
            <p className="text-gray-600">Monitor your scraping progress</p>
          </Link>
          
          <Link
            href="/library"
            className="p-6 border rounded-lg hover:bg-gray-50"
          >
            <h2 className="text-xl font-semibold mb-2">Library</h2>
            <p className="text-gray-600">Browse downloaded content</p>
          </Link>
        </div>
      </div>
    </div>
  )
}
