from fastapi import APIRouter, UploadFile, File
from controllers import DataController

data_router = APIRouter(
    prefix="/api/v1/data",
    tags=["api_v1_data"],
)


@data_router.post("/upload/{project_id}")
async def upload_file(
    project_id: str,
    file: UploadFile = File(...)
):
    data_controller = DataController()

    is_valid, response_signal = data_controller.validate_uploaded_file(file)

    if not is_valid:
        return {
            "signal": response_signal
        }

    file_path, saved_file_name = data_controller.generate_unique_filepath(
        orig_file_name=file.filename,
        project_id=project_id
    )

    return {
        "signal": "file_upload_success",
        "file_name": saved_file_name,
        "file_path": file_path
    }