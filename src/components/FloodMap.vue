<template>
  <div ref="mapContainer" class="map-container"></div>
</template>

<script setup>
import { ref, onMounted, onUnmounted } from 'vue'
import * as Cesium from 'cesium'
import 'cesium/Build/Cesium/Widgets/widgets.css'

const mapContainer = ref(null)
let viewer = null

onMounted(() => {
  if (!mapContainer.value) return

  Cesium.Ion.defaultAccessToken = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJqdGkiOiJmMjVhNzAyMC01ODJhLTQ4ZGItODcwYi1jMzQxZjg4MDBlYmMiLCJpZCI6NDA5MzEwLCJpYXQiOjE3NzQ1MDQzOTl9.SmcOI55NR317yRaISp1g1MAKIsAcs66EH3ZpoMEE6S4"

  viewer = new Cesium.Viewer(mapContainer.value, {
    geocoder: false,
    homeButton: false,
    fullscreenButton: false,
    animation: false,
    sceneModePicker: false,
    timeline: false,
    navigationHelpButton: false,
    baseLayerPicker: false
  })

  viewer.camera.flyTo({
    destination: Cesium.Cartesian3.fromDegrees(110.35, 25.27, 10000),
    duration: 2
  })
})

onUnmounted(() => {
  if (viewer && !viewer.isDestroyed()) {
    viewer.destroy()
    viewer = null
  }
})
</script>

<style scoped>
.map-container {
  width: 100vw;
  height: 100vh;
  margin: 0;
  padding: 0;
  overflow: hidden;
}

:deep(.cesium-widget-credits) {
  display: none !important;
}
</style>