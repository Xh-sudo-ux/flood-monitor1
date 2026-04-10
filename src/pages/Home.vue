<template>
  <div class="home-container">
    <h1>洪涝灾害监测系统</h1>
    <p>项目骨架搭建完成！🎉</p>
    
    <!-- 这里可以放入口按钮，比如跳转到地图页 -->
    <el-button type="primary" @click="goToMap">进入 Cesium 地图</el-button>
  </div>
</template>

<script setup>
// 导入你需要用到的库
import { ElMessage } from 'element-plus'
import { useRouter } from 'vue-router'

const router = useRouter()

// 测试按钮跳转逻辑（后续可以跳转到地图页面）
const goToMap = () => {
  ElMessage.success('正在跳转至地图页面...')
  // 记得创建 Map.vue 后才能跳转
  // router.push('/map') 
}
</script>

<style scoped>
.home-container {
  width: 100vw;
  height: 100vh;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  gap: 30px;
  color: #333;
}

h1 {
  font-size: 2.5rem;
  margin-bottom: 10px;
}

p {
  font-size: 1.2rem;
  color: #666;
}
</style>