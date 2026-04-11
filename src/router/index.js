import { createRouter, createWebHistory } from 'vue-router'
import RiskPage from '../views/RiskPage.vue'

const routes = [
  {
    path: '/risk',
    name: 'Risk',
    component: RiskPage
  }
]

const router = createRouter({
  history: createWebHistory(),
  routes
})

export default router