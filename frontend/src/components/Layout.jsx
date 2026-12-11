// import { NavLink, Outlet, useNavigate } from 'react-router-dom';
// import {
//   LayoutDashboard, FileText, PlusCircle, Sparkles, ScanSearch, 
//   Mail, Palette, LogOut, UserCircle, Menu, X 
// } from 'lucide-react';
// import { useAuth } from '../context/AuthContext';
// import { useState } from 'react';

// const links = [
//   ['/app', LayoutDashboard, 'Dashboard'],
//   ['/app/resumes', FileText, 'My Resumes'],
//   ['/app/editor', PlusCircle, 'Create Resume'],
//   ['/app/ai', Sparkles, 'AI Generator'],
//   ['/app/ats', ScanSearch, 'ATS Analyzer'],
//   ['/app/letters', Mail, 'Cover Letters'],
//   ['/app/templates', Palette, 'Templates']
// ];

// export default function Layout() {
//   const { user, logout } = useAuth();
//   const nav = useNavigate();
  
//   const [open, setOpen] = useState(false);
//   const [isCollapsed, setIsCollapsed] = useState(false);

//   const handleLinkClick = () => setOpen(false);

//   return (
//     <div className={`app-shell ${isCollapsed ? 'sidebar-collapsed' : ''}`}>
      
//       {/* SIDEBAR */}
//       <aside className={open ? 'sidebar open' : 'sidebar'}>
//         <div className="brand">
//           <span className="brand-icon">✦</span> 
//           <span className="brand-text">Resume<span>Studio</span></span>
//         </div>

//         <div className="side-label">WORKSPACE</div>
        
//         {links.map(([to, Icon, label]) => (
//           <NavLink
//             end={to === '/app'}
//             onClick={handleLinkClick}
//             className={({ isActive }) => `side-link ${isActive ? 'active' : ''}`}
//             to={to}
//             key={to}
//             title={isCollapsed ? label : ''}
//           >
//             <Icon size={18} className="side-icon" />
//             <span className="side-text">{label}</span>
//           </NavLink>
//         ))}

//         <div className="side-bottom">
//           <div className="user-mini">
//             <UserCircle className="side-icon" size={20} />
//             <div className="user-info">
//               <b>{user?.name}</b>
//               <small>{user?.email}</small>
//             </div>
//           </div>
//           <button className="side-link" onClick={() => { logout(); nav('/'); }} title={isCollapsed ? 'Log out' : ''}>
//             <LogOut size={18} className="side-icon" />
//             <span className="side-text">Log out</span>
//           </button>
//         </div>
//       </aside>

//       {/* MAIN AREA */}
//       <main className="main-area">
//         <header className="topbar">
          
//           {/* DESKTOP TOGGLE BUTTON */}
//           <button 
//             className="desktop-toggle" 
//             onClick={() => setIsCollapsed(!isCollapsed)}
//             title={isCollapsed ? 'Expand Sidebar' : 'Collapse Sidebar'}
//           >
//             <Menu size={20} />
//           </button>

//           {/* MOBILE TOGGLE BUTTON */}
//           <button className="mobile-menu" onClick={() => setOpen(!open)}>
//             {open ? <X /> : <Menu />}
//           </button>
          
//           <span className="topbar-title">AI-powered career toolkit</span>
//           <div className="top-user">
//             {user?.name?.split(' ')[0]} <UserCircle size={20} />
//           </div>
//         </header>

//         <div className="page-wrap">
//           <Outlet />
//         </div>
//       </main>
//     </div>
//   );
// }

import { NavLink, Outlet, useNavigate } from 'react-router-dom';
import {
  LayoutDashboard, FileText, PlusCircle, Sparkles, ScanSearch, 
  Mail, Palette, LogOut, UserCircle, Menu, X, AlertTriangle
} from 'lucide-react';
import { useAuth } from '../context/AuthContext';
import { useState } from 'react';

const links = [
  ['/app', LayoutDashboard, 'Dashboard'],
  ['/app/resumes', FileText, 'My Resumes'],
  ['/app/editor', PlusCircle, 'Create Resume'],
  ['/app/ai', Sparkles, 'AI Generator'],
  ['/app/ats', ScanSearch, 'ATS Analyzer'],
  ['/app/letters', Mail, 'Cover Letters'],
  ['/app/templates', Palette, 'Templates']
];

export default function Layout() {
  const { user, logout } = useAuth();
  const nav = useNavigate();
  
  const [open, setOpen] = useState(false);
  const [isCollapsed, setIsCollapsed] = useState(false);
  
  // Logout Confirmation ke liye state
  const [showLogoutConfirm, setShowLogoutConfirm] = useState(false);

  const handleLinkClick = () => setOpen(false);

  // Jab user "Yes, Log out" par click kare
  const handleLogoutConfirm = () => {
    setShowLogoutConfirm(false);
    logout();
    nav('/');
  };

  return (
    <div className={`app-shell ${isCollapsed ? 'sidebar-collapsed' : ''}`}>
      
      {/* ================= SIDEBAR ================= */}
      <aside className={open ? 'sidebar open' : 'sidebar'}>
        <div className="brand">
          <span className="brand-icon">✦</span> 
          <span className="brand-text">Resume<span>Studio</span></span>
        </div>

        <div className="side-label">WORKSPACE</div>
        
        {links.map(([to, Icon, label]) => (
          <NavLink
            end={to === '/app'}
            onClick={handleLinkClick}
            className={({ isActive }) => `side-link ${isActive ? 'active' : ''}`}
            to={to}
            key={to}
            title={isCollapsed ? label : ''}
          >
            <Icon size={18} className="side-icon" />
            <span className="side-text">{label}</span>
          </NavLink>
        ))}

        <div className="side-bottom">
          <div className="user-mini">
            <UserCircle className="side-icon" size={20} />
            <div className="user-info">
              <b>{user?.name}</b>
              <small>{user?.email}</small>
            </div>
          </div>
          
          {/* Logout Button (Modal open karega) */}
          <button 
            className="side-link" 
            onClick={() => setShowLogoutConfirm(true)} 
            title={isCollapsed ? 'Log out' : ''}
          >
            <LogOut size={18} className="side-icon" />
            <span className="side-text">Log out</span>
          </button>
        </div>
      </aside>

      {/* ================= MAIN AREA ================= */}
      <main className="main-area">
        <header className="topbar">
          
          <div className="topbar-left">
            <button 
              className="desktop-toggle" 
              onClick={() => setIsCollapsed(!isCollapsed)}
              title={isCollapsed ? 'Expand Sidebar' : 'Collapse Sidebar'}
            >
              <Menu size={20} />
            </button>

            <button className="mobile-menu" onClick={() => setOpen(!open)}>
              {open ? <X /> : <Menu />}
            </button>
          </div>
          
          <div className="topbar-center">
            <span className="topbar-title">AI-powered career toolkit</span>
          </div>

          <div className="topbar-right">
            <div className="top-user">
              {user?.name?.split(' ')[0]} <UserCircle size={20} />
            </div>
          </div>
        </header>

        <div className="page-wrap">
          <Outlet />
        </div>
      </main>

      {/* ================= LOGOUT CONFIRMATION MODAL ================= */}
      {showLogoutConfirm && (
        <div className="modal-overlay">
          <div className="modal-box">
            <div className="modal-icon">
              <AlertTriangle size={26} />
            </div>
            <h3>Ready to leave?</h3>
            <p>Are you sure you want to log out? You might lose any unsaved changes.</p>
            
            <div className="modal-actions">
              <button 
                className="btn secondary" 
                onClick={() => setShowLogoutConfirm(false)}
              >
                Cancel
              </button>
              <button 
                className="btn btn-danger" 
                onClick={handleLogoutConfirm}
              >
                Yes, Log out
              </button>
            </div>
          </div>
        </div>
      )}

    </div>
  );
}