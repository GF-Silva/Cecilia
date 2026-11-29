from typing import Annotated
from fastapi import Depends
from .file_metadata import FileMetadataExtractor

def get_file_metadata_extractor():
    return FileMetadataExtractor()

FileMetadataExtractorDep = Annotated[FileMetadataExtractor, Depends(get_file_metadata_extractor)]