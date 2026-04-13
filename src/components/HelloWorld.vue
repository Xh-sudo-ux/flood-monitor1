<script setup>
import { onMounted, ref } from 'vue'
import * as Cesium from 'cesium'
import 'cesium/Build/Cesium/Widgets/widgets.css'

// ==================== 配置项 ====================
// 1. Cesium Ion Token（你自己的）
Cesium.Ion.defaultAccessToken = 'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJqdGkiOiI2MjEzNDIzMi1jNGE0LTQyZDEtOTg3Yy1iMmMxNTIyMjZiOGUiLCJpZCI6NDE2MjA3LCJpYXQiOjE3NzU3ODk1OTF9.oSf6-NlH0uIjRVb69AgYlXnmgz8c6lSMzLBOFbuORy0'
// 2. 天地图Token（刚申请的，粘贴在这里）
const TIANDITU_TOKEN = '14820b29380d0984b5148f43dec5ce65'

const cesiumContainer = ref(null)
let viewer = null

onMounted(async () => {
  viewer = new Cesium.Viewer(cesiumContainer.value, {
    // ==================== 天地图高清卫星底图 ====================
    imageryProvider: new Cesium.UrlTemplateImageryProvider({
      url: `https://t0.tianditu.gov.cn/img_w/wmts?SERVICE=WMTS&REQUEST=GetTile&VERSION=1.0.0&LAYER=img&STYLE=default&TILEMATRIXSET=w&FORMAT=tiles&TILEMATRIX={z}&TILEROW={y}&TILECOL={x}&tk=${TIANDITU_TOKEN}`,
      subdomains: ['t0', 't1', 't2', 't3'], // 多服务器轮询，加载更快更稳
      maximumLevel: 18,
      minimumLevel: 1,
    }),

    // ==================== Cesium 自带DEM高程3D地形 ====================
    terrain: Cesium.Terrain.fromWorldTerrain({
      requestVertexNormals: true,  // 开启光照，地形更立体
      requestWaterMask: false,
    }),

    // 关闭多余控件，纯大屏展示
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

  // 隐藏Cesium默认LOGO
  viewer.cesiumWidget.creditContainer.style.display = 'none'

  // 地形优化：桂林山体更立体（1.5倍夸张，可调整）
  viewer.scene.globe.enableLighting = true
  viewer.scene.globe.terrainExaggeration = 1.5

  // ==================== 加载洪水图层 ====================
  try {
    // 洪水前（蓝色）
    const beforeFlood = await Cesium.GeoJsonDataSource.load('/masks/11mask_20240527_exact.geojson', {
      fill: Cesium.Color.BLUE.withAlpha(0.5),
      stroke: Cesium.Color.WHITE,
      strokeWidth: 2
    })
    viewer.dataSources.add(beforeFlood)

    // 洪水后（红色）
    const afterFlood = await Cesium.GeoJsonDataSource.load('/masks/11mask_20240620_exact.geojson', {
      fill: Cesium.Color.RED.withAlpha(0.5),
      stroke: Cesium.Color.YELLOW,
      strokeWidth: 2
    })
    viewer.dataSources.add(afterFlood)

    // ==================== 自动飞到桂林漓江 ====================
    viewer.camera.flyTo({
      destination: Cesium.Cartesian3.fromDegrees(110.30, 25.27, 3000),
      duration: 2
    })

    console.log('✅ 加载成功：天地图卫星图 + Cesium DEM地形 + 洪水图层')
  } catch (err) {
    console.error('加载失败：', err)
  }
})
</script>

<template>
  <div ref="cesiumContainer" id="cesiumContainer"></div>
</template>

<style scoped>
#cesiumContainer {
  width: 100vw;
  height: 100vh;
  margin: 0;
  padding: 0;
  position: fixed;
  top: 0;
  left: 0;
  overflow: hidden;
}
</style>