from fastapi import FastAPI, HTTPException, UploadFile, File
from fastapi.responses import JSONResponse
import logging
import base64
from io import BytesIO
from PIL import Image
import traceback

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(title="Leaf Disease Detection API", version="1.0.0")

@app.post('/disease-detection-file')
async def disease_detection_file(file: UploadFile = File(...)):
    """
    Endpoint to detect diseases in leaf images using direct image file upload.
    Accepts multipart/form-data with an image file.
    """
    try:
        logger.info("Received image file for disease detection")
        
        # Read uploaded file into memory
        contents = await file.read()
        
        # Validate that we have content
        if not contents:
            raise HTTPException(status_code=400, detail="No file content received")
        
        # Try to open the image to verify it's valid
        try:
            image = Image.open(BytesIO(contents))
            # No need to call verify() as we'll process the image directly
            logger.info(f"Image verified: {file.filename}")
        except Exception as e:
            logger.error(f"Invalid image file: {str(e)}")
            raise HTTPException(status_code=400, detail="Invalid image file")
        
        # Convert image to base64
        base64_string = base64.b64encode(contents).decode('utf-8')
        logger.info(f"Converted image to base64 ({len(base64_string)} characters)")
        
        # Process with the detector
        try:
            # Import here to avoid potential import issues
            from app.LeafDiseaseDetector import LeafDiseaseDetector
            detector = LeafDiseaseDetector()
            result = detector.analyze_leaf_image_base64(base64_string)
        except Exception as e:
            logger.error(f"Error in disease detection: {str(e)}")
            logger.error(traceback.format_exc())
            raise HTTPException(status_code=500, detail=f"Failed to process image: {str(e)}")
        
        if result is None:
            raise HTTPException(status_code=500, detail="Failed to process image file")
            
        logger.info("Disease detection from file completed successfully")
        return JSONResponse(content=result)
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error in disease detection (file): {str(e)}")
        logger.error(traceback.format_exc())
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")


@app.get("/")
async def root():
    """Root endpoint providing API information"""
    return {
        "message": "Leaf Disease Detection API",
        "version": "1.0.0",
        "endpoints": {
            "disease_detection_file": "/disease-detection-file (POST, file upload)"
        }
    }