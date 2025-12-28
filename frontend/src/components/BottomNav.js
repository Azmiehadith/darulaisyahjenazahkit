import { useNavigate } from 'react-router-dom';
import { Home, BookOpen, Calculator, MapPin, MessageCircle } from 'lucide-react';

const BottomNav = () => {
  const navigate = useNavigate();
  const currentPath = window.location.pathname;

  const navItems = [
    { icon: Home, label: 'Dashboard', path: '/dashboard', testId: 'nav-dashboard' },
    { icon: BookOpen, label: 'Panduan', path: '/panduan', testId: 'nav-panduan' },
    { icon: Calculator, label: 'Kalkulator', path: '/kalkulator', testId: 'nav-kalkulator' },
    { icon: MapPin, label: 'Lokasi', path: '/lokasi', testId: 'nav-lokasi' },
    { icon: MessageCircle, label: 'Chat', path: '/chat', testId: 'nav-chat' },
  ];

  return (
    <nav className="fixed bottom-0 left-0 right-0 bg-white/90 backdrop-blur-lg border-t border-emerald-100/20 pb-safe pt-2 px-6 flex justify-around items-center z-50 shadow-lg">
      {navItems.map((item) => {
        const Icon = item.icon;
        const isActive = currentPath === item.path;
        
        return (
          <button
            key={item.path}
            onClick={() => navigate(item.path)}
            className={`flex flex-col items-center gap-1 py-2 px-3 rounded-lg transition-all ${
              isActive 
                ? 'text-primary' 
                : 'text-gray-500 hover:text-primary'
            }`}
            data-testid={item.testId}
          >
            <Icon className={`w-6 h-6 ${
              isActive ? 'fill-primary/20' : ''
            }`} />
            <span className="text-xs font-medium">{item.label}</span>
          </button>
        );
      })}
    </nav>
  );
};

export default BottomNav;