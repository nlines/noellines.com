import data from '~/data/resume.json'

// Whole years since January of `careerStartYear` in resume.json, so the count
// rises each 1 January. The prerendered HTML carries the build-day figure.
// `useState` hands it to the browser so hydration matches, then `onMounted`
// swaps in the visitor's figure.
export function useYearsOfExperience() {
  const currentYears = () => new Date().getFullYear() - data.careerStartYear
  const years = useState('years-of-experience', currentYears)
  onMounted(() => {
    years.value = currentYears()
  })
  return years
}
