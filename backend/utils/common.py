import re
from datetime import datetime, timezone, timedelta
from osgeo import gdal, osr
from osgeo.gdalconst import GA_ReadOnly

BEIJING_TZ = timezone(timedelta(hours=8))

def get_epsg(ds):
    try:
        proj = ds.GetProjection()
        srs = osr.SpatialReference(wkt=proj)
        epsg = srs.GetAttrValue("AUTHORITY", 1)
        return int(epsg) if epsg else 0
    except:
        return 0

def get_satellite(filename):
    fname = filename.lower()
    if "sentinel" in fname or re.search(r's\d[a-z]', fname):
        if "s1" in fname or "iw_grdh" in fname:
            return "Sentinel-1"
        elif "s2" in fname:
            return "Sentinel-2"
        else:
            return "Sentinel"
    elif "landsat" in fname:
        return "Landsat"
    elif "gf" in fname or "gaofen" in fname:
        return "高分卫星"
    elif "uav" in fname or "drone" in fname:
        return "无人机"
    else:
        return "未知"


def to_beijing_time(dt):
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=timezone.utc)  # 这里加了 dt.
    return dt.astimezone(BEIJING_TZ).strftime("%Y-%m-%d %H:%M:%S")

def get_capture_time_from_filename(filename):
    match = re.search(r'(\d{8})', filename)
    if match:
        date_str = match.group(1)
        try:
            return datetime.strptime(date_str, "%Y%m%d").strftime("%Y-%m-%d")
        except:
            return "未知"
    return "未知"

def get_real_tiff_info(tif_path):
    ds = gdal.Open(tif_path, GA_ReadOnly)
    if not ds:
        return None

    width = ds.RasterXSize
    height = ds.RasterYSize
    bands = ds.RasterCount

    transform = ds.GetGeoTransform()
    pix_w = transform[1]
    resolution = round(abs(pix_w), 4)
    epsg = get_epsg(ds)
    ds = None
    return {
        "width": width,
        "height": height,
        "bands": bands,
        "resolution": resolution,
        "epsg": epsg
    }