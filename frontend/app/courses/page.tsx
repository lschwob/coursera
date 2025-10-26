'use client'

import { useEffect, useState } from 'react'
import { getCourses } from '@/lib/api'
import { supabase } from '@/lib/supabase'

export default function CoursesPage() {
  const [courses, setCourses] = useState([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState('')

  useEffect(() => {
    loadCourses()
  }, [])

  const loadCourses = async () => {
    try {
      const { data: { user } } = await supabase.auth.getUser()
      if (!user) {
        setError('Not authenticated')
        return
      }

      const data = await getCourses(user.id)
      setCourses(data.courses || [])
    } catch (err: any) {
      setError(err.message || 'Failed to load courses')
    } finally {
      setLoading(false)
    }
  }

  if (loading) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <div>Loading courses...</div>
      </div>
    )
  }

  if (error) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <div className="text-red-600">{error}</div>
      </div>
    )
  }

  return (
    <div className="min-h-screen p-8">
      <div className="max-w-7xl mx-auto">
        <h1 className="text-3xl font-bold mb-8">My Coursera Courses</h1>

        {courses.length === 0 ? (
          <div className="text-center py-12">
            <p className="text-gray-600">No courses found.</p>
            <p className="text-sm text-gray-500 mt-2">Make sure you have configured your CAUTH token.</p>
          </div>
        ) : (
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
            {courses.map((course: any) => (
              <div key={course.id} className="border rounded-lg p-6 hover:shadow-lg transition-shadow">
                <h2 className="text-xl font-semibold mb-2">{course.name}</h2>
                <p className="text-sm text-gray-600 mb-4">ID: {course.id}</p>
                <button className="w-full px-4 py-2 bg-blue-600 text-white rounded-md hover:bg-blue-700">
                  Scrape Course
                </button>
              </div>
            ))}
          </div>
        )}
      </div>
    </div>
  )
}
