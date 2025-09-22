from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import asyncio
import json
import os
import logging
from datetime import datetime

# Try to import your main system with error handling
try:
    from main import AdvancedSolarPanelAISystem, setup_logging
    MAIN_SYSTEM_AVAILABLE = True
except ImportError as e:
    print(f"Warning: Could not import main system: {e}")
    MAIN_SYSTEM_AVAILABLE = False
    
    # Create a simple logging setup if main setup_logging fails
    def setup_logging(level="INFO"):
        logging.basicConfig(level=getattr(logging, level))

app = FastAPI(
    title="Solar Panel AI System",
    description="AI system for solar panel cleaning",
    version="3.0.0"
)

# Allow frontend to connect
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Global variable for the system
solar_system = None

@app.on_event("startup")
async def startup_event():
    global solar_system
    try:
        setup_logging("INFO")
        
        if MAIN_SYSTEM_AVAILABLE:
            config = {
                'latitude': float(os.getenv('SITE_LATITUDE', '28.6139')),
                'longitude': float(os.getenv('SITE_LONGITUDE', '77.2090')),
                'capacity_kwp': float(os.getenv('SITE_CAPACITY', '5.0')),
            }
            solar_system = AdvancedSolarPanelAISystem(config)
            print("✅ Solar Panel AI System started successfully")
        else:
            print("⚠️ Solar Panel AI System running in limited mode (missing dependencies)")
            
    except Exception as e:
        print(f"❌ Failed to start system: {e}")

@app.get("/")
async def home():
    return {
        "message": "Solar Panel AI System is running!",
        "status": "operational" if MAIN_SYSTEM_AVAILABLE else "limited",
        "version": "3.0.0",
        "python_version": f"{os.sys.version_info.major}.{os.sys.version_info.minor}.{os.sys.version_info.micro}",
        "main_system_available": MAIN_SYSTEM_AVAILABLE
    }

@app.get("/health")
async def health_check():
    return {
        "status": "healthy", 
        "timestamp": datetime.now().isoformat(),
        "system_ready": solar_system is not None or not MAIN_SYSTEM_AVAILABLE
    }

@app.get("/status")
async def get_status():
    if not MAIN_SYSTEM_AVAILABLE:
        return {
            "status": "limited_mode",
            "message": "Main system not available - check dependencies",
            "python_version": f"{os.sys.version_info.major}.{os.sys.version_info.minor}.{os.sys.version_info.micro}"
        }
    
    if solar_system is None:
        raise HTTPException(status_code=503, detail="System not ready")
    
    try:
        status = solar_system.get_system_status()
        return JSONResponse(content=status)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/analyze")
async def run_analysis():
    if not MAIN_SYSTEM_AVAILABLE:
        return {
            "success": False,
            "error": "Main system not available - install missing dependencies",
            "mode": "demo"
        }
    
    if solar_system is None:
        raise HTTPException(status_code=503, detail="System not ready")
    
    try:
        result = await solar_system.execute_complete_analysis_cycle()
        return JSONResponse(content=result)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/dependencies")
async def check_dependencies():
    """Check which dependencies are available"""
    dependencies = {}
    
    # Check core packages
    try:
        import fastapi
        dependencies["fastapi"] = "✅ Available"
    except ImportError:
        dependencies["fastapi"] = "❌ Missing"
    
    try:
        import numpy
        dependencies["numpy"] = "✅ Available"
    except ImportError:
        dependencies["numpy"] = "❌ Missing"
    
    try:
        import pandas
        dependencies["pandas"] = "✅ Available"
    except ImportError:
        dependencies["pandas"] = "❌ Missing"
    
    try:
        import cv2
        dependencies["opencv"] = "✅ Available"
    except ImportError:
        dependencies["opencv"] = "❌ Missing"
    
    try:
        import quartz_solar_forecast
        dependencies["quartz_solar_forecast"] = "✅ Available"
    except ImportError:
        dependencies["quartz_solar_forecast"] = "❌ Missing"
    
    try:
        from main import AdvancedSolarPanelAISystem
        dependencies["main_system"] = "✅ Available"
    except ImportError as e:
        dependencies["main_system"] = f"❌ Missing: {str(e)}"
    
    return {
        "python_version": f"{os.sys.version_info.major}.{os.sys.version_info.minor}.{os.sys.version_info.micro}",
        "dependencies": dependencies,
        "status": "ready" if all("✅" in status for status in dependencies.values()) else "partial"
    }

if __name__ == "__main__":
    import uvicorn
    port = int(os.getenv("PORT", 8000))
    print(f"🚀 Starting Solar Panel AI System on port {port}")
    print(f"🐍 Python version: {os.sys.version_info.major}.{os.sys.version_info.minor}.{os.sys.version_info.micro}")
    uvicorn.run(app, host="0.0.0.0", port=port)