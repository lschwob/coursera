const API_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000'

export async function validateCauth(token: string) {
  const response = await fetch(`${API_URL}/auth/cauth/validate`, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
    },
    body: JSON.stringify({ cauth_token: token }),
  })
  return response.json()
}

export async function storeCauth(userId: string, token: string) {
  const response = await fetch(`${API_URL}/auth/cauth/store`, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
    },
    body: JSON.stringify({ user_id: userId, cauth_token: token }),
  })
  return response.json()
}

export async function startScraping(courseId: string, courseName: string, userId: string) {
  const response = await fetch(`${API_URL}/scrape/course`, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
    },
    body: JSON.stringify({ course_id: courseId, course_name: courseName, user_id: userId }),
  })
  return response.json()
}

export async function getScrapingProgress(jobId: string) {
  const response = await fetch(`${API_URL}/scrape/progress/${jobId}`)
  return response.json()
}

export async function getCourses(userId: string) {
  const response = await fetch(`${API_URL}/courses/?user_id=${userId}`)
  return response.json()
}
