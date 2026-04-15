<template>
  <div class="upload-card-page">
    <div class="page-title">历史影像库</div>

    <div class="search-box">
      <a-input
        placeholder="搜索文件名、拍摄时间、上传时间"
        v-model:value="searchKey"
        allow-clear
      >
        <template #prefix>
          <SearchOutlined />
        </template>
      </a-input>
    </div>

    <div class="upload-section">
      <a-card class="upload-card" :bordered="false">
        <div class="upload-btn-group">
          <a-upload
            action="/api/upload/image"
            accept=".tif,.tiff"
            :file-list="fileList"
            @success="handleSuccess"
            @error="handleError"
            :before-upload="beforeUpload"
            :show-upload-list="false"
          >
            <a-button type="primary" size="large">
              <upload-outlined />
              上传文件
            </a-button>
          </a-upload>
          
          <a-upload
            action="/api/upload/image"
            accept=".tif,.tiff"
            :multiple="true"
            :file-list="fileList"
            @error="handleError"
            :before-upload="beforeUpload"
            :show-upload-list="false"
          >
            <a-button size="large">
              <upload-outlined />
              批量上传
            </a-button>
          </a-upload>
        </div>

        <div class="drag-area">
          <a-upload
            class="drag-upload"
            action="/api/upload/image"
            accept=".tif,.tiff"
            :multiple="true"
            :file-list="fileList"
            @success="handleSuccess"
            @error="handleError"
            :before-upload="beforeUpload"
            drag
          >
            <div class="drag-content">
              <p class="ant-upload-drag-icon">
                <upload-outlined />
              </p>
              <p class="ant-upload-text">拖拽上传</p>
              <p class="ant-upload-hint">（支持.tif/.tiff格式）</p>
            </div>
          </a-upload>
        </div>

        <a-progress
          v-if="uploadPercent > 0"
          :percent="uploadPercent"
          status="active"
          style="margin-top: 16px"
        />
      </a-card>
    </div>

    <div class="image-list">
      <a-card v-for="item in showList" :key="item.object_name" hoverable class="image-card">
        <div class="card-body">
          <div class="filename" :title="item.name">{{ item.name }}</div>
          <div class="info-row">
            <span class="info-label">大小：</span>
            <span class="info-value">{{ item.size }}</span>
          </div>
          <div class="info-row">
            <span class="info-label">上传时间：</span>
            <span class="info-value">{{ item.upload_time }}</span>
          </div>
          <div class="info-row">
            <span class="info-label">分辨率：</span>
            <span class="info-value">{{ item.width }} × {{ item.height }} 像素</span>
          </div>
          <div class="info-row">
            <span class="info-label">拍摄时间：</span>
            <span class="info-value">{{ item.capture_time }}</span>
          </div>

          <!-- 新增：卫星源 + 坐标系 EPSG -->
          <div class="info-row">
            <span class="info-label">卫星源：</span>
            <span class="info-value">{{ item.satellite || '未知' }}</span>
          </div>
          <div class="info-row">
            <span class="info-label">坐标系：</span>
            <span class="info-value">EPSG:{{ item.epsg || 0 }}</span>
          </div>

          <div class="btns">
            <a-button size="small" type="primary" @click="preview(item)">预览</a-button>
            <a-button size="small" type="success" @click="goAnalyze(item)">去分析</a-button>
            <a-button size="small" danger @click="del(item)">删除</a-button>
          </div>
        </div>
      </a-card>
    </div>

    <a-modal
      v-model:open="previewModalVisible"
      :title="currentPreviewItem?.name"
      width="80%"
      :footer="null"
      centered
    >
      <div class="preview-image-box">
        <img :src="currentPreviewItem?.pngUrl" class="preview-image" alt="影像预览" />
      </div>
    </a-modal>
  </div>
</template>

<script setup>
import { ref, onMounted, computed } from 'vue'
import { message } from 'ant-design-vue'
import { UploadOutlined, SearchOutlined } from '@ant-design/icons-vue'
import axios from 'axios'
import { useRouter } from 'vue-router'

const router = useRouter()
const fileList = ref([])
const imageList = ref([])
const uploadPercent = ref(0)
const searchKey = ref('')
const previewModalVisible = ref(false)
const currentPreviewItem = ref(null)

const loadList = async () => {
  try {
    const res = await axios.get('/api/images/list')
    if (res.data.code === 200) {
      imageList.value = res.data.data
    }
  } catch (e) {
    message.warning('获取影像列表失败')
  }
}

const showList = computed(() => {
  if (!searchKey.value) return imageList.value
  const key = searchKey.value.toLowerCase()
  return imageList.value.filter(item => {
    return (
      item.name.toLowerCase().includes(key) ||
      item.upload_time.toLowerCase().includes(key) ||
      (item.capture_time || '').toLowerCase().includes(key)
    )
  })
})

const beforeUpload = (file) => {
  const ext = file.name.split('.').pop().toLowerCase()
  if (ext !== 'tif' && ext !== 'tiff') {
    message.error('仅支持 TIF / TIFF 格式')
    return false
  }
  return true
}

const handleSuccess = () => {
  message.success('上传成功')
  uploadPercent.value = 0
  loadList()
  fileList.value = []
}

const handleError = () => {
  message.error('上传失败')
  uploadPercent.value = 0
}

const del = async (item) => {
  try {
    await axios.delete(`/api/images/${item.object_name}`)
    message.success('删除成功')
    loadList()
  } catch (e) {
    message.error('删除失败')
  }
}

const preview = (item) => {
  currentPreviewItem.value = item
  previewModalVisible.value = true
}

const goAnalyze = (item) => {
  router.push({
    path: '/analyze',
    query: { filename: item.object_name }
  })
}

onMounted(() => loadList())
</script>

<style scoped>
.upload-card-page {
  padding: 28px;
  background: #f5f5f5;
  min-height: 100vh;
}
.page-title {
  font-size: 22px;
  font-weight: bold;
  margin-bottom: 20px;
  color: #333;
}
.search-box {
  margin-bottom: 20px;
  max-width: 500px;
}
.upload-section {
  margin-bottom: 30px;
}
.upload-card {
  padding: 24px;
  border-radius: 8px;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.08);
}
.upload-btn-group {
  display: flex;
  gap: 16px;
  margin-bottom: 20px;
  justify-content: center;
}
.drag-area {
  border: 2px dashed #d9d9d9;
  border-radius: 8px;
  background: #fafafa;
  transition: all 0.3s;
  display: flex;
  align-items: center;
  justify-content: center;
  min-height: 160px;
}
.drag-area:hover {
  border-color: #1890ff;
  background: #e6f7ff;
}
.drag-upload {
  width: 100%;
}
.drag-upload :deep(.ant-upload) {
  display: flex;
  justify-content: center;
  align-items: center;
}
.drag-upload :deep(.ant-upload-drag) {
  display: flex;
  justify-content: center;
  align-items: center;
  width: 100%;
}
.drag-content {
  text-align: center;
  padding: 24px 0;
}
.drag-content .ant-upload-drag-icon {
  font-size: 32px;
  color: #1890ff;
  margin-bottom: 8px;
}
.drag-content .ant-upload-text {
  font-size: 16px;
  color: #333;
  margin-bottom: 4px;
}
.drag-content .ant-upload-hint {
  font-size: 13px;
  color: #888;
}
.image-list {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(320px, 1fr));
  gap: 20px;
}
.image-card {
  border-radius: 8px;
  transition: transform 0.2s;
}
.image-card:hover {
  transform: translateY(-3px);
}
.card-body {
  padding: 16px;
}
.filename {
  font-weight: bold;
  margin-bottom: 12px;
  color: #222;
  word-break: break-all;
  font-size: 15px;
}
.info-row {
  display: flex;
  justify-content: space-between;
  font-size: 13px;
  color: #666;
  margin-bottom: 6px;
}
.info-label {
  color: #333;
  font-weight: 500;
}
.btns {
  margin-top: 16px;
  display: flex;
  gap: 10px;
}
.preview-image-box {
  width: 100%;
  display: flex;
  justify-content: center;
  background: #f5f5f5;
  border-radius: 6px;
  padding: 16px;
}
.preview-image {
  max-width: 100%;
  max-height: 70vh;
  object-fit: contain;
  border-radius: 4px;
}
</style>