<template>
  <div class="map-page">
    <div id="cesiumContainer"></div>
    <div class="legend">
      <div class="legend-title">🌊 漓江水体变化（洪涝前后）</div>
      <div><span class="color-box before"></span> 洪涝前 (2024-05-27)</div>
      <div><span class="color-box after"></span> 洪涝后 (2024-06-20)</div>
    </div>
  </div>
</template>

<script setup>
import { onMounted } from 'vue'
import * as Cesium from 'cesium'
import 'cesium/Build/Cesium/Widgets/widgets.css'

onMounted(async () => {
  // 创建 Viewer
  const viewer = new Cesium.Viewer('cesiumContainer', {
    imageryProvider: new Cesium.ArcGisMapServerImageryProvider({
      url: 'https://services.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer'
    }),
    baseLayerPicker: false,
    timeline: false,
    animation: false,
    infoBox: false,
    selectionIndicator: false,
  })

  const beforeSource = await Cesium.GeoJsonDataSource.load('/masks/11mask_20240527.geojson', {
    fill: Cesium.Color.BLUE.withAlpha(0.5),
    stroke: Cesium.Color.WHITE,
    strokeWidth: 1
  })
  viewer.dataSources.add(beforeSource)

  const afterSource = await Cesium.GeoJsonDataSource.load('/masks/11mask_20240620.geojson', {
    fill: Cesium.Color.RED.withAlpha(0.5),
    stroke: Cesium.Color.YELLOW,
    strokeWidth: 1
  })
  viewer.dataSources.add(afterSource)

  viewer.camera.flyTo({
    destination: Cesium.Rectangle.fromDegrees(110.0, 24.5, 110.5, 25.0),
    orientation: {
      heading: Cesium.Math.toRadians(0),
      pitch: Cesium.Math.toRadians(-35),
      roll: 0
    },
    duration: 2
  })

  console.log('洪涝前后水体已加载完成')
})
</script>

<style scoped>
.map-page {
  width: 100%;
  height: 100%;
}
#cesiumContainer {
  width: 100vw;
  height: 100vh;
  margin: 0;
  padding: 0;
  overflow: hidden;
}
.legend {
  position: absolute;
  bottom: 20px;
  right: 20px;
  background: rgba(0, 0, 0, 0.7);
  color: white;
  padding: 12px 20px;
  border-radius: 8px;
  font-family: 'Microsoft YaHei', sans-serif;
  font-size: 14px;
  backdrop-filter: blur(5px);
  z-index: 100;
  border-left: 4px solid #00aaff;
  pointer-events: none;
}
.legend-title {
  font-weight: bold;
  margin-bottom: 8px;
  font-size: 16px;
}
.color-box {
  display: inline-block;
  width: 20px;
  height: 12px;
  border-radius: 2px;
  margin-right: 8px;
}
.color-box.before {
  background: rgba(0, 0, 255, 0.5);
}
.color-box.after {
  background: rgba(255, 0, 0, 0.5);
}
</style>
