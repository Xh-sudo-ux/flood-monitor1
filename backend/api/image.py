from fastapi import APIRouter, UploadFile
from minio import Minio
import os
from fastapi.responses import StreamingResponse
from db.database import SessionLocal
from db.models import ImageMetadata
from utils.common import get_satellite, to_beijing_time, get_capture_time_from_filename, get_real_tiff_info
from services.image_service import tif_to_png

router = APIRouter()

minio_client = Minio(
    "localhost:9000",
    access_key="minioadmin",
    secret_key="minioadmin",
    secure=False
)

BUCKET = "flood-images"
if not minio_client.bucket_exists(BUCKET):
    minio_client.make_bucket(BUCKET)

os.makedirs("./temp", exist_ok=True)

@router.get("/api/preview/{filename}")
async def preview_image(filename: str):
    try:
        response = minio_client.get_object(BUCKET, filename)
        return StreamingResponse(response, media_type="image/png")
    except Exception:
        return {"code": 404, "msg": "图片不存在"}

@router.post("/api/upload/image")
async def upload_image(file: UploadFile):
    temp_path = None
    temp_png_path = None
    db = SessionLocal()
    try:
        ext = file.filename.split(".")[-1].lower()
        if ext not in ["tif", "tiff"]:
            return {"code": 400, "msg": "仅支持 TIF/TIFF"}

        original_filename = file.filename
        temp_path = f"./temp/{original_filename}"
        with open(temp_path, "wb") as f:
            f.write(await file.read())

        png_filename = original_filename + ".png"
        temp_png_path = f"./temp/{png_filename}"
        tif_to_png(temp_path, temp_png_path)

        tif_info = get_real_tiff_info(temp_path)
        if not tif_info:
            return {"code": 500, "msg": "无法解析TIFF"}

        capture_time = get_capture_time_from_filename(original_filename)
        size_mb = round(os.path.getsize(temp_path) / 1024 / 1024, 2)
        satellite = get_satellite(original_filename)

        minio_client.fput_object(BUCKET, original_filename, temp_path)
        minio_client.fput_object(BUCKET, png_filename, temp_png_path)

        os.remove(temp_path)
        os.remove(temp_png_path)

        obj = minio_client.stat_object(BUCKET, original_filename)
        upload_time = to_beijing_time(obj.last_modified)
        pngUrl = f"/api/preview/{png_filename}"

        db_data = ImageMetadata(
            name=original_filename,
            object_name=original_filename,
            width=tif_info["width"],
            height=tif_info["height"],
            bands=tif_info["bands"],
            size_mb=size_mb,
            capture_time=capture_time,
            upload_time=upload_time,
            resolution=tif_info["resolution"],
            satellite=satellite,
            epsg=tif_info["epsg"],
            pngUrl=pngUrl
        )
        db.add(db_data)
        db.commit()

        return {
            "code": 200,
            "object_name": original_filename,
            "name": original_filename,
            "width": tif_info["width"],
            "height": tif_info["height"],
            "bands": tif_info["bands"],
            "size_mb": size_mb,
            "capture_time": capture_time,
            "resolution": tif_info["resolution"],
            "upload_time": upload_time,
            "pngUrl": pngUrl,
            "satellite": satellite,
            "epsg": tif_info["epsg"]
        }

    except Exception as e:
        if temp_path and os.path.exists(temp_path):
            os.remove(temp_path)
        if temp_png_path and os.path.exists(temp_png_path):
            os.remove(temp_png_path)
        return {"code": 500, "msg": str(e)}
    finally:
        db.close()

@router.get("/api/images/list")
async def get_list():
    try:
        db = SessionLocal()
        records = db.query(ImageMetadata).all()
        data = []
        for r in records:
            data.append({
                "object_name": r.object_name,
                "name": r.name,
                "size": f"{r.size_mb} MB",
                "upload_time": r.upload_time,
                "capture_time": r.capture_time,
                "width": r.width,
                "height": r.height,
                "bands": r.bands,
                "resolution": r.resolution,
                "pngUrl": r.pngUrl,
                "satellite": r.satellite,
                "epsg": r.epsg
            })
        db.close()
        return {"code": 200, "data": data}
    except Exception as e:
        return {"code": 500, "msg": str(e)}

@router.delete("/api/images/{name}")
async def delete_img(name: str):
    try:
        minio_client.remove_object(BUCKET, name)
        png_name = name + ".png"
        minio_client.remove_object(BUCKET, png_name)

        db = SessionLocal()
        db.query(ImageMetadata).filter(ImageMetadata.name == name).delete()
        db.commit()
        db.close()

        return {"code": 200, "msg": "删除成功"}
    except Exception as e:
        return {"code": 500, "msg": str(e)}