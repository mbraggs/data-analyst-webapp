# Getting Started with Data Analyst Webapp

## What's Been Built

### Backend (FastAPI) - COMPLETE ✓
All 8 data analysis modules implemented:
1. **Upload File** - CSV/Excel file upload with schema detection
2. **Change Date Format** - Convert date columns between formats
3. **Find Duplicates** - Detect and remove duplicate rows
4. **Add Calculated Column** - Create new columns with formulas (e.g., `total = price * quantity`)
5. **Filter & Sort** - Filter rows by conditions and sort data
6. **Statistical Analysis** - Compute mean, median, std, correlations
7. **Data Visualization** - Generate interactive Plotly charts (bar, line, pie, scatter)
8. **Export Data** - Export to CSV, Excel, JSON

### Frontend (React + TypeScript) - CORE COMPLETE ✓
- File upload interface
- Data preview table
- Export functionality
- Session management

## Running the Application

### Option 1: Development Mode (Recommended)

#### Backend
```bash
cd backend

# Install dependencies (using pip or uv)
pip install -e .

# Start the server
uvicorn main:app --reload
```

Backend will be available at:
- API: http://localhost:8000
- Swagger Docs: http://localhost:8000/docs
- Health Check: http://localhost:8000/health

#### Frontend
```bash
cd frontend

# Install dependencies
npm install

# Start dev server
npm run dev
```

Frontend will be available at: http://localhost:5173

### Option 2: Docker (Production-like)

```bash
# From project root
docker-compose up

# Access the app
# Frontend: http://localhost:3000
# Backend API: http://localhost:8000
# API Docs: http://localhost:8000/docs
```

## Testing the Backend

### Using Swagger UI
1. Navigate to http://localhost:8000/docs
2. Try the upload endpoint:
   - Click on `POST /api/upload/file`
   - Click "Try it out"
   - Upload a CSV or Excel file
   - Execute
   - Copy the `session_id` from the response

3. Test other operations using the session_id:
   - Transform operations: `/api/transform/*`
   - Analysis operations: `/api/analyze/*`
   - Export operations: `/api/export/*`

### Using the Frontend
1. Navigate to http://localhost:5173
2. Upload a CSV or Excel file
3. View the data preview
4. Use export buttons to download processed data

## API Examples

### Upload a File
```bash
curl -X POST "http://localhost:8000/api/upload/file" \
  -H "Content-Type: multipart/form-data" \
  -F "file=@your_data.csv"
```

### Add a Calculated Column
```bash
curl -X POST "http://localhost:8000/api/transform/calculated-column" \
  -H "Content-Type: application/json" \
  -d '{
    "session_id": "your-session-id",
    "new_column_name": "total",
    "formula": "price * quantity",
    "formula_type": "simple"
  }'
```

### Get Statistics
```bash
curl -X POST "http://localhost:8000/api/analyze/statistics" \
  -H "Content-Type: application/json" \
  -d '{
    "session_id": "your-session-id"
  }'
```

### Generate a Chart
```bash
curl -X POST "http://localhost:8000/api/analyze/visualize" \
  -H "Content-Type: application/json" \
  -d '{
    "session_id": "your-session-id",
    "chart_type": "bar",
    "x_column": "product",
    "y_column": "sales"
  }'
```

### Export to Excel
```bash
curl "http://localhost:8000/api/export/excel/your-session-id" \
  --output data.xlsx
```

## Example Workflow

1. **Upload** a CSV file with columns: `date`, `product`, `quantity`, `price`

2. **Change date format** from MM/DD/YYYY to YYYY-MM-DD

3. **Add calculated column**: `total = quantity * price`

4. **Filter** rows where `quantity > 10`

5. **Sort** by `total` descending

6. **View statistics** for `quantity` and `total` columns

7. **Generate bar chart** with x=product, y=total

8. **Export** final data to Excel

## File Structure

```
data-analyst-webapp/
├── backend/
│   ├── main.py                    # FastAPI app entry
│   ├── module/                    # 8 data analysis functions
│   ├── api/                       # 4 API routers
│   ├── models/                    # Request/response schemas
│   ├── storage/                   # Session & file management
│   └── pyproject.toml
├── frontend/
│   ├── src/
│   │   ├── App.tsx                # Main component
│   │   ├── lib/api.ts             # API client
│   │   └── stores/sessionStore.ts # State management
│   └── package.json
└── docker-compose.yml
```

## Next Steps

The core functionality is complete! To enhance the frontend:

### Phase 9: Workspace UI (Optional)
- Add buttons for each transform operation
- Create dialogs for operation parameters
- Display operation history

### Phase 10: Visualization UI (Optional)
- Add chart builder interface
- Display Plotly charts inline
- Allow chart customization

### Phase 11: Polish (Optional)
- Add loading spinners
- Toast notifications for errors
- Better error messages
- Responsive design improvements

## Troubleshooting

### Backend won't start
- Make sure Python 3.12+ is installed
- Install dependencies: `pip install -e .`
- Check if port 8000 is available

### Frontend won't build
- Make sure Node.js 20+ is installed
- Delete `node_modules` and run `npm install` again
- Check `package.json` for dependency conflicts

### CORS errors
- Make sure backend is running on port 8000
- Frontend should proxy API calls via Vite config
- Check CORS settings in `backend/main.py`

## Support

- Backend API Docs: http://localhost:8000/docs
- Issues: Check the plan file for implementation details
- See README.md for more information
