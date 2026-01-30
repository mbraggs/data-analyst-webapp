import { useState } from 'react';
import { api } from './lib/api';
import { useSessionStore } from './stores/sessionStore';

function App() {
  const [file, setFile] = useState<File | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [preview, setPreview] = useState<any[]>([]);

  const { sessionId, fileName, rowCount, columnCount, columns, setSession } = useSessionStore();

  const handleFileChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    if (e.target.files && e.target.files[0]) {
      setFile(e.target.files[0]);
      setError(null);
    }
  };

  const handleUpload = async () => {
    if (!file) return;

    setLoading(true);
    setError(null);

    try {
      const response = await api.uploadFile(file);

      setSession({
        sessionId: response.session_id,
        fileName: file.name,
        rowCount: response.file_info.row_count,
        columnCount: response.file_info.column_count,
        columns: response.file_info.columns,
      });

      setPreview(response.file_info.preview);
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Upload failed');
    } finally {
      setLoading(false);
    }
  };

  const handleExportCSV = () => {
    if (sessionId) {
      api.exportCSV(sessionId);
    }
  };

  const handleExportExcel = () => {
    if (sessionId) {
      api.exportExcel(sessionId);
    }
  };

  return (
    <div className="min-h-screen bg-gray-100 p-8">
      <div className="max-w-7xl mx-auto">
        <h1 className="text-4xl font-bold text-gray-900 mb-8">
          Data Analyst Webapp
        </h1>

        {!sessionId ? (
          <div className="bg-white rounded-lg shadow p-6">
            <h2 className="text-2xl font-semibold mb-4">Upload File</h2>

            <div className="space-y-4">
              <div>
                <input
                  type="file"
                  accept=".csv,.xlsx,.xls"
                  onChange={handleFileChange}
                  className="block w-full text-sm text-gray-500
                    file:mr-4 file:py-2 file:px-4
                    file:rounded file:border-0
                    file:text-sm file:font-semibold
                    file:bg-blue-50 file:text-blue-700
                    hover:file:bg-blue-100"
                />
              </div>

              {file && (
                <div className="text-sm text-gray-600">
                  Selected: {file.name} ({(file.size / 1024 / 1024).toFixed(2)} MB)
                </div>
              )}

              <button
                onClick={handleUpload}
                disabled={!file || loading}
                className="px-4 py-2 bg-blue-600 text-white rounded hover:bg-blue-700 disabled:bg-gray-400"
              >
                {loading ? 'Uploading...' : 'Upload'}
              </button>

              {error && (
                <div className="text-red-600 text-sm">{error}</div>
              )}
            </div>
          </div>
        ) : (
          <div className="space-y-6">
            <div className="bg-white rounded-lg shadow p-6">
              <h2 className="text-2xl font-semibold mb-4">File Information</h2>

              <div className="grid grid-cols-2 gap-4 text-sm">
                <div>
                  <span className="font-medium">File:</span> {fileName}
                </div>
                <div>
                  <span className="font-medium">Session ID:</span> {sessionId}
                </div>
                <div>
                  <span className="font-medium">Rows:</span> {rowCount}
                </div>
                <div>
                  <span className="font-medium">Columns:</span> {columnCount}
                </div>
              </div>

              <div className="mt-4">
                <span className="font-medium">Columns:</span>
                <div className="flex flex-wrap gap-2 mt-2">
                  {columns.map((col) => (
                    <span key={col} className="px-2 py-1 bg-gray-200 rounded text-sm">
                      {col}
                    </span>
                  ))}
                </div>
              </div>
            </div>

            <div className="bg-white rounded-lg shadow p-6">
              <h2 className="text-2xl font-semibold mb-4">Data Preview</h2>

              {preview.length > 0 && (
                <div className="overflow-x-auto">
                  <table className="min-w-full divide-y divide-gray-200">
                    <thead className="bg-gray-50">
                      <tr>
                        {columns.map((col) => (
                          <th
                            key={col}
                            className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider"
                          >
                            {col}
                          </th>
                        ))}
                      </tr>
                    </thead>
                    <tbody className="bg-white divide-y divide-gray-200">
                      {preview.map((row, idx) => (
                        <tr key={idx}>
                          {columns.map((col) => (
                            <td key={col} className="px-6 py-4 whitespace-nowrap text-sm text-gray-900">
                              {String(row[col] ?? '')}
                            </td>
                          ))}
                        </tr>
                      ))}
                    </tbody>
                  </table>
                </div>
              )}
            </div>

            <div className="bg-white rounded-lg shadow p-6">
              <h2 className="text-2xl font-semibold mb-4">Export Data</h2>

              <div className="flex gap-4">
                <button
                  onClick={handleExportCSV}
                  className="px-4 py-2 bg-green-600 text-white rounded hover:bg-green-700"
                >
                  Export CSV
                </button>

                <button
                  onClick={handleExportExcel}
                  className="px-4 py-2 bg-green-600 text-white rounded hover:bg-green-700"
                >
                  Export Excel
                </button>
              </div>
            </div>

            <div className="text-center">
              <button
                onClick={() => {
                  setSession({
                    sessionId: '',
                    fileName: '',
                    rowCount: 0,
                    columnCount: 0,
                    columns: [],
                  });
                  setPreview([]);
                  setFile(null);
                }}
                className="text-blue-600 hover:underline"
              >
                Upload New File
              </button>
            </div>
          </div>
        )}
      </div>
    </div>
  );
}

export default App;
