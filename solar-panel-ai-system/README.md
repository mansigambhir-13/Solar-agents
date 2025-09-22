# 🌞 Advanced Solar Panel AI Cleaning System

An intelligent multi-agent system for optimizing solar panel cleaning using AI, machine learning forecasting, and economic analysis.

## 🚀 Features

- **Multi-Agent Architecture**: Dust detection, forecasting, image analysis, and decision orchestration
- **Quartz Solar Forecast Integration**: Real-time ML-powered solar predictions
- **Economic Optimization**: Cost-benefit analysis for cleaning decisions
- **Web Interface**: React frontend with FastAPI backend
- **Railway Deployment**: Cloud-ready with automatic deployments

## 📁 Project Structure

`
solar-panel-ai-system/
├── agents/                          # AI Agents
│   ├── dust_detection_agent.py     # Environmental dust analysis
│   ├── quartz_forecast_agent.py    # Solar forecasting with ML
│   ├── image_analysis_agent.py     # Computer vision analysis
│   └── decision_orchestration_agent.py # Decision making
├── frontend/                        # React Web Interface
│   ├── src/
│   ├── public/
│   └── package.json
├── config/                          # Configuration files
├── data/                           # Data storage
├── logs/                           # System logs
├── results/                        # Analysis results
├── main.py                         # Main system orchestrator
├── app.py                          # FastAPI web server
├── requirements.txt                # Python dependencies
└── railway.json                    # Railway deployment config
`

## 🛠️ Quick Start

### Local Development

1. **Install Dependencies**:
   `ash
   pip install -r requirements.txt
   `

2. **Run Backend**:
   `ash
   python app.py
   `

3. **Run Frontend**:
   `ash
   cd frontend
   npm install
   npm start
   `

### Railway Deployment

1. **Push to GitHub**:
   `ash
   git init
   git add .
   git commit -m "Initial commit"
   git push origin main
   `

2. **Deploy on Railway**:
   - Connect GitHub repository
   - Deploy backend service
   - Deploy frontend service
   - Configure environment variables

## 🔧 Configuration

Set these environment variables:

`ash
SITE_LATITUDE=28.6139          # Installation latitude
SITE_LONGITUDE=77.2090         # Installation longitude  
SITE_CAPACITY=5.0              # System capacity (kWp)
ENABLE_GPIO=false              # Hardware GPIO control
QUALCOMM_NPU_AVAILABLE=false   # NPU acceleration
`

## 📊 API Endpoints

- GET / - System information
- GET /health - Health check
- GET /status - System status
- POST /analyze - Run analysis cycle

## 🔬 System Capabilities

- ✅ Environmental dust detection and risk assessment
- ✅ ML-powered solar generation forecasting
- ✅ Computer vision panel analysis
- ✅ Economic optimization algorithms
- ✅ Automated cleaning decision making
- ✅ Real-time monitoring and logging
- ✅ Web-based dashboard interface

## 📈 Performance

- Multi-phase analysis pipeline
- JSON data communication between agents
- Comprehensive performance metrics
- Quality assurance validation
- Economic impact tracking

## 🚀 Deployment Status

Ready for production deployment on Railway with:
- Automatic builds and deployments
- Environment variable management
- Health monitoring
- Scalable architecture

---

**Created**: 2025-06-24
**Version**: 3.0.0
**Status**: Ready for Deployment
