'use client'

import Link from 'next/link'
import { useAuthStore } from '@/lib/stores/auth'
import { useEffect } from 'react'

export function Nav() {
  const { user, loading } = useAuthStore()

  if (loading) {
    return null
  }

  return (
    <nav className="border-b">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="flex justify-between h-16">
          <div className="flex">
            <Link href="/" className="flex items-center px-2 py-2 text-xl font-bold">
              Coursera Platform
            </Link>
            {user && (
              <div className="ml-10 flex items-center space-x-4">
                <Link href="/dashboard" className="px-3 py-2 text-sm font-medium hover:text-gray-900">
                  Dashboard
                </Link>
                <Link href="/courses" className="px-3 py-2 text-sm font-medium hover:text-gray-900">
                  Courses
                </Link>
                <Link href="/scraping" className="px-3 py-2 text-sm font-medium hover:text-gray-900">
                  Scraping
                </Link>
                <Link href="/library" className="px-3 py-2 text-sm font-medium hover:text-gray-900">
                  Library
                </Link>
              </div>
            )}
          </div>
          <div className="flex items-center">
            {user ? (
              <span className="text-sm text-gray-700">{user.email}</span>
            ) : (
              <Link href="/login" className="px-3 py-2 text-sm font-medium">
                Sign In
              </Link>
            )}
          </div>
        </div>
      </div>
    </nav>
  )
}
