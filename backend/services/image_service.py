from osgeo import gdal
from osgeo.gdalconst import GA_ReadOnly
from PIL import Image
import numpy as np

def tif_to_png(tif_path, png_path, max_size=400):
    ds = gdal.Open(tif_path, GA_ReadOnly)
    if not ds:
        return False
    
    try:
        width = ds.RasterXSize
        height = ds.RasterYSize
        bands = ds.RasterCount
        
        scale = min(max_size / width, max_size / height, 1.0)
        new_width = int(width * scale)
        new_height = int(height * scale)
        
        if bands >= 3:
            r = ds.GetRasterBand(1).ReadAsArray()
            g = ds.GetRasterBand(2).ReadAsArray()
            b = ds.GetRasterBand(3).ReadAsArray()
            rgb = np.dstack((r, g, b))
        else:
            gray = ds.GetRasterBand(1).ReadAsArray()
            rgb = np.dstack((gray, gray, gray))
        
        rgb_min, rgb_max = rgb.min(), rgb.max()
        if rgb_max > rgb_min:
            rgb = ((rgb - rgb_min) / (rgb_max - rgb_min) * 255).astype(np.uint8)
        else:
            rgb = np.zeros_like(rgb, dtype=np.uint8)
        
        img = Image.fromarray(rgb)
        img = img.resize((new_width, new_height), Image.Resampling.LANCZOS)
        img.save(png_path, "PNG")
        
        ds = None
        return True
    except Exception as e:
        print(f"生成缩略图失败: {e}")
        ds = None
        return False