'use client'

import { useEffect, useState } from 'react'
import { supabase } from '@/lib/supabase'

export default function LibraryPage() {
  const [courses, setCourses] = useState([])
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    loadLibrary()
  }, [])

  const loadLibrary = async () => {
    try {
      const { data: { user } } = await supabase.auth.getUser()
      if (!user) return

      const { data, error } = await supabase
        .from('courses')
        .select(`
          *,
          videos (*),
          quizzes (*)
        `)
        .eq('user_id', user.id)

      if (error) throw error
      setCourses(data || [])
    } catch (err) {
      console.error('Failed to load library:', err)
    } finally {
      setLoading(false)
    }
  }

  if (loading) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <div>Loading library...</div>
      </div>
    )
  }

  return (
    <div className="min-h-screen p-8">
      <div className="max-w-7xl mx-auto">
        <h1 className="text-3xl font-bold mb-8">My Library</h1>

        {courses.length === 0 ? (
          <div className="text-center py-12">
            <p className="text-gray-600">Your library is empty.</p>
            <p className="text-sm text-gray-500 mt-2">Start by scraping some courses!</p>
          </div>
        ) : (
          <div className="space-y-6">
            {courses.map((course: any) => (
              <div key={course.id} className="border rounded-lg p-6">
                <h2 className="text-xl font-semibold mb-4">{course.course_name}</h2>
                <div className="grid grid-cols-2 gap-4 text-sm">
                  <div>
                    <p className="text-gray-600">Videos: {course.videos?.length || 0}</p>
                  </div>
                  <div>
                    <p className="text-gray-600">Quizzes: {course.quizzes?.length || 0}</p>
                  </div>
                </div>
              </div>
            ))}
          </div>
        )}
      </div>
    </div>
  )
}
