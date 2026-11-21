import { lazy, Suspense } from 'react'
import { Routes, Route } from 'react-router-dom'
import { Center, Spinner } from '@chakra-ui/react'
import Layout from './components/Layout'

const TopicOverview = lazy(() => import('./pages/TopicOverview'))
const TopicDeepDive = lazy(() => import('./pages/TopicDeepDive'))
const Timeline = lazy(() => import('./pages/Timeline'))
const EmotionAnalysis = lazy(() => import('./pages/EmotionAnalysis'))
const DocumentSearch = lazy(() => import('./pages/DocumentSearch'))
const Recommendations = lazy(() => import('./pages/Recommendations'))

function PageFallback() {
  return (
    <Center py={24}>
      <Spinner size="lg" color="blue.500" />
    </Center>
  )
}

function App() {
  return (
    <Suspense fallback={<PageFallback />}>
      <Routes>
        <Route element={<Layout />}>
          <Route path="/" element={<TopicOverview />} />
          <Route path="/topics/:id" element={<TopicDeepDive />} />
          <Route path="/timeline" element={<Timeline />} />
          <Route path="/emotions" element={<EmotionAnalysis />} />
          <Route path="/search" element={<DocumentSearch />} />
          <Route path="/recommendations" element={<Recommendations />} />
        </Route>
      </Routes>
    </Suspense>
  )
}

export default App
