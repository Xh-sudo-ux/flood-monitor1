<template>
  <div class="app">
    <!-- 顶部导航栏 -->
    <nav class="nav-bar">
      <div class="nav-brand">🌊 桂林洪涝监测系统</div>
      <div class="nav-links">
        <router-link to="/map" class="nav-link" active-class="active">洪涝监测地图</router-link>
        <router-link to="/risk" class="nav-link" active-class="active">风险评估</router-link>
        <router-link to="/history-image" class="nav-link" active-class="active">历史影像</router-link>
      </div>
    </nav>
    
    <!-- 路由页面 -->
    <div class="page-content">
      <router-view></router-view>
    </div>
  </div>
</template>

<script setup>
// 导航栏组件，无需额外逻辑
</script>

<style scoped>
.app {
  width: 100%;
  height: 100vh;
  display: flex;
  flex-direction: column;
}

.nav-bar {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 0 24px;
  height: 56px;
  background: linear-gradient(135deg, #1e3c72 0%, #2a5298 100%);
  color: white;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.15);
}

.nav-brand {
  font-size: 18px;
  font-weight: bold;
  font-family: 'Microsoft YaHei', sans-serif;
}

.nav-links {
  display: flex;
  gap: 8px;
}

.nav-link {
  padding: 8px 16px;
  color: rgba(255, 255, 255, 0.85);
  text-decoration: none;
  border-radius: 4px;
  transition: all 0.3s;
  font-size: 14px;
}

.nav-link:hover {
  color: white;
  background: rgba(255, 255, 255, 0.1);
}

.nav-link.active {
  color: white;
  background: rgba(255, 255, 255, 0.2);
  font-weight: 500;
}

.page-content {
  flex: 1;
  overflow: hidden;
}
</style>
