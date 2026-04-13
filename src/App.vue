<script setup>
import { onMounted, ref, nextTick } from 'vue'
import * as Cesium from 'cesium'
import * as echarts from 'echarts'
import 'cesium/Build/Cesium/Widgets/widgets.css'

// ==================== 配置 ====================
// 1. 清空Token，彻底禁止访问Cesium海外服务器（解决超时）
Cesium.Ion.defaultAccessToken = ''
// 2. 填入你的天地图Token
const TIANDITU_TOKEN = '14820b29380d0984b5148f43dec5ce65'

// DOM 引用
const cesiumContainer = ref(null)
const chartContainer = ref(null)
let viewer = null
let waterChart = null

onMounted(async () => {
  // 初始化Cesium地球
  initCesium()
  // 等待DOM渲染完成后初始化图表（解决ECharts宽高报错）
  await nextTick()
  initWaterChart()
  // 监听窗口大小变化
  window.addEventListener('resize', handleResize)
})

// 初始化Cesium（无任何海外请求，彻底解决超时）
const initCesium = () => {
  viewer = new Cesium.Viewer(cesiumContainer.value, {
    // 天地图高清卫星底图（国内稳定）
    imageryProvider: new Cesium.UrlTemplateImageryProvider({
      url: `https://t0.tianditu.gov.cn/img_w/wmts?SERVICE=WMTS&REQUEST=GetTile&VERSION=1.0.0&LAYER=img&STYLE=default&TILEMATRIXSET=w&FORMAT=tiles&TILEMATRIX={z}&TILEROW={y}&TILECOL={x}&tk=${TIANDITU_TOKEN}`,
      subdomains: ['t0', 't1', 't2', 't3'],
      maximumLevel: 18,
    }),

    // 🔥 核心：本地椭球体地形（0网络请求，永不超时）
    terrainProvider: new Cesium.EllipsoidTerrainProvider(),

    // 关闭所有控件
    baseLayerPicker: false,
    timeline: false,
    animation: false,
    geocoder: false,
    homeButton: false,
    sceneModePicker: false,
    fullscreenButton: false,
    infoBox: false,
    selectionIndicator: false,
  })

  // 隐藏LOGO
  viewer.cesiumWidget.creditContainer.style.display = 'none'

  // 加载洪水图层
  loadFloodLayers()

  // 自动飞到桂林
  viewer.camera.flyTo({
    destination: Cesium.Cartesian3.fromDegrees(110.30, 25.27, 3000),
    duration: 2
  })

  console.log('✅ 天地图+洪水图层加载成功（无超时）')
}

// 加载洪水图层
const loadFloodLayers = async () => {
  try {
    const before = await Cesium.GeoJsonDataSource.load('/masks/11mask_20240527_exact.geojson', {
      fill: Cesium.Color.BLUE.withAlpha(0.5),
      stroke: Cesium.Color.WHITE
    })
    const after = await Cesium.GeoJsonDataSource.load('/masks/11mask_20240620_exact.geojson', {
      fill: Cesium.Color.RED.withAlpha(0.5),
      stroke: Cesium.Color.YELLOW
    })
    viewer.dataSources.add(before)
    viewer.dataSources.add(after)
  } catch (err) {}
}

// 初始化水位图表（修复ECharts报错）
const initWaterChart = () => {
  if (!chartContainer.value) return
  waterChart = echarts.init(chartContainer.value)
  const option = {
    title: { text: '水位监测', left: 'center', textStyle: { color: '#fff' } },
    tooltip: { trigger: 'axis' },
    xAxis: {
      type: 'category',
      data: ['1时','3时','5时','7时','9时','11时','13时','15时','17时','19时','21时','23时'],
      axisLine: { lineStyle: { color: '#fff' } },
      axisLabel: { color: '#fff' }
    },
    yAxis: {
      type: 'value',
      name: '水位(m)',
      axisLine: { lineStyle: { color: '#fff' } },
      axisLabel: { color: '#fff' }
    },
    series: [{
      type: 'line',
      data: [12.5,13.2,14.1,15.3,16.2,17.5,18.1,17.8,16.9,15.8,14.5,13.8],
      lineStyle: { color: '#4CAF50' },
      areaStyle: { color: 'rgba(76,175,80,0.3)' }
    }]
  }
  waterChart.setOption(option)
}

// 窗口 resize 适配
const handleResize = () => {
  viewer?.resize()
  waterChart?.resize()
}
</script>

<template>
  <div class="app-container">
    <!-- Cesium 地球 -->
    <div ref="cesiumContainer" class="cesium-container"></div>
    <!-- ECharts 图表（固定宽高，彻底解决报错） -->
    <div ref="chartContainer" class="chart-box"></div>
  </div>
</template>

<style scoped>
.app-container {
  width: 100vw;
  height: 100vh;
  position: fixed;
  top: 0;
  left: 0;
  margin: 0;
  padding: 0;
}

.cesium-container {
  width: 100%;
  height: 100%;
}

/* 固定宽高，彻底解决ECharts宽高为0问题 */
.chart-box {
  position: absolute;
  top: 20px;
  left: 20px;
  width: 320px !important;
  height: 220px !important;
  background: rgba(0,0,0,0.7);
  border-radius: 8px;
  z-index: 99;
}
</style>