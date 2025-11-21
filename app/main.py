from fastapi import FastAPI, HTTPException, UploadFile, File
from fastapi.responses import JSONResponse
import logging
import base64
from io import BytesIO
from PIL import Image
import traceback
from datetime import datetime

# Import the LeafDiseaseDetector from the app package
from app.LeafDiseaseDetector import LeafDiseaseDetector

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Create FastAPI app
app = FastAPI(
    title="Leaf Disease Detection API",
    version="1.0.0",
    description="API for detecting diseases in plant leaves"
)

@app.post('/disease-detection-file', response_class=JSONResponse)
async def disease_detection_file(file: UploadFile = File(...)):
    """
    Endpoint to detect diseases in leaf images using direct image file upload.
    Accepts multipart/form-data with an image file.
    
    Args:
        file (UploadFile): The image file to analyze
        
    Returns:
        JSONResponse: Disease detection results
    """
    try:
        logger.info(f"Received image file for disease detection: {file.filename}")
        
        # Read uploaded file into memory
        contents = await file.read()
        logger.info(f"File size: {len(contents)} bytes")
        
        # Validate that we have content
        if not contents:
            logger.warning("No file content received")
            raise HTTPException(status_code=400, detail="No file content received")
        
        # Try to open the image to verify it's valid
        try:
            image = Image.open(BytesIO(contents))
            logger.info(f"Image verified successfully: {file.filename} - Format: {image.format}, Size: {image.size}")
        except Exception as e:
            logger.error(f"Invalid image file: {str(e)}")
            raise HTTPException(status_code=400, detail="Invalid image file format")
        
        # Process with the detector
        try:
            detector = LeafDiseaseDetector()
            result = detector.predict(image)
            logger.info(f"Disease detection completed: {result}")
        except Exception as e:
            logger.error(f"Error in disease detection: {str(e)}")
            logger.error(traceback.format_exc())
            raise HTTPException(status_code=500, detail=f"Failed to process image: {str(e)}")
        
        if result is None:
            logger.error("Detector returned None result")
            raise HTTPException(status_code=500, detail="Failed to process image file")
            
        logger.info("Disease detection from file completed successfully")
        return JSONResponse(content=result)
        
    except HTTPException:
        # Re-raise HTTP exceptions
        raise
    except Exception as e:
        logger.error(f"Unexpected error in disease detection: {str(e)}")
        logger.error(traceback.format_exc())
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")


@app.get("/")
async def root():
    """
    Root endpoint providing API information.
    
    Returns:
        dict: API information
    """
    logger.info("Root endpoint accessed")
    return {
        "message": "Leaf Disease Detection API",
        "version": "1.0.0",
        "endpoints": {
            "disease_detection_file": "/disease-detection-file (POST, file upload)"
        }
    }


@app.get("/health")
async def health_check():
    """
    Health check endpoint.
    
    Returns:
        dict: Health status
    """
    logger.info("Health check endpoint accessed")
    return {
        "status": "healthy",
        "timestamp": datetime.now().isoformat()
    }