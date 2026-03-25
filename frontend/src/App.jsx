import {
  BrowserRouter,
  Navigate,
  Route,
  Routes,
} from "react-router-dom";
import { APP_BASE_PATH } from "./api/axios";
import DashboardPage from "./pages/DashboardPage";
import AllocateAdvancePage from "./pages/AllocateAdvancePage";
import FinalBillVerificationPage from "./pages/FinalBillVerificationPage";
import LoginPage from "./pages/LoginPage";
import MyExpensesPage from "./pages/MyExpensesPage";
import NewExpensePage from "./pages/NewExpensePage";
import PendingApprovalPage from "./pages/PendingApprovalPage";
import PendingVerificationPage from "./pages/PendingVerificationPage";
import ExpenseDetailsPage from "./pages/ExpenseDetailsPage";
import AdvanceDetailsPage from "./pages/AdvanceDetailsPage";
import UploadBillPage from "./pages/UploadBillPage";
import ActiveAdvancesPage from "./pages/ActiveAdvancesPage";
import ReportsPage from "./pages/ReportsPage";
import PortalPage from "./pages/PortalPage";
import AdminDashboardPage from "./pages/AdminDashboardPage";
import { ROLES, getDefaultRouteForRole } from "./utils/constants";
import { useAuth } from "./utils/session";

function ProtectedRoute({ children, allowedRoles }) {
  const { isAuthenticated, isBootstrapping, role } = useAuth();

  if (isBootstrapping) {
    return <div className="p-8 text-sm text-slate-500">Loading session...</div>;
  }

  if (!isAuthenticated) {
    return <Navigate to="/login" replace />;
  }

  if (allowedRoles?.length && !allowedRoles.includes(role)) {
    return <Navigate to={getDefaultRouteForRole(role)} replace />;
  }

  return children;
}

export default function App() {
  return (
    <BrowserRouter basename={APP_BASE_PATH}>
      <Routes>
        <Route path="/" element={<PortalPage />} />
        <Route path="/login" element={<LoginPage />} />

        <Route
          path="/dashboard"
          element={
            <ProtectedRoute>
              <DashboardPage />
            </ProtectedRoute>
          }
        />

        <Route
          path="/new-expense"
          element={
            <ProtectedRoute allowedRoles={[ROLES.MAKER]}>
              <NewExpensePage />
            </ProtectedRoute>
          }
        />

        <Route
          path="/my-expenses"
          element={
            <ProtectedRoute allowedRoles={[ROLES.MAKER]}>
              <MyExpensesPage />
            </ProtectedRoute>
          }
        />

        <Route
          path="/expenses/:id"
          element={
            <ProtectedRoute>
              <ExpenseDetailsPage />
            </ProtectedRoute>
          }
        />

        <Route
          path="/advances/:id"
          element={
            <ProtectedRoute>
              <AdvanceDetailsPage />
            </ProtectedRoute>
          }
        />

        <Route
          path="/allocate-advance"
          element={
            <ProtectedRoute allowedRoles={[ROLES.CHECKER]}>
              <AllocateAdvancePage />
            </ProtectedRoute>
          }
        />

        <Route
          path="/active-advances"
          element={
            <ProtectedRoute>
              <ActiveAdvancesPage />
            </ProtectedRoute>
          }
        />

        <Route
          path="/pending-verification"
          element={
            <ProtectedRoute allowedRoles={[ROLES.CHECKER]}>
              <PendingVerificationPage />
            </ProtectedRoute>
          }
        />

        <Route
          path="/pending-approval"
          element={
            <ProtectedRoute allowedRoles={[ROLES.CHECKER]}>
              <PendingApprovalPage />
            </ProtectedRoute>
          }
        />

        <Route
          path="/upload-bill"
          element={
            <ProtectedRoute allowedRoles={[ROLES.MAKER]}>
              <UploadBillPage />
            </ProtectedRoute>
          }
        />

        <Route
          path="/final-bill-verification"
          element={
            <ProtectedRoute allowedRoles={[ROLES.CHECKER]}>
              <FinalBillVerificationPage />
            </ProtectedRoute>
          }
        />

        <Route
          path="/admin-dashboard"
          element={
            <ProtectedRoute allowedRoles={[ROLES.ADMIN]}>
              <AdminDashboardPage />
            </ProtectedRoute>
          }
        />

        <Route
          path="/reports"
          element={
            <ProtectedRoute allowedRoles={[ROLES.CHECKER, ROLES.ADMIN]}>
              <ReportsPage />
            </ProtectedRoute>
          }
        />
        <Route path="*" element={<Navigate to="/" replace />} />
      </Routes>
    </BrowserRouter>
  );
}
