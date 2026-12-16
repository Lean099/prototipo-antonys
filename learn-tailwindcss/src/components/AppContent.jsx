import { Routes, Route, useLocation } from 'react-router-dom';
import Navbar from './Navbar/Navbar';
import Footer from './Footer';
import Home from './Home/Home';
import Checkout from './Checkout/Checkout';
import Contact from './Contact';
import Profile from './Profile/Profile';
import Orders from './Orders';
import ProtectedRoute from './../routes/ProtectedRoutes';
import AdminLayout from './admin/layouts/AdminLayouts';
import ModalLogin from './Navbar/ModalLogin';
import ModalSignUp from './Navbar/ModalSignUp';
import DeleteAddressModal from './Profile/DeleteAddressModal';
import ScrollToTop from './ScrollToTop';
import Dashboard from './admin/pages/Dashboard';
import Products from './admin/pages/Products';
import Categories from './admin/pages/Categories';
import Users from './admin/pages/Users';
import Settings from './admin/pages/Settings';
import ProductModal from './admin/modals/ProductModal';
import DeleteProductModal from './admin/modals/DeleteProductModal';
import CategoryModal from './admin/modals/CategoryModal';
import DeleteCategoryModal from './admin/modals/DeleteCategoryModal';
import UserModal from './admin/modals/UserModal';
import OrderDetailModal from './OrderDetailModal';
import AdminOrders from './admin/pages/AdminOrders';
import ResetPassword from './ResetPassword/ResetPassword';
import ModalForgotPassword from './Navbar/ModalForgotPassword';
import ToastContainer from '../components/Toast/ToastContainer';

const AppContent = () => {
  const location = useLocation();
  const isAdmin = location.pathname.startsWith('/admin');

  return (
    <>
      {!isAdmin && <Navbar />}

      <Routes>
        <Route
          path="/admin/*"
          element={
            <ProtectedRoute allowedRoles={['employee', 'admin']}>
              <AdminLayout />
            </ProtectedRoute>
          }
        >
          <Route index element={<Dashboard />} />
          <Route
            path="orders"
            element={
              <ProtectedRoute allowedRoles={['employee', 'admin']}>
                <AdminOrders />
              </ProtectedRoute>
            }
          />
          <Route
            path="products"
            element={
              <ProtectedRoute allowedRoles={['admin']}>
                <Products />
              </ProtectedRoute>
            }
          />
          <Route
            path="categories"
            element={
              <ProtectedRoute allowedRoles={['admin']}>
                <Categories />
              </ProtectedRoute>
            }
          />
          <Route
            path="users"
            element={
              <ProtectedRoute allowedRoles={['admin']}>
                <Users />
              </ProtectedRoute>
            }
          />
          <Route
            path="settings"
            element={
              <ProtectedRoute allowedRoles={['admin']}>
                <Settings />
              </ProtectedRoute>
            }
          />
        </Route>
        <Route path="/" element={<Home />} />
        <Route path="/reset-password" element={<ResetPassword />} />
        <Route path="/checkout" element={<Checkout />} />
        <Route path="/contacto" element={<Contact />} />
        <Route
          path="/perfil"
          element={
            <ProtectedRoute allowedRoles={['customer']}>
              <Profile />
            </ProtectedRoute>
          }
        />
        <Route
          path="/pedidos"
          element={
            <ProtectedRoute allowedRoles={['customer']}>
              <Orders />
            </ProtectedRoute>
          }
        />
      </Routes>

      {!isAdmin && <Footer />}

      <ModalLogin />
      <ModalSignUp />
      <ModalForgotPassword />
      <DeleteAddressModal />
      <ProductModal />
      <DeleteProductModal />
      <CategoryModal />
      <DeleteCategoryModal />
      <UserModal />
      <ScrollToTop />
      <OrderDetailModal />
      <ToastContainer />
    </>
  );
};

export default AppContent;
