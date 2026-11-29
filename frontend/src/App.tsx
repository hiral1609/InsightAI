import React from "react";
import { BrowserRouter, Navigate, Route, Routes } from "react-router-dom";
import { AuthProvider, useAuth } from "./context/AuthContext";
import { ThemeProvider } from "./context/ThemeContext";
import { ToastProvider } from "./context/ToastContext";
import { DatasetProvider } from "./hooks/useDataset";
import DashboardLayout from "./layouts/DashboardLayout";
import LandingPage from "./pages/LandingPage";
import AuthPage from "./pages/AuthPage";
import DashboardPage from "./pages/DashboardPage";
import UploadPage from "./pages/UploadPage";
import ForecastingPage from "./pages/ForecastingPage";
import SegmentationPage from "./pages/SegmentationPage";
import AnomaliesPage from "./pages/AnomaliesPage";
import InsightsChatPage from "./pages/InsightsChatPage";
import ReportsPage from "./pages/ReportsPage";
import DatasetsPage from "./pages/DatasetsPage";
import ProfilePage from "./pages/ProfilePage";

function ProtectedRoute({ children }: { children: React.ReactNode }) {
  const { user, loading } = useAuth();
  if (loading) {
    return (
      <div className="min-h-screen flex items-center justify-center bg-slate-50 dark:bg-navy-950">
        <div className="w-8 h-8 border-4 border-indigo-600 border-t-transparent rounded-full animate-spin" />
      </div>
    );
  }
  if (!user) return <Navigate to="/login" replace />;
  return <>{children}</>;
}

export default function App() {
  return (
    <ThemeProvider>
      <ToastProvider>
        <AuthProvider>
          <DatasetProvider>
            <BrowserRouter>
              <Routes>
                <Route path="/" element={<LandingPage />} />
                <Route path="/login" element={<AuthPage mode="login" />} />
                <Route path="/register" element={<AuthPage mode="register" />} />
                <Route path="/forgot-password" element={<AuthPage mode="forgot" />} />

                <Route
                  element={
                    <ProtectedRoute>
                      <DashboardLayout />
                    </ProtectedRoute>
                  }
                >
                  <Route path="/dashboard" element={<DashboardPage />} />
                  <Route path="/upload" element={<UploadPage />} />
                  <Route path="/forecasting" element={<ForecastingPage />} />
                  <Route path="/segmentation" element={<SegmentationPage />} />
                  <Route path="/anomalies" element={<AnomaliesPage />} />
                  <Route path="/insights" element={<InsightsChatPage />} />
                  <Route path="/reports" element={<ReportsPage />} />
                  <Route path="/datasets" element={<DatasetsPage />} />
                  <Route path="/profile" element={<ProfilePage />} />
                </Route>

                <Route path="*" element={<Navigate to="/" replace />} />
              </Routes>
            </BrowserRouter>
          </DatasetProvider>
        </AuthProvider>
      </ToastProvider>
    </ThemeProvider>
  );
}
