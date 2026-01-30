# Data Analyst Webapp

A web-based data analysis and visualization platform built with FastAPI and React.

## Features

- File upload (CSV, Excel)
- Date format conversion
- Duplicate detection and removal
- Calculated columns with formulas
- Data filtering and sorting
- Statistical analysis
- Interactive visualizations (bar, line, pie, scatter charts)
- Data export (CSV, Excel, JSON)

## Tech Stack

### Backend
- FastAPI
- Pandas
- Plotly
- Python 3.12+

### Frontend
- React 19
- TypeScript
- Vite
- TanStack Query
- Tailwind CSS
- Plotly.js

## Getting Started

### Prerequisites
- Python 3.12+
- Node.js 20+
- Docker (optional)

### Development Setup

#### Backend
```bash
cd backend
pip install -e .
uvicorn main:app --reload
```

Visit http://localhost:8000/docs for API documentation

#### Frontend
```bash
cd frontend
npm install
npm run dev
```

Visit http://localhost:5173

### Docker Setup

```bash
docker-compose up
```

- Frontend: http://localhost:3000
- Backend: http://localhost:8000
- API Docs: http://localhost:8000/docs

## Project Structure

```
data-analyst-webapp/
├── backend/
│   ├── main.py                    # FastAPI entry point
│   ├── module/                    # Data analysis functions
│   ├── api/                       # API routers
│   ├── models/                    # Pydantic schemas
│   ├── storage/                   # Session management
│   └── utils/                     # Utilities
├── frontend/
│   └── src/
│       ├── pages/                 # Page components
│       ├── components/            # Reusable components
│       ├── lib/                   # API client
│       └── stores/                # State management
└── docker-compose.yml
```

## Usage

1. Upload a CSV or Excel file
2. Perform data transformations:
   - Change date formats
   - Find and remove duplicates
   - Add calculated columns
   - Filter and sort data
3. Analyze data:
   - View statistics
   - Generate charts
4. Export processed data

## License

MIT
