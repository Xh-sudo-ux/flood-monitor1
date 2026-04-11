<script setup>
import { onMounted, ref } from 'vue'
import * as Cesium from 'cesium'
import * as echarts from 'echarts'

// 你的 Cesium Ion 访问令牌
Cesium.Ion.defaultAccessToken = 'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJqdGkiOiI2MjEzNDIzMi1jNGE0LTQyZDEtOTg3Yy1iMmMxNTIyMjZiOGUiLCJpZCI6NDE2MjA3LCJpYXQiOjE3NzU3ODk1OTF9.oSf6-NlH0uIjRVb69AgYlXnmgz8c6lSMzLBOFbuORy0'

// 容器引用
const earthContainer = ref(null)
const chartContainer = ref(null)
let viewer = null
let chart = null

onMounted(() => {
  // 1. 初始化Cesium地球
  viewer = new Cesium.Viewer(earthContainer.value, {
    animation: false,
    baseLayerPicker: false,
    fullscreenButton: false,
    geocoder: false,
    homeButton: false,
    infoBox: false,
    sceneModePicker: false,
    selectionIndicator: false,
    timeline: false,
    navigationHelpButton: false,
    // 正确的地形配置
    terrain: Cesium.Terrain.fromWorldTerrain({
      requestWaterMask: true,
      requestVertexNormals: true
    })
  })

  // 移除Cesium默认logo
  viewer.cesiumWidget.creditContainer.style.display = 'none'

  // 定位到桂林漓江
  viewer.camera.setView({
    destination: Cesium.Cartesian3.fromDegrees(110.30, 25.27, 50000)
  })

  // 2. 初始化ECharts水位监测图
  chart = echarts.init(chartContainer.value)
  const option = {
    title: {
      text: '水位监测',
      left: 'center',
      textStyle: { color: '#fff' }
    },
    tooltip: { trigger: 'axis' },
    grid: { left: '3%', right: '4%', bottom: '3%', containLabel: true },
    xAxis: {
      type: 'category',
      data: ['1时', '3时', '5时', '7时', '9时', '11时', '13时', '15时', '17时', '19时', '21时', '23时'],
      axisLine: { lineStyle: { color: '#fff' } },
      axisLabel: { color: '#fff' }
    },
    yAxis: {
      type: 'value',
      name: '水位 (m)',
      nameTextStyle: { color: '#fff' },
      axisLine: { lineStyle: { color: '#fff' } },
      axisLabel: { color: '#fff' },
      splitLine: { lineStyle: { color: 'rgba(255,255,255,0.1)' } }
    },
    series: [{
      name: '水位',
      type: 'line',
      data: [12.5, 13.2, 14.1, 15.3, 16.2, 17.5, 18.1, 17.8, 16.9, 15.8, 14.5, 13.8],
      lineStyle: { color: '#4CAF50' },
      areaStyle: {
        color: new echarts.graphic.LinearGradient(0, 0, 0, 1, [
          { offset: 0, color: 'rgba(76,175,80,0.5)' },
          { offset: 1, color: 'rgba(76,175,80,0.1)' }
        ])
      }
    }]
  }
  chart.setOption(option)

  // 响应窗口大小变化
  window.addEventListener('resize', () => {
    viewer?.resize()
    chart?.resize()
  })
})
</script>

<template>
  <div class="app-container">
    <!-- Cesium地球容器 -->
    <div ref="earthContainer" class="earth-container"></div>
    <!-- ECharts水位监测图容器 -->
    <div ref="chartContainer" class="chart-container"></div>
    <!-- 路由出口：用来加载遥感、风险页面 -->
    <router-view />
  </div>
</template>

<style>
* { margin: 0; padding: 0; box-sizing: border-box; }
html, body, .app-container { width: 100%; height: 100%; overflow: hidden; }
.earth-container { width: 100%; height: 100%; }
.chart-container {
  position: absolute; top: 20px; left: 20px;
  width: 300px; height: 200px;
  background: rgba(0,0,0,0.7); border-radius: 8px; z-index: 10;
  pointer-events: none;
}
</style>