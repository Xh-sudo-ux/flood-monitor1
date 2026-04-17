from sqlalchemy import Column, Integer, String, Float
from .database import Base

class ImageMetadata(Base):
    __tablename__ = "image_metadata"

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String)
    object_name = Column(String)
    width = Column(Integer)
    height = Column(Integer)
    bands = Column(Integer)
    size_mb = Column(Float)
    capture_time = Column(String)
    upload_time = Column(String)
    resolution = Column(Float)
    satellite = Column(String)
    epsg = Column(Integer)
    pngUrl = Column(String)