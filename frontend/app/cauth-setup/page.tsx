'use client'

import { useState } from 'react'
import { validateCauth, storeCauth } from '@/lib/api'
import { supabase } from '@/lib/supabase'
import { useRouter } from 'next/navigation'

export default function CauthSetupPage() {
  const [token, setToken] = useState('')
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')
  const [success, setSuccess] = useState('')
  const router = useRouter()

  const handleValidate = async () => {
    setLoading(true)
    setError('')
    setSuccess('')

    try {
      const { data } = await validateCauth(token)

      if (data.valid) {
        setSuccess('Token is valid! You can now save it.')
      } else {
        setError('Invalid token. Please check your CAUTH token.')
      }
    } catch (err: any) {
      setError(err.message || 'Failed to validate token')
    } finally {
      setLoading(false)
    }
  }

  const handleSave = async () => {
    setLoading(true)
    setError('')
    setSuccess('')

    try {
      const { data: { user } } = await supabase.auth.getUser()
      if (!user) {
        throw new Error('Not authenticated')
      }

      await validateCauth(token)
      await storeCauth(user.id, token)

      setSuccess('CAUTH token saved successfully!')
      setTimeout(() => {
        router.push('/courses')
      }, 2000)
    } catch (err: any) {
      setError(err.message || 'Failed to save token')
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="min-h-screen p-8">
      <div className="max-w-2xl mx-auto">
        <h1 className="text-3xl font-bold mb-8">Setup CAUTH Token</h1>

        <div className="bg-blue-50 border border-blue-200 rounded-lg p-6 mb-6">
          <h2 className="text-lg font-semibold mb-2">How to get your CAUTH token</h2>
          <ol className="list-decimal list-inside space-y-2 text-sm">
            <li>Log in to <a href="https://www.coursera.org" target="_blank" rel="noopener noreferrer" className="text-blue-600 hover:underline">coursera.org</a></li>
            <li>Open Developer Tools (F12)</li>
            <li>Go to the Network tab</li>
            <li>Browse any page on Coursera</li>
            <li>Find a request in the Network tab</li>
            <li>Look for the Cookie header and find CAUTH=your_token</li>
            <li>Copy the token value (everything after CAUTH=)</li>
          </ol>
        </div>

        <div className="space-y-4">
          <div>
            <label htmlFor="cauth-token" className="block text-sm font-medium text-gray-700 mb-2">
              CAUTH Token
            </label>
            <input
              id="cauth-token"
              type="text"
              value={token}
              onChange={(e) => setToken(e.target.value)}
              placeholder="Enter your CAUTH token"
              className="w-full px-4 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500"
            />
          </div>

          {error && (
            <div className="bg-red-100 border border-red-400 text-red-700 px-4 py-3 rounded">
              {error}
            </div>
          )}

          {success && (
            <div className="bg-green-100 border border-green-400 text-green-700 px-4 py-3 rounded">
              {success}
            </div>
          )}

          <div className="flex gap-4">
            <button
              onClick={handleValidate}
              disabled={loading || !token}
              className="px-4 py-2 bg-gray-600 text-white rounded-md hover:bg-gray-700 disabled:opacity-50"
            >
              {loading ? 'Validating...' : 'Validate Token'}
            </button>

            <button
              onClick={handleSave}
              disabled={loading || !token || !success}
              className="px-4 py-2 bg-blue-600 text-white rounded-md hover:bg-blue-700 disabled:opacity-50"
            >
              {loading ? 'Saving...' : 'Save Token'}
            </button>
          </div>
        </div>
      </div>
    </div>
  )
}
