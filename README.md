# Expert System Prediction for Healthcare 🏥

A comprehensive AI-powered healthcare prediction system that combines expert systems with deep learning models to predict diseases and provide clinical insights. Built with Django backend, React frontend, and advanced machine learning models.

## 🎯 Project Overview

This application leverages deep learning and expert system approaches to:
- Predict diseases based on patient symptoms and medical history
- Provide evidence-based clinical recommendations
- Support healthcare professionals with AI-powered insights
- Track and analyze patient health trends
- Generate explainable predictions using SHAP values

## 🏗️ Architecture

```
Expert System Prediction for Healthcare
├── backend/                    # Django REST API
│   ├── core/
│   ├── api/
│   ├── ml_integration/
│   ├── patients/
│   ├── predictions/
│   └── requirements.txt
├── frontend/                   # React + TypeScript
│   ├── src/
│   ├── public/
│   ├── package.json
│   └── tsconfig.json
├── ml_models/                  # Deep Learning Models
│   ├── models/
│   ├── training/
│   ├── preprocessing/
│   └── datasets/
├── docker-compose.yml
├── .env.example
└── README.md
```

## 🔧 Tech Stack

### Backend
- **Django 4.2+** - Web framework
- **Django REST Framework** - API development
- **TensorFlow/Keras** - Deep learning models
- **PostgreSQL** - Database
- **Celery** - Async task queue
- **Redis** - Caching & messaging

### Frontend
- **React 18+** - UI library
- **TypeScript** - Type safety
- **Tailwind CSS** - Styling
- **Axios** - HTTP client
- **Chart.js/React-Chartjs-2** - Data visualization
- **React Router** - Navigation

### ML/AI
- **TensorFlow 2.x** - Neural networks
- **Scikit-learn** - Data preprocessing & ML
- **Pandas** - Data manipulation
- **NumPy** - Numerical computing
- **SHAP** - Model explainability
- **Matplotlib** - Visualization

## 📋 Features

✨ **Multi-disease Prediction**
- Diabetes Type 2 prediction
- Heart disease risk assessment
- Cancer risk classification
- Stroke prediction
- Obesity classification
- Chronic kidney disease progression

🧠 **Expert System Logic**
- Rule-based decision support
- Clinical guideline integration
- Recommendation engine

🤖 **Deep Learning Models**
- CNN for medical image analysis
- LSTM for temporal health data
- MLP for disease classification
- Ensemble models for robust predictions

📊 **Explainability**
- SHAP value interpretations
- Feature importance analysis
- Model transparency

👥 **Patient Management**
- Complete patient record management
- Medical history tracking
- Chronological health records
- Appointment scheduling

🔐 **Security**
- JWT authentication
- Role-based access control (Doctor, Patient, Admin)
- HTTPS/SSL encryption
- Input validation
- SQL injection prevention

## 🚀 Quick Start

### Prerequisites
- Python 3.9+
- Node.js 16+
- PostgreSQL 12+
- Docker & Docker Compose (optional)

### Backend Setup

```bash
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

pip install -r requirements.txt
python manage.py migrate
python manage.py create_superuser
python manage.py runserver
```

**Backend runs at**: `http://localhost:8000`

### Frontend Setup

```bash
cd frontend
npm install
npm start
```

**Frontend runs at**: `http://localhost:3000`

### ML Models Setup

```bash
cd ml_models
pip install -r requirements.txt
python train_models.py
```

## 🐳 Docker Deployment

```bash
docker-compose up -d
```

Access:
- **API**: `http://localhost:8000`
- **Frontend**: `http://localhost:3000`
- **Admin Panel**: `http://localhost:8000/admin`

## 📊 Supported Diseases

1. **Diabetes Prediction** - Type 2 Diabetes risk assessment
2. **Heart Disease Prediction** - Cardiovascular disease risk (UCI Heart Disease Dataset)
3. **Cancer Risk Assessment** - Early cancer risk detection
4. **Stroke Prediction** - Cerebrovascular accident risk (Kaggle Stroke Dataset)
5. **Obesity Classification** - BMI-based health classification
6. **Chronic Kidney Disease** - CKD progression prediction (UCI CKD Dataset)

## 🤖 Deep Learning Models

### Model Architectures

**Disease Classifier** (MLP)
```
Input Layer → Dense(128, ReLU) → Dropout(0.3) → Dense(64, ReLU) → Dropout(0.2) → Output(Sigmoid)
```

**Risk Scorer** (LSTM)
```
Input → LSTM(64) → Dense(32, ReLU) → Output(Sigmoid)
```

**Medical Image Analyzer** (CNN)
```
Input → Conv2D → MaxPool → Conv2D → MaxPool → Flatten → Dense → Output
```

## 📈 API Endpoints

### Authentication
- `POST /api/auth/register/` - User registration
- `POST /api/auth/login/` - User login
- `POST /api/auth/logout/` - User logout
- `POST /api/auth/refresh/` - Refresh token

### Predictions
- `POST /api/predictions/` - Create new prediction
- `GET /api/predictions/` - List user predictions
- `GET /api/predictions/<id>/` - Get prediction details
- `POST /api/predictions/<id>/explain/` - Get SHAP explanation
- `DELETE /api/predictions/<id>/` - Delete prediction

### Patient Management
- `GET /api/patients/` - List patients
- `POST /api/patients/` - Create patient profile
- `GET /api/patients/<id>/` - Get patient details
- `PUT /api/patients/<id>/` - Update patient info
- `DELETE /api/patients/<id>/` - Delete patient

### Medical Records
- `GET /api/medical-records/` - List records
- `POST /api/medical-records/` - Create medical record
- `GET /api/medical-records/<id>/` - Get record details
- `PUT /api/medical-records/<id>/` - Update record

### Health Metrics
- `GET /api/health-metrics/` - Get patient metrics
- `POST /api/health-metrics/` - Log health metrics

## 🧪 Testing

```bash
# Backend tests
cd backend
python manage.py test

# Frontend tests
cd frontend
npm test

# ML models tests
cd ml_models
pytest tests/
```

## 📊 Dataset Sources

Models are trained on:
- **UCI Machine Learning Repository** - Diabetes, Heart Disease, CKD datasets
- **NHANES** - National Health and Nutrition Examination Survey
- **Kaggle** - Stroke prediction, health datasets
- **Medical Image Datasets** - Chest X-ray, medical imaging

## 📁 Project Structure Details

### Backend
```
backend/
├── manage.py
├── requirements.txt
├── .env.example
├── core/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
├── api/
│   ├── views.py
│   ├── serializers.py
│   ├── urls.py
│   ├── permissions.py
│   ├── authentication.py
│   └── paginations.py
├── ml_integration/
│   ├── predictor.py
│   ├── explainer.py
│   ├── model_loader.py
│   └── preprocessing.py
├── patients/
│   ├── models.py
│   ├── views.py
│   └── serializers.py
├── predictions/
│   ├── models.py
│   ├── views.py
│   └── serializers.py
└── records/
    ├── models.py
    ├── views.py
    └── serializers.py
```

### Frontend
```
frontend/
├── src/
│   ├── components/
│   │   ├── Dashboard/
│   │   ├── Prediction/
│   │   ├── PatientManagement/
│   │   ├── Auth/
│   │   ├── Layout/
│   │   └── Common/
│   ├── pages/
│   │   ├── Home.tsx
│   │   ├── Login.tsx
│   │   ├── Dashboard.tsx
│   │   └── NotFound.tsx
│   ├── services/
│   │   ├── api.ts
│   │   ├── auth.ts
│   │   └── predictions.ts
│   ├── types/
│   │   └── index.ts
│   ├── App.tsx
│   └── index.tsx
├── public/
├── package.json
└── tsconfig.json
```

### ML Models
```
ml_models/
├── train_models.py
├── requirements.txt
├── models/
│   ├── disease_classifier.h5
│   ├── risk_scorer.h5
│   └── ensemble_model.pkl
├── training/
│   ├── train_diabetes.py
│   ├── train_heart.py
│   ├── train_cancer.py
│   ├── train_stroke.py
│   └── train_ensemble.py
├── preprocessing/
│   ├── scaler.pkl
│   ├── encoder.pkl
│   └── feature_selector.pkl
├── datasets/
│   └── download_datasets.py
└── tests/
    └── test_models.py
```

## 🔐 Environment Variables

Create `.env` file in root directory:

```env
# Django
DEBUG=False
SECRET_KEY=your-secret-key-here
ALLOWED_HOSTS=localhost,127.0.0.1

# Database
DB_ENGINE=django.db.backends.postgresql
DB_NAME=health_prediction_db
DB_USER=postgres
DB_PASSWORD=your-password
DB_HOST=localhost
DB_PORT=5432

# JWT
JWT_SECRET=your-jwt-secret
JWT_EXPIRY=3600

# ML Models
MODEL_PATH=./ml_models/models/
USE_GPU=False

# Redis
REDIS_URL=redis://localhost:6379/0

# Email (Optional)
EMAIL_BACKEND=django.core.mail.backends.smtp.EmailBackend
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_USE_TLS=True
EMAIL_HOST_USER=your-email@gmail.com
EMAIL_HOST_PASSWORD=your-app-password
```

## 📚 Documentation

- [Backend Setup Guide](./backend/README.md)
- [Frontend Setup Guide](./frontend/README.md)
- [ML Models Guide](./ml_models/README.md)
- [API Documentation](./API_DOCS.md)
- [Deployment Guide](./DEPLOYMENT.md)

## 🎓 Educational Value

This project demonstrates:
- ✅ Full-stack web development
- ✅ REST API design and development
- ✅ Deep learning model development
- ✅ Model deployment and integration
- ✅ React frontend development with TypeScript
- ✅ Medical domain knowledge
- ✅ DevOps and containerization
- ✅ Authentication and security
- ✅ Database design and optimization
- ✅ Testing and CI/CD practices

## 🗓️ Development Timeline

- **Phase 1** (Week 1-2): Backend API setup, authentication, user management
- **Phase 2** (Week 3-4): Frontend UI development, routing, components
- **Phase 3** (Week 5-6): Deep learning model training and validation
- **Phase 4** (Week 7-8): ML integration with backend, predictions API
- **Phase 5** (Week 9-10): Testing, optimization, bug fixes
- **Phase 6** (Week 11-12): Deployment, documentation, project finalization

## 🤝 Contributing

Contributions are welcome! Please:
1. Create a feature branch
2. Follow PEP 8 (Python) and ESLint (JavaScript)
3. Write tests for new features
4. Submit a pull request

## 📄 License

MIT License - see [LICENSE](./LICENSE) file for details

## 👨‍💻 Author

**Akshat986**
- GitHub: [@akshat986](https://github.com/akshat986)
- Project: Expert System Prediction for Healthcare

## 📞 Support & Contact

For issues, questions, or suggestions:
- Create an issue on GitHub
- Check existing documentation
- Review API docs

## 🙏 Acknowledgments

- UCI Machine Learning Repository for datasets
- Kaggle community for health datasets
- TensorFlow and scikit-learn communities
- Django and React communities

---

**Last Updated**: 2026-04-24

**Status**: 🚀 Ready for Development

**Happy Coding!** 💻🏥🤖
