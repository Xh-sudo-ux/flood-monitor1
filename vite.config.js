import { defineConfig } from 'vite'
import vue from '@vitejs/plugin-vue'
import { fileURLToPath, URL } from 'node:url'
import cesium from 'vite-plugin-cesium' // 关键：处理Cesium静态资源

// https://vitejs.dev/config/
export default defineConfig({
  plugins: [
    vue(),
    cesium() // 必须添加！否则Cesium资源加载失败
  ],
  resolve: {
    alias: {
      '@': fileURLToPath(new URL('./src', import.meta.url))
    }
  },
  server: {
    port: 5173,
    open: true
  },
  build: {
    sourcemap: false
  }
})
