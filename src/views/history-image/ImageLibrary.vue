<template>
  <div class="history-image-page">
    <div class="page-title">历史影像库</div>

    <!-- 上传区域 -->
    <div class="upload-section">
      <el-upload
        drag
        :action="uploadUrl"
        accept=".tif,.tiff"
        :file-list="fileList"
        :on-success="handleSuccess"
        :before-upload="beforeUpload"
      >
        <i class="el-icon-upload"></i>
        <div class="el-upload__text">将遥感影像拖到此处，或<em>点击上传</em></div>
        <div class="el-upload__tip">仅支持 .tif / .tiff 格式影像文件</div>
      </el-upload>
    </div>

    <!-- 影像列表 -->
    <div class="image-list">
      <el-card v-for="item in imageList" :key="item.id" shadow="hover">
        <div class="item-body">
          <div class="filename">{{ item.name }}</div>
          <div class="info">上传时间：{{ item.time }}</div>
          <div class="info">状态：{{ item.status }}</div>
          <div class="btns">
            <el-button type="primary" size="small">预览</el-button>
            <el-button type="success" size="small">分析</el-button>
          </div>
        </div>
      </el-card>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { ElUpload, ElCard, ElButton, ElMessage } from 'element-plus'

// 上传地址（后端后续配置，不影响页面显示）
const uploadUrl = '/api/upload/image'

// 文件列表
const fileList = ref([])

// 模拟影像列表数据
const imageList = ref([
  { id: 1, name: '20260408_洪水区.tif', time: '2026-04-08 10:23', status: '已完成' },
  { id: 2, name: '20260409_监测区.tif', time: '2026-04-09 15:10', status: '已完成' },
])

// 上传前校验
const beforeUpload = (file) => {
  const ext = file.name.split('.').pop().toLowerCase()
  if (ext !== 'tif' && ext !== 'tiff') {
    ElMessage.error('只能上传 TIF / TIFF 格式的影像文件')
    return false
  }
  return true
}

// 上传成功回调
const handleSuccess = () => {
  ElMessage.success('上传成功')
}
</script>

<style scoped>
.history-image-page {
  padding: 28px;
  background: #f5f5f5;
  min-height: 100vh;
}

.page-title {
  font-size: 22px;
  font-weight: bold;
  margin-bottom: 24px;
}

.upload-section {
  margin-bottom: 30px;
}

.image-list {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 20px;
}

.item-body {
  padding: 10px;
}

.filename {
  font-weight: bold;
  margin-bottom: 8px;
}

.info {
  font-size: 12px;
  color: #666;
  margin-bottom: 4px;
}

.btns {
  margin-top: 12px;
}
</style>