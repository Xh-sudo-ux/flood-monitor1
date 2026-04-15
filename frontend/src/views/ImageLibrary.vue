<template>
  <div class="image-library-page">
    <!-- 使用 UploadCard 组件 -->
    <UploadCard 
      :upload-url="uploadUrl"
      @preview="handlePreview"
      @analyze="handleAnalyze"
      @delete="handleDelete"
    />
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { message } from 'ant-design-vue'
import UploadCard from '@/components/UploadCard.vue'

const uploadUrl = ref('/api/upload/image')

const handlePreview = (item) => {
  message.info(`预览影像: ${item.name}`)
}

const handleAnalyze = (item) => {
  message.info(`分析影像: ${item.name}`)
}

const handleDelete = (item) => {
  message.success(`已删除影像: ${item.name}`)
}
</script>

<style scoped>
.image-library-page {
  width: 100%;
  height: 100%;
}
</style>
