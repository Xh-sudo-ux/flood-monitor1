import { createRouter, createWebHistory } from 'vue-router'
import RiskPage from '../views/RiskPage.vue'
import ImageLibrary from '../views/ImageLibrary.vue'
import MapView from '../views/MapView.vue'

const routes = [
  {
    path: '/',
    redirect: '/history-image'
  },
  {
    path: '/map',
    name: 'Map',
    component: MapView
  },
  {
    path: '/risk',
    name: 'Risk',
    component: RiskPage
  },
  {
    path: '/history-image',
    name: 'HistoryImage',
    component: ImageLibrary
  }
]

const router = createRouter({
  history: createWebHistory(),
  routes
})

export default router
